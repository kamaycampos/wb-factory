"""Render and check ONE shard of a clip plan (a couple of clips) on this server.

Every gate runs exactly as on the Mac (kt_batch_build in no-queue mode): hook
lint, ending verdict, render, caption sync against the waveform, first/last
seconds - plus the 1080p source gate and word-level edge snapping (run_plans).
Clips that pass are handed to factory/queue.py as an artifact; nothing is
queued from here, so parallel shards never fight over the manifest.

    python factory/build_shard.py <plan> <shard>
"""
import glob, json, os, re, shutil, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.expanduser("~/Kamay"))
import run_plans as R  # noqa: E402
from shard import SIZE  # noqa: E402

plan, shard = sys.argv[1], sys.argv[2]
p = json.load(open(os.path.join(R.PLANS, f"{plan}.json")))
# A TEST PLAN MAY PREVIEW A LOOK before the repo switches to it ("look": "word", 3 Nov 2026).
if p.get("look") and p.get("test"):
    os.environ["KT_LOOK"] = p["look"]
if p.get("head") and p.get("test"):                # the same for the headline dress (KT_HEAD=health, 5 Dec 2026)
    os.environ["KT_HEAD"] = p["head"]
key = f"{plan}__s{shard}"
# "v<clip>_<first>" = a TRIAL VARIANT shard (shard.py): VSIZE hook variants of one clip, nothing else.
vshard = shard.startswith("v")
if vshard:
    vclip, vfirst = (int(x) for x in shard[1:].split("_"))
    sub = dict(p, clips=p["clips"][vclip:vclip + 1])
else:
    shard = int(shard)
    sub = dict(p, clips=p["clips"][shard * SIZE:(shard + 1) * SIZE])
json.dump(sub, open(os.path.join(R.PLANS, f"{key}.json"), "w"), indent=1, ensure_ascii=False)

vid = p["source"][:-4]
mp4 = R.fetch_source(vid)
if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), "vault.py")):   # a member's copy has none
    import vault
    vault.black_white(vid)                         # Kevin's 2009-2012 shows only (Kamay, 30 Dec 2026)
# The renderer reads the episode's transcript from disk, and the lock has to be
# up to date or it refuses to render at all (19 Sept: both stopped every clip).
srt = os.path.join(R.K, "transcripts", f"{vid}.srt")
if not os.path.exists(srt):
    R.sh("gh", "release", "download", "sources", "-R", os.environ.get("GITHUB_REPOSITORY", "kamaycampos/wb-factory"),
         "-p", f"{vid}.srt.enc", "-D", "/tmp", "--clobber")
    for kname in ("TRANSCRIPT_KEY", "FACTORY_KEY"):          # new key first, old transcripts fall back
        if R.sh("openssl", "enc", "-d", "-aes-256-cbc", "-pbkdf2", "-pass", f"env:{kname}",
                "-in", f"/tmp/{vid}.srt.enc", "-out", srt).returncode == 0:
            break
    print("transcript:", os.path.exists(srt), srt)
import kt_lock
import kt_sync_check as _sync
print("locked now published:", kt_lock.sync())
h = R.height(mp4)
out = "/tmp/shard_out"
os.makedirs(out, exist_ok=True)
result = {"plan": plan, "shard": shard, "brand": p["brand"], "source": p["source"],
          "test": bool(p.get("test")), "height": h, "clips": [], "files": [], "variant_shard": vshard}
if p.get("test"):
    os.environ["OPENER_PREVIEW"] = "1"          # a preview build shows the opener before it goes live
# 720p FOR A LISTED EPISODE (11 Nov 2026). Kevin's fresh 1080p money shows are used up; his
# listed 720p shows were stocked, planned (6 clips) and then refused here. 720p is the floor for
# an episode on a month list - never 360p/480p, which is what went out blurry on 18 Sept.
_listed = set()
for _f in ("source_plan.json", "ar_source_plan.json"):
    try:
        _listed |= {x["id"] for x in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), _f)))["episodes"]}
    except (OSError, ValueError, KeyError):
        pass
# 720p FOR EVERY EPISODE (12 Dec 2026). The stocker, the inbox and the planner all take 720p (Kamay, 1 Dec:
# "720p is enough for the automatic pick too"), but this gate still wanted 1080p for an unlisted show: the
# planner cut 6 clips from the 720p "Ten Steps to Manifesting" twice and every one was refused here. Never under 720p.
GATE = 720
if h < GATE:
    print(f"REFUSED: source is {h}p, the gate is {GATE}p")
    # SAY IT PER CLIP (12 Dec 2026, same as kt-machine): a refusal nobody wrote down was filed as
    # "no clip came out of the render" and the planner skipped it as "names nothing to fix".
    with open(os.path.join(out, "report.md"), "w") as fh:
        fh.write("".join(f"  FAIL {c['slug']}: refused - source is {h}p, the gate is {GATE}p (pick another episode)\n"
                         for c in sub["clips"]))
else:
    # A CLIP DROPPED HERE MUST SAY WHY (kt-machine 20 Oct 2026, ported 12 Dec): fix_edges and the
    # renderer print to this job's log only; queue.py reads report.md.
    import contextlib, io
    buf, _bb = io.StringIO(), io.StringIO()

    class _Tee(io.TextIOBase):
        def __init__(self, b):
            self.b = b

        def write(self, t):
            self.b.write(t); sys.__stdout__.write(t); return len(t)
    with contextlib.redirect_stdout(_Tee(buf)):
        R.fix_edges(key)
    edge_drops = [l.strip() for l in buf.getvalue().splitlines() if "dropped" in l]
    fixed = json.load(open(os.path.join(R.PLANS, f"{key}.json")))["clips"]
    _blog = ""
    if not vshard:
        with contextlib.redirect_stdout(_Tee(_bb)):
            R.batch([key], test=True)               # render + check, never queue here
        _blog = _bb.getvalue()
    bdir = os.path.join(R.K, "POST_TODAY", p["brand"])
    for c in ([] if vshard else fixed):
        hits = [f for f in glob.glob(os.path.join(bdir, f"*_{c['slug']}_*s.mp4")) if "__" not in os.path.basename(f)]
        if not hits:
            continue                                # failed a gate (moved to _failed) or dropped
        # IS IT KEVIN WHO IS TALKING? (Kamay's yes, 31 Dec 2026; kt_kevin.py, first made by Yaren) A guest's own story must never
        # go out as "Kevin says". Here and not in kt_batch_build.py: the kit copies that file whole and adds its own lines to it.
        # The face check in kt_batch_build.py stays: a clip must pass both. A check that cannot run stops this build, and the
        # next run tries it again, so no clip is lost and none goes out unheard. Yaren's brand is hers.
        if not p["brand"].startswith("AR_"):
            import kt_kevin
            _kok, _kwhy = kt_kevin.check(hits[0], old_show=os.environ.get("KT_BW") == "1")
            print(f"  voice {c['slug']}: {_kwhy}")
            if not _kok:
                with open(os.path.join(R.K, "work", "proposals", "BATCH_REPORT.md"), "a") as _fh:
                    _fh.write(f"\n  FAIL {os.path.basename(hits[0])}: {_kwhy}\n")
                continue
        result["clips"].append(c)
        # WHAT HE SAYS, FOR THE TIKTOK CHECK (30 Dec 2026). KT_THE28/01's hook and caption were clean, but
        # the clip itself talks about drug companies and "pharmaceutical scams" - TikTok removed it. The
        # words spoken inside the clip now go along so queue.py can hold such a clip from TikTok.
        try:
            _sp = []
            for _blk in open(srt, errors="ignore").read().split("\n\n"):
                _ls = _blk.strip().split("\n")
                _mm = re.match(r"(\d+):(\d+):(\d+)[,.](\d+)", _ls[1]) if len(_ls) > 2 else None
                if _mm:
                    _t = int(_mm[1]) * 3600 + int(_mm[2]) * 60 + int(_mm[3]) + int(_mm[4]) / 1000
                    if float(c["in"]) - 1 <= _t <= float(c["out"]):
                        _sp.append(" ".join(_ls[2:]))
            result.setdefault("spoken", {})[c["slug"]] = " ".join(_sp)[:6000]
        except Exception as _e:
            print(f"spoken words not read for {c['slug']}: {type(_e).__name__}: {_e}")
        # YOUTUBE GETS THE FULL-SCREEN CUT (WB 1 Dec 2026, KT since 19-22 Nov). WB Studio, last 28 days:
        # 37.4% of Shorts viewers stayed to watch, 62.6% swiped away, median Short 1 view; KT's
        # full-screen Shorts kept 90-92%. Instagram, Facebook and TikTok keep WB's look; only YouTube
        # gets "<clip>__ytfull.mp4" (run_once.py fetches it, poster.youtube prefers it). YT_FULL_LOOK=off stops it.
        _yl = (os.environ.get("YT_FULL_LOOK") or "cinema").lower()
        if (os.environ.get("KT_LOOK") or "").lower() == "archive" and _yl != "off":
            try:
                import subprocess as _sp2
                _yd = f"/tmp/ytfull/{c['slug']}"
                os.makedirs(_yd, exist_ok=True)
                _ycopy = lambda env: _sp2.run([sys.executable, os.path.join(R.K, "kt_render.py"), key, "--apply", "--only", c["slug"]],
                                              cwd=R.K, env=dict(env, KT_LOOK=_yl, KT_OUT=_yd), timeout=3600)
                _ycopy(os.environ)
                _main = [f for f in glob.glob(os.path.join(_yd, "*.mp4")) if "__" not in os.path.basename(f)]
                if _main and not _sync.prove(_main[0], _ycopy):      # its captions are graded too (31 Dec 2026)
                    print(f"youtube full-screen cut of {c['slug']} refused: its captions are not on his voice")
                    _main = []
                _pick = (_main or [None])[0]
                if _pick:
                    shutil.copy(_pick, os.path.join(bdir, os.path.basename(hits[0])[:-4] + "__ytfull.mp4"))
                    print(f"youtube full-screen cut ({_yl}) made for {c['slug']}")
                else:
                    print(f"youtube full-screen cut NOT made for {c['slug']} - YouTube gets the wide clip")
            except Exception as _e:
                print(f"youtube full-screen cut skipped for {c['slug']}: {type(_e).__name__}: {_e}")
        for f in glob.glob(os.path.join(bdir, os.path.basename(hits[0])[:-4] + "*")):
            shutil.copy(f, out)
            result["files"].append(os.path.basename(f))
# TRIAL REELS (1 Nov 2026, Kamay: "the test of posting 7 clips a day in IG never got delivered").
# Daniel's method: the same clip, ONLY the hook changes, all posted the same day as Instagram
# Trial Reels (non-followers only). The planner gives ONE strong clip a day "trial_hooks"; each is
# rendered here with HOOK_OVERRIDE into its own folder, no story or YouTube cut, and queue.py
# uploads them; run_once.py posts them once the clip itself has posted, then scores them.
# 2 Nov 2026: only a variant shard renders them (see shard.py); queue.py drops variants whose
# clip did not pass.
if h >= GATE and not p.get("test") and vshard:
    import subprocess as _sp
    from shard import VSIZE
    # kt_render reads the clip from kt_series.json; kt_batch_build fills it on a clip shard
    _sp_path = os.path.join(R.K, "kt_series.json")
    _series = json.load(open(_sp_path))
    _series[key] = {"source": p["source"], "brand": p["brand"], "note": p.get("note", ""),
                    "clips": [{k: c[k] for k in ("slug", "in", "out", "hook", "caption") if k in c} for c in fixed]}
    json.dump(_series, open(_sp_path, "w"), indent=1)
    for c in fixed:
        hooks = (c.get("trial_hooks") or [])[:7]
        for i, hk in list(enumerate(hooks, 1))[vfirst:vfirst + VSIZE]:
            hk = hk if isinstance(hk, list) else [hk]
            vdir = f"/tmp/variants/{c['slug']}/V{i}"
            os.makedirs(vdir, exist_ok=True)
            _vcopy = lambda env: _sp.run([sys.executable, os.path.join(R.K, "kt_render.py"), key, "--apply", "--only", c["slug"]],
                                         cwd=R.K, env=dict(env, HOOK_OVERRIDE="|".join(hk), KT_OUT=vdir, NO_SIDE_CUTS="1"))
            _vcopy(os.environ)
            got = [f for f in glob.glob(os.path.join(vdir, "*.mp4")) if "__" not in os.path.basename(f)]
            got = [f for f in got if _sync.prove(f, _vcopy)]         # its captions are graded too (31 Dec 2026)
            if got:
                name = f"VAR__{p['brand']}__{c['slug']}__V{i}.mp4"
                shutil.copy(got[0], os.path.join(out, name))
                result.setdefault("variants", {}).setdefault(c["slug"], []).append({"file": name, "hook": hk})
        if c.get("trial_hooks"):
            print(f"trial variants for {c['slug']}: {len(result.get('variants', {}).get(c['slug'], []))}")
rep = os.path.join(R.K, "work", "proposals", "BATCH_REPORT.md")
if os.path.exists(rep):
    shutil.copy(rep, os.path.join(out, "report.md"))
# NO SILENT DEATHS (12 Dec 2026, same as kt-machine): name every clip that made no file.
if h >= GATE and not vshard:
    _rt = open(os.path.join(out, "report.md")).read() if os.path.exists(os.path.join(out, "report.md")) else ""
    _named = {c["slug"] for c in sub["clips"] if any(c["slug"] in l and any(k in l for k in ("FAIL", "drop", "NOT QUEUED", "refused"))
                                                    for l in (_rt + "\n" + "\n".join(edge_drops)).splitlines())}
    _err = [l.strip() for l in _blog.splitlines() if re.search(r"Error|Traceback|error:|Killed|No such file|Invalid", l)]
    _why = (_err[-1][:200] if _err else "the renderer made no file and printed no error (see the factory job log)")
    _lost = [c["slug"] for c in sub["clips"] if c["slug"] not in _named and c["slug"] not in {x["slug"] for x in result["clips"]}]
    with open(os.path.join(out, "report.md"), "a") as fh:
        if edge_drops:
            fh.write("\n" + "\n".join(f"  drop {p['brand']}/{l}" for l in edge_drops) + "\n")
        if _lost:
            fh.write("".join(f"\n  FAIL {s}: render crashed - {_why}" for s in _lost) + "\n")
json.dump(result, open(os.path.join(out, "result.json"), "w"), indent=1, ensure_ascii=False)
print(f"shard {key}: {len(result['clips'])} of {len(sub['clips'])} clip(s) passed every gate")
