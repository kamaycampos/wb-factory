"""Prepare the weekly planning agent's reading (see factory/PLANNING.md).

Prints queue depth, fetches + decrypts the next unplanned transcripts (public
release URLs, TRANSCRIPT_KEY from the environment), writes 30-second reading
blocks, and lists next candidate episodes if the month's list is running out.

    python factory/routine_prep.py [--max 4]
"""
import json, os, re, subprocess, sys, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
LANE = os.path.exists(os.path.join(ROOT, "my_brand", "lane.json"))   # a brand with its own lane (WB)
BASE = "https://github.com/kamaycampos/wb-factory/releases/download/sources/"
MAX = int(sys.argv[sys.argv.index("--max") + 1]) if "--max" in sys.argv else 4
HEALTH_MIN = int(os.environ.get("HEALTH_MIN", "6"))   # health-talk episodes read every run (lane brands)
# 22 Dec 2026: episodes the free planner just read with 0 clips (state/gh_planner_tried.json) go to the back of
# HEALTH INSIDE, so each run reaches fresh ones of the ~60 HD episodes that still hold unused health talk.
PREP_SKIP = {x for x in os.environ.get("PREP_SKIP", "").split(",") if x}
# WHOSE MACHINE IS THIS RUN FOR. Two accounts, two lists, two sets of plans, and
# a source is never allowed to serve both (factory/pipeline/kt_fence.py).
AR = "--brand" in sys.argv and sys.argv[sys.argv.index("--brand") + 1].lower() == "ar"
PLAN_FILE = "ar_source_plan.json" if AR else "source_plan.json"
MINE, THEIRS = ("ar_", "ep_") if AR else ("ep_", "ar_")
print(("AWAKENED RISE (Yaren)" if AR else "KAMAY") + " - reading " + PLAN_FILE)
WORK = os.path.join(ROOT, "work"); os.makedirs(WORK, exist_ok=True)
get = lambda n: urllib.request.urlopen(BASE + n, timeout=60).read()

man = json.load(open(os.path.join(ROOT, "state", "manifest.json")))["clips"]
queue = [c for c in man if not c.get("done") and not c.get("posted_at")
         and c["file"].startswith("AR_") == AR]
print(f"QUEUE: {len(queue)} clips waiting (~{len(queue) / 6:.1f} days at 6/day)")

try:                                   # what TikTok took down, so it gets replaced
    _h = json.load(open(os.path.join(ROOT, "state", "tiktok_history.json")))
    _gone = [g for g in _h.get("gone", []) if g["file"].startswith("AR_") == AR]
    if _gone:
        print(f"TAKEN DOWN BY TIKTOK ({len(_gone)}) - plan a replacement on the same episode, different angle:")
        for g in _gone[-8:]:
            print(f"  {g['file']}  (posted {g.get('posted')}, gone by {g.get('noticed')})")
except Exception:
    pass

idx = json.loads(get("sources_index.json"))

# KEVIN'S WEDNESDAY EPISODE IS MINED, NOT SAMPLED (29 Oct 2026). Kamay: "the system have
# not been picking as a priority and making clips from last kt videos, new releases every
# Wednesday." It wasn't: 28 Oct's 17-minute 4K episode got a 2-clip plan, both refused,
# 0 posted - and the next morning's run re-cut older episodes, because an episode stopped
# counting as "newest" the moment ANY plan named it, and second chances went to the
# episodes with the most refusals. Now, for KT: every Kevin upload from the last 8 days
# with fewer than NEWEST_TARGET clips posted / waiting / still building stays at the top
# of every run (morning and afternoon): its refusals are re-cut first, and its unused
# minutes are offered for new arcs before anything else.
NEWEST_DAYS, NEWEST_TARGET = 8, 6
_pub = {}
try:
    for _u, _e in json.load(open(os.path.join(HERE, "rumble_catalog.json"))).items():
        _m = re.search(r"/(v[a-z0-9]+)-", _u)
        if _m and not _e.get("short"):
            _pub[_m[1]] = _e.get("date", "")
except (OSError, ValueError):
    pass
_allplans = {f[:-5]: json.load(open(os.path.join(HERE, "plans", f))) for f in os.listdir(os.path.join(HERE, "plans"))
             if f.endswith(".json") and not f.startswith("_")}
try:
    _builtplans = set(json.load(open(os.path.join(HERE, "plans", "_done.json"))))
except (OSError, ValueError):
    _builtplans = set()
def _alive(v):
    """Clips of source v that are posted, waiting to post, or in a plan not built yet."""
    keys = [k for k, q in _allplans.items() if k.startswith(MINE) and q.get("source", "")[:-4] == v]
    brands = {_allplans[k].get("brand") for k in keys}
    n = sum(1 for c in man if c["file"].split("/")[0] in brands
            and (c.get("posted_at") or not c.get("done")))
    return n + sum(len(_allplans[k].get("clips", [])) for k in keys if k not in _builtplans)
_since = (__import__("datetime").datetime.utcnow() - __import__("datetime").timedelta(days=NEWEST_DAYS)).strftime("%Y-%m-%d")
undercut = {}
if not AR and not LANE:             # Kevin's money uploads are KT's lane, not a health brand's
    for v in sorted((v for v, d in _pub.items() if d >= _since), key=lambda v: _pub[v], reverse=True):
        if v in idx and idx[v].get("transcript") and f'"{v}.mp4"' in " ".join(json.dumps(q) for q in _allplans.values()):
            n = _alive(v)
            if n < NEWEST_TARGET:
                undercut[v] = n

# SECOND CHANCES (6 Oct 2026). Every clip a gate refused is in plans/_failed.json
# with the gate's own words. Re-cut them FIRST: the episode is already transcribed
# and the teaching was already judged worth posting. A clip is offered at most
# MAX_TRIES times in all; one already re-cut (a plan clip with "retry_of") is not
# offered again until that re-cut has run.
MAX_TRIES = 3
# At most AGAIN episodes of second chances per run (6 Oct 2026). The first run after
# second chances shipped was handed the whole backlog since 23 Sept - 24 episodes for
# KT, 29 clips for AR - fanned out 21 agents and hit the account's usage limit with
# nothing pushed. The rest wait for the next daily run.
AGAIN = int(sys.argv[sys.argv.index("--again") + 1]) if "--again" in sys.argv else (6 if LANE else 3)
SECOND_MIN_EP, SECOND_FREE = 30, 15     # second pass: episodes of 30+ min with 15+ unused min
# A brand with its own lane (WB: health only) has few HD episodes, mostly 7-20 minute clips
# shows; its second pass takes any 10+ minute episode with 4+ unused minutes (29 Oct 2026).
if LANE:
    SECOND_MIN_EP, SECOND_FREE = 10, 4
second = {}                              # second-pass episode -> the clips already cut from it
focus = {}                               # lane brand: episode -> its health-dense 30 s blocks
try:
    _f = json.load(open(os.path.join(HERE, "plans", "_failed.json")))["clips"]
except (OSError, ValueError, KeyError):
    _f = {}
_plans = [json.load(open(os.path.join(HERE, "plans", f))) for f in os.listdir(os.path.join(HERE, "plans"))
          if f.endswith(".json") and not f.startswith("_")]
_recut = {c.get("retry_of") for q in _plans for c in q.get("clips", [])}
again = {}
for k, e in _f.items():
    if k.startswith(MINE) and e.get("tries", 1) < MAX_TRIES and k not in _recut:
        again.setdefault(e["source"][:-4], []).append((k, e))
# a refusal with no recorded words or reason cannot be diagnosed - never offer it
blind = {v: [(k, e) for k, e in items if not (e.get("why") and e.get("start_words"))] for v, items in again.items()}
again = {v: [(k, e) for k, e in items if e.get("why") and e.get("start_words")] for v, items in again.items()}
again = {v: items for v, items in again.items() if items}
# WB REACH (16 Dec 2026, Kamay: 4-6 clips a day per brand). WB's runs kept offering the same 3
# episodes: a re-cut gets a new key (_r2, _r3 ...), so one moment came back 5-7 times, and a
# 480p source can never pass the 720p gate. For a lane brand: a moment refused 3 times in all
# is dropped, sources under 720p are skipped, and the episodes tried least come first, so the
# 29 that waited behind them are reached.
if LANE:
    _chain = {}
    for k, e in _f.items():
        if k.startswith(MINE):
            _c = (e["source"], e.get("slug") or k.split("/")[-1])
            _chain[_c] = max(_chain.get(_c, 0), e.get("tries", 1))
    _nchain = {}
    for k, e in _f.items():
        if k.startswith(MINE):
            _c = (e["source"], e.get("slug") or k.split("/")[-1])
            _nchain[_c] = _nchain.get(_c, 0) + 1
    _worn = {c for c in _nchain if _nchain[c] >= MAX_TRIES or _chain[c] >= MAX_TRIES}
    _low = {v for v in again if idx.get(v, {}).get("height", 0) < 720}
    again = {v: [(k, e) for k, e in items if (e["source"], e.get("slug") or k.split("/")[-1]) not in _worn]
             for v, items in again.items() if v not in _low}
    again = {v: items for v, items in again.items() if items}
    _tried = {}
    for k, e in _f.items():
        if k.startswith(MINE):
            _tried[e["source"][:-4]] = _tried.get(e["source"][:-4], 0) + 1
    again = dict(sorted(again.items(), key=lambda kv: (_tried.get(kv[0], 0), -len(kv[1]))))
    if _low:
        print(f"(second chances: {len(_low)} episode(s) under 720p skipped - they can never pass the HD gate)")
n_blind = sum(len(v) for v in blind.values())
if n_blind:
    print(f"(second chances: {n_blind} refused clip(s) have no recorded reason or words - not offered)")
waiting = 0
if len(again) > AGAIN:
    keep = (list(again)[:AGAIN] if LANE else
            sorted(again, key=lambda v: (v not in undercut, -len(again[v])))[:AGAIN])
    keep += [v for v in again if v in undercut and v not in keep]
    waiting = len(again) - AGAIN
    again = {v: again[v] for v in keep}
if again:
    n = sum(len(v) for v in again.values())
    print(f"SECOND CHANCES: {n} clip(s) on {len(again)} episode(s) failed a gate - re-cut these FIRST "
          f"(PLANNING.md step 2c). Cues for each: work/<id>.srt")
    for v, items in (again.items() if LANE else sorted(again.items(), key=lambda kv: (kv[0] not in undercut, -len(kv[1])))):
        print(f"  {v}  ({items[0][1]['plan']}, brand {items[0][1]['brand']})")
        for k, e in items:
            print(f"    {k}  in {e.get('in')} out {e.get('out')}  tries {e.get('tries', 1)}")
            print(f"      start '{e.get('start_words', '')}'  end '{e.get('end_words', '')}'")
            for w in e.get("why", [])[:2]:
                print(f"      WHY: {w[:220]}")
    if waiting:
        print(f"  ({waiting} more episode(s) of second chances wait for the next run)")
ALL = os.listdir(os.path.join(HERE, "plans"))
plans_txt = " ".join(open(os.path.join(HERE, "plans", f)).read() for f in ALL if f.endswith(".json"))
order = [e["id"] for e in json.load(open(os.path.join(HERE, PLAN_FILE)))["episodes"]]
ready = [v for v in order if v in idx and idx[v].get("transcript") and f'"{v}.mp4"' not in plans_txt]   # the month list only
# THE NEWEST UPLOAD FIRST, THE SAME DAY (Kamay, 11 Oct 2026: "from the last video of kt
# take the most value of it and the most high quality clips to post it the same day as
# #1 priority"). The 7 Oct episode sat stocked and transcribed for four days because it
# was not on the month list. Any upload from the last 14 days, transcribed and never
# planned, goes to the top of Kamay's reading. Yaren's lane keeps her own list, and a
# source on her list is never offered here (kt_fence: one source, one person).
if not AR:
    _theirs = set()
    try:
        _theirs = {e["id"] for e in json.load(open(os.path.join(HERE, "ar_source_plan.json")))["episodes"]}
    except (OSError, ValueError, KeyError):
        pass
    _cut = __import__("datetime").datetime.utcnow() - __import__("datetime").timedelta(days=14)
    # Kevin's publish date comes from the Rumble catalogue. sources_index "uploaded" is
    # when WE stocked it - an old episode stocked yesterday is not new.
    _pub = {}
    for _u, _e in json.load(open(os.path.join(HERE, "rumble_catalog.json"))).items():
        _m = re.search(r"/(v[a-z0-9]+)-", _u)
        if _m and not _e.get("short"):
            _pub[_m[1]] = _e.get("date", "")
    fresh = sorted((v for v, e in idx.items()
                    if e.get("transcript") and not e.get("test") and v not in _theirs
                    and _pub.get(v, "") >= _cut.strftime("%Y-%m-%d")
                    and f'"{v}.mp4"' not in plans_txt),
                   key=lambda v: _pub[v], reverse=True)
    if fresh:
        print("NEWEST UPLOADS - PLAN THESE FIRST (same-day rule): " + ", ".join(
            f"{v} '{idx[v]['title'][:50]}' (published {_pub[v]})" for v in fresh))
    # THE HD YOUTUBE VIDEOS THE MAC SENT GO FIRST (12 Dec 2026). WB went dark 9-13 Dec; the Mac sent
    # four 1080p health videos, and the very next planner run was offered six old Rumble shows instead:
    # "fresh" dates come from the Rumble catalogue, a YouTube video has no Rumble date, so it sorted
    # last as if it were the oldest thing in stock. yt_drop only sends what is new and on this lane.
    _drops = [v for v, e in idx.items() if str(e.get("from", "")).startswith("youtube") and e.get("transcript")
              and not e.get("test") and v not in _theirs and v not in fresh and f'"{v}.mp4"' not in plans_txt]
    if _drops:
        print("HD YOUTUBE VIDEOS THE MAC SENT - PLAN THESE FIRST (1080p, never planned): " + ", ".join(
            f"{v} '{idx[v]['title'][:50]}'" for v in _drops))
    fresh = fresh + _drops
    ready = fresh + [v for v in ready if v not in fresh]
    for v, n in undercut.items():
        _uses = sorted((float(c["in"]), float(c["out"]), c["slug"]) for k, q in _allplans.items()
                       if k.startswith(MINE) and q.get("source", "")[:-4] == v for c in q.get("clips", []))
        second[v] = _uses
        _p = 2
        while f"ep_{v}_p{_p}" in _allplans:
            _p += 1
        print(f"NEWEST UPLOAD UNDER-CUT - PLAN THIS FIRST: {v} '{idx[v]['title'][:50]}' (published {_pub[v]}, "
              f"{idx[v].get('duration', 0) / 60:.0f} min): only {n} clip(s) posted/waiting/building, target "
              f"{NEWEST_TARGET}+. Re-cut its SECOND CHANCES, then write factory/plans/ep_{v}_p{_p}.json with "
              f"{max(NEWEST_TARGET - n, 3)}-{max(9 - n, 4)} NEW arcs from its unused minutes (PLANNING.md 'NEWEST UPLOAD UNDER-CUT').")
    ready = list(undercut) + [v for v in ready if v not in undercut]
    # NEVER AN EMPTY RUN WHILE TRANSCRIBED EPISODES SIT UNUSED (14 Oct 2026). The month list
    # was used up, "READY TO PLAN: 0", and the planner spent three days only re-cutting
    # refused clips while 40+ downloaded, transcribed episodes were never offered. Top up
    # from those, newest first. The planner still applies every PLANNING.md skip rule.
    if len(ready) < MAX:
        _spare = sorted((v for v, e in idx.items()
                         if e.get("transcript") and not e.get("test") and v not in _theirs
                         and v not in ready and f'"{v}.mp4"' not in plans_txt),
                        key=lambda v: _pub.get(v, ""), reverse=True)
        if LANE:      # a lane brand only tops up from episodes whose title is on its lane (29 Oct 2026:
            _tw = set(json.load(open(os.path.join(ROOT, "my_brand", "lane.json"))).get("topic_words", []))
            _spare = [v for v in _spare if _tw & set(re.findall(r"[a-z]+", idx[v].get("title", "").lower()))]
            # 16 Dec 2026: titles with "energy", "life" or "healthy" let money and mindset episodes fill
            # every slot, so the health-talk reading below never ran. A lane brand now fills from
            # TikTok replacements, second pass and HEALTH INSIDE (what Kevin says), not from titles.
            _spare = []
        if _spare:    # WB was handed 62 money episodes here, ignored them, and never reached its second pass)
            print(f"MONTH LIST USED UP - also ready (stocked, transcribed, never planned): {len(_spare)}")
        ready += _spare[:MAX - len(ready)]
    if LANE:
        _vague = {"brain", "energy", "heart", "body", "pressure", "drug", "drugs", "drink", "water", "ate", "label", "labels"}
        _tw = set(json.load(open(os.path.join(ROOT, "my_brand", "lane.json"))).get("topic_words", [])) - _vague
        _dcache = {}

        def _hdense(v):
            """The 30 s blocks of health talk (3+ lane words) in episode v that no WB plan has used yet."""
            if v in _dcache:
                return _dcache[v]
            _taken = [(float(c["in"]), float(c["out"])) for k, q in _allplans.items()
                      if k.startswith(MINE) and q.get("source", "")[:-4] == v for c in q.get("clips", [])]
            try:
                open(f"/tmp/{v}.srt.enc", "wb").write(get(f"{v}.srt.enc"))
                txt = subprocess.run(["openssl", "enc", "-d", "-aes-256-cbc", "-pbkdf2", "-pass", "env:TRANSCRIPT_KEY",
                                      "-in", f"/tmp/{v}.srt.enc"], capture_output=True).stdout.decode("utf-8", "ignore")
            except Exception:
                _dcache[v] = None
                return None
            hits = {}
            for h, m, sec, _ms, t in re.findall(r"(\d+):(\d+):(\d+)[,.](\d+) --> [^\n]+\n(.+?)(?:\n\n|\Z)", txt, re.S):
                k = (int(h) * 3600 + int(m) * 60 + int(sec)) // 30 * 30
                hits[k] = hits.get(k, 0) + sum(1 for w in re.findall(r"[a-z]+", t.lower()) if w in _tw)
            _dcache[v] = (sorted(k for k, n in hits.items() if n >= 3 and not any(a - 30 <= k <= b for a, b in _taken)),
                          bool(_taken))
            return _dcache[v]

    # TIKTOK TAKEDOWN REPLACEMENTS (16 Dec 2026). The takedowns were printed but their episodes were
    # never read, so no replacement was ever cut. A lane brand now reads each takedown's episode
    # (HD, transcribed, nothing of it waiting to post) with the minutes already used marked.
    if LANE:
        try:
            _gone_src = []
            _bsrc = {q.get("brand"): q.get("source", "")[:-4] for k, q in _allplans.items() if k.startswith(MINE)}
            for g in reversed(_gone):
                v = _bsrc.get(g["file"].split("/")[0])
                if v and v not in _gone_src:
                    _gone_src.append(v)
            _qsrc = {_bsrc.get(c["file"].split("/")[0]) for c in queue}
            _gone_src = [v for v in _gone_src if v in idx and idx[v].get("transcript")
                         and idx[v].get("height", 0) >= 720 and v not in _qsrc and v not in again and v not in ready
                         and (_hdense(v) is None or len(_hdense(v)[0]) >= 4)]   # used up: the next takedown comes up
            for _i, v in enumerate(_gone_src[:2]):
                second[v] = sorted((float(c["in"]), float(c["out"]), c["slug"]) for k, q in _allplans.items()
                                   if k.startswith(MINE) and q.get("source", "")[:-4] == v for c in q.get("clips", []))
                _p = 2
                while f"ep_{v}_p{_p}" in _allplans:
                    _p += 1
                print(f"TIKTOK REPLACEMENT - PLAN THIS: {v} '{idx[v]['title'][:50]}': TikTok took a clip of this "
                      f"episode down. Write factory/plans/ep_{v}_p{_p}.json with 2-4 NEW arcs, a different angle, "
                      f"no minutes already used, nothing TikTok could read as medical advice.")
                ready.insert(_i, v)    # inside the first MAX, so its reading is written
            if len(_gone_src) > 2:
                print(f"  ({len(_gone_src) - 2} more takedown episode(s) wait for the next run)")
        except Exception as ex:
            print(f"(takedown replacements skipped: {ex})")
    # SECOND PASS (16 Oct 2026). An episode was "done" once planned, after 6-9 clips. KT's
    # 37 planned episodes run 1,295 minutes and their plans touch 302 of them; a full read
    # of two long interviews found 8 and 10 new arcs in the unused minutes, as strong as
    # the first pick. So once new episodes run short, go back to an HD episode for arcs no
    # clip has used. check_plan.py refuses any clip that re-uses another clip's minutes.
    # Never while a clip of that source is still waiting to post or to be built: a new
    # folder of the same video must not stack a third post on its day (RULES #21).
    if len(ready) < MAX:
        _named = {f[:-5]: json.load(open(os.path.join(HERE, "plans", f))) for f in os.listdir(os.path.join(HERE, "plans"))
                  if f.endswith(".json") and not f.startswith("_")}
        try:
            _built = set(json.load(open(os.path.join(HERE, "plans", "_done.json"))))
        except (OSError, ValueError):
            _built = set()
        _src = {q["brand"]: q["source"][:-4] for q in _named.values()}
        _busy = ({_src.get(c["file"].split("/")[0]) for c in queue} | set(again)
                 | {q["source"][:-4] for k, q in _named.items() if k not in _built})
        _fenced = {q["source"][:-4] for k, q in _named.items() if k.startswith(THEIRS)} | _theirs
        _used = {}
        for k, q in _named.items():
            if k.startswith(MINE):
                _used.setdefault(q["source"][:-4], []).extend((float(c["in"]), float(c["out"]), c["slug"]) for c in q["clips"])
        def _free(v):
            t, end = 0.0, 60.0                     # the first minute is the intro
            for a, b, _s in sorted(_used[v]):
                t += max(0.0, a - end); end = max(end, b)
            return t + max(0.0, idx[v].get("duration", 0) - 60 - end)
        _cand = sorted(((_free(v), v) for v in _used
                        if v in idx and idx[v].get("transcript") and idx[v].get("height", 0) >= 1080
                        and idx[v].get("duration", 0) >= SECOND_MIN_EP * 60
                        and v not in _busy and v not in _fenced and v not in ready), reverse=True)
        _cand = [(t, v) for t, v in _cand if t >= SECOND_FREE * 60]
        if _cand:
            print(f"SECOND PASS - {len(_cand)} HD episode(s) already cut hold {sum(t for t, _ in _cand) / 3600:.1f} h "
                  f"no clip has used. Plan NEW arcs from these after the new episodes (PLANNING.md 'SECOND PASS'):")
        for t, v in _cand[:MAX - len(ready)]:
            second[v] = sorted(_used[v])
            print(f"  {v} '{idx[v]['title'][:50]}' {idx[v]['duration'] / 60:.0f} min, {t / 60:.0f} min unused, "
                  f"{len(second[v])} clips already cut - write factory/plans/ep_{v}_p2.json (_p3 if taken)")
        ready += list(second)
    # HEALTH INSIDE KEVIN'S OTHER EPISODES (29 Oct 2026, Kamay: "there are maaaany moments in
    # maaany videos of kt talking about health"). Only ~13 of his HD episodes are titled health,
    # and WB had cut them all. His money and mindset episodes are HD and already stocked here;
    # a lane brand now reads what he SAYS in them, not their titles. A 30-second block with 3+
    # lane words is a health block; an episode with 4+ of them (2+ minutes) is offered, the
    # most health talk first, and its reading holds only those stretches (+-60 s of context).
    # 16 Dec 2026 (coordinator for Kamay: 4-6 posted clips a day): a lane brand reads at least one
    # health-talk episode every run, even when the list and replacements filled the slots.
    if LANE:
        # USED-UP EPISODES MOVE ASIDE (20 Dec 2026). A replacement, new upload or second-pass episode that
        # no plan came from stayed at the top of every reading: the WB evening picks of 18 and 19 Dec read
        # the same 4 episodes, found nothing new and pushed 0 clips. An episode with under 2 minutes of
        # unused health talk now leaves the reading, so the next ones (and more health episodes) come up.
        _spent = [v for v in ready if _hdense(v) is not None and len(_hdense(v)[0]) < 4]
        if _spent:
            ready = [v for v in ready if v not in _spent]
            for v in _spent:
                second.pop(v, None)
            print(f"(used up - under 2 min of unused health talk, not offered: {', '.join(_spent)})")
        _scored = []
        # never an episode with a clip waiting to post, a plan not built yet, or a second chance this run
        _bs = {q.get("brand"): q.get("source", "")[:-4] for q in _allplans.values()}
        _hbusy = (set(again) | {_bs.get(c["file"].split("/")[0]) for c in queue}
                  | {q.get("source", "")[:-4] for k, q in _allplans.items() if k not in _builtplans})
        for v, e in idx.items():
            # 16 Dec 2026 (Kamay: "hundreds of hours of KT ... make infinite clips"): an episode WB already
            # cut is offered again for the health stretches no clip has used; never-cut episodes still go first.
            if (v in ready or v in _theirs or not e.get("transcript") or e.get("test")
                    or e.get("height", 0) < 1080 or e.get("status") in ("fetch_failed", "rejected")
                    or v in (globals().get("_busy") or set()) or v in _hbusy):
                continue
            r = _hdense(v)
            if not r:
                continue
            dense, _was = r
            if len(dense) >= 4:
                _scored.append((len(dense), not _was, v, dense))
        _scored.sort(reverse=True)      # the most unused health talk first (17 Dec 2026: never-cut-first
        _scored = [(n, v, d) for n, _new, v, d in _scored]   # handed it spy episodes with 8 min of health)
        _scored = [x for x in _scored if x[1] not in PREP_SKIP] + [x for x in _scored if x[1] in PREP_SKIP]
        if _scored:
            print(f"HEALTH INSIDE OTHER EPISODES - {len(_scored)} HD episode(s) not titled health hold health talk "
                  f"({sum(n for n, _v, _d in _scored) / 2:.0f} min). Plan ONLY their health stretches "
                  f"(PLANNING.md 'HEALTH INSIDE'): write factory/plans/ep_<id>.json as usual:")
        # 6 a run (19 Dec 2026): with 2 a run the WB evening pick found nothing new to cut while 64 HD
        # episodes still held ~390 min of unused health talk. Each reading holds only those stretches.
        for n, v, dense in _scored[:max(MAX - len(ready), HEALTH_MIN)]:
            focus[v] = dense
            print(f"  {v} '{idx[v]['title'][:50]}' {idx[v].get('duration', 0) / 60:.0f} min, ~{n / 2:.0f} min of health talk")
            ready.append(v)
# DOUBLE DOWN ON WINNERS (Kamay, 13 Dec 2026: "we MUST DUPLICATE SUCCESSFUL ACTIONS so we create more
# momentum ... this should be automatic"). KT's median clip over 21 days: ~480 views. THEY-GET-IN-BEFORE-
# YOU-EVER-HEAR: 21,328 views and 411 shares, and its episode made two more top-10 clips. Every run now
# lists the clips at 3x+ the median (1,500+ views) and puts their episodes first with the minutes already
# used marked, so the planner cuts NEW arcs from what is proven - same angle, same hook shape.
try:
    import datetime as _dtm
    _lastm = {}
    for _r in json.load(open(os.path.join(ROOT, "state", "metrics.json"))):
        if _r.get("file", "").startswith("AR_") == AR:
            _lastm[_r["file"]] = _r                      # the newest sample of each clip
    _since = (_dtm.datetime.utcnow() - _dtm.timedelta(days=21)).strftime("%Y-%m-%d")
    _src = {q["brand"]: q.get("source", "")[:-4] for k, q in _allplans.items() if k.startswith(MINE) and q.get("brand")}
    _hk = {c["file"]: " ".join(c["hook"]) if isinstance(c.get("hook"), list) else str(c.get("hook") or "") for c in man}
    _rows = [(sum(((_r.get(p) or {}).get("views") or 0) for p in ("instagram", "youtube", "facebook", "tiktok")),
              (_r.get("instagram") or {}).get("shares") or 0, f)
             for f, _r in _lastm.items() if (_r.get("posted_at") or "") >= _since]
    if len(_rows) >= 10:
        _med = sorted(x[0] for x in _rows)[len(_rows) // 2]
        _win = sorted((x for x in _rows if x[0] >= max(3 * _med, 1500)), reverse=True)
        _eps = []
        for _v, _sh, f in _win:
            e = _src.get(f.split("/")[0])
            if e and e in idx and idx[e].get("transcript") and e not in _eps:
                _eps.append(e)
        _eps = _eps[:1 if LANE else 2]
        if _win:
            print(f"WINNERS - DOUBLE DOWN (median clip {_med:,} views in 21 days). Copy what worked - same episode, "
                  f"same angle, same hook shape:")
            for _v, _sh, f in _win[:6]:
                print(f"  {_v:,} views, {_sh} shares ({_v / max(_med, 1):.0f}x): {f.split('/')[-1][:60]}  "
                      f"hook '{_hk.get(f, '')[:70]}'  episode {_src.get(f.split('/')[0], '?')}")
        for e in _eps:
            second[e] = sorted((float(c["in"]), float(c["out"]), c["slug"]) for k, q in _allplans.items()
                               if k.startswith(MINE) and q.get("source", "")[:-4] == e for c in q.get("clips", []))
            _p = 2
            while f"{MINE}{e}_p{_p}" in _allplans:
                _p += 1
            print(f"  -> WINNING EPISODE {e} '{idx[e]['title'][:50]}': write factory/plans/{MINE}{e}_p{_p}.json with "
                  f"3+ NEW arcs from its unused minutes (USED stretches are marked), hooks in the winner's shape")
        if _eps:
            _fr = [x for x in ready if x in set(globals().get("fresh") or [])]
            ready = _fr + _eps + [x for x in ready if x not in _eps and x not in _fr]
            MAX += len(_eps)
except (OSError, ValueError, KeyError, TypeError) as _e:
    print(f"winners skipped: {_e}")
# every minute any plan already uses, per source, so each transcript below shows only unused talk (16 Dec 2026)
_taken_all = {}
for _f in os.listdir(os.path.join(HERE, "plans")):
    if _f.endswith(".json") and not _f.startswith("_"):
        try:
            _q = json.load(open(os.path.join(HERE, "plans", _f)))
            _taken_all.setdefault(_q["source"][:-4], []).extend((float(c["in"]), float(c["out"]), c["slug"]) for c in _q["clips"])
        except (OSError, ValueError, KeyError, TypeError):
            pass
_taken_all = {k: sorted(x) for k, x in _taken_all.items()}
print(f"READY TO PLAN: {len(ready)} episode(s); preparing {min(MAX, len(ready))}")
# the second-chance episodes' cues come too, after the new ones (they need only work/<id>.srt)
for v in ready[:MAX] + [v for v in list(again) + list(focus) if v not in ready[:MAX] and v in idx and idx[v].get("transcript")]:
    open(f"/tmp/{v}.srt.enc", "wb").write(get(f"{v}.srt.enc"))
    srt = os.path.join(WORK, f"{v}.srt")
    r = subprocess.run(["openssl", "enc", "-d", "-aes-256-cbc", "-pbkdf2", "-pass", "env:TRANSCRIPT_KEY",
                        "-in", f"/tmp/{v}.srt.enc", "-out", srt], capture_output=True, text=True)
    if r.returncode:
        print(f"  {v}: cannot decrypt ({r.stderr.strip()[-80:]}) - skip"); continue
    cues = re.findall(r"(\d+):(\d+):(\d+)[,.](\d+) --> [^\n]+\n(.+?)(?:\n\n|\Z)", open(srt, errors="ignore").read(), re.S)
    blk, shown = {}, []
    for h, m, s, _ms, t in cues:
        x = int(h) * 3600 + int(m) * 60 + int(s)
        # every episode reads only what no clip has used; the used stretches are one line each (16 Dec 2026)
        cut = next((c for c in (second.get(v) or _taken_all.get(v, [])) if c[0] - 2 <= x <= c[1]), None)
        if cut:
            if cut not in shown:
                shown.append(cut)
                blk.setdefault(x // 30 * 30, []).append(f"=== USED by {cut[2]} ({cut[0]:.0f}-{cut[1]:.0f}s): taken, never cut inside ===")
            continue
        blk.setdefault(x // 30 * 30, []).append(" ".join(t.split()))
    if v in focus:              # health stretches only, +-60 s; the rest is one marker line per gap
        near = lambda k: any(abs(k - d) <= 60 for d in focus[v])
        out, gap = [], False
        for k in sorted(blk):
            if near(k):
                out.append(f"{k} {' '.join(blk[k])}"); gap = False
            elif not gap:
                out.append(f"{k} === not health: skipped ==="); gap = True
        open(os.path.join(WORK, f"{v}_blocks.txt"), "w").write("\n".join(out))
    else:
        open(os.path.join(WORK, f"{v}_blocks.txt"), "w").write("\n".join(f"{k} {' '.join(blk[k])}" for k in sorted(blk)))
    e = idx[v]
    print(f"  {v}: '{e['title']}' {e.get('duration', 0) / 60:.0f} min -> work/{v}_blocks.txt (cues: work/{v}.srt)")

waiting = [v for v in order if v not in idx or not idx[v].get("transcript")]
print(f"MONTH LIST: {len(order)} episodes, {len(waiting)} not transcribed yet")
# A DEAD EPISODE IS NOT STOCK (20 Oct 2026). Her list held 7 unplanned episodes, so this
# never warned - but all 7 were dead (5 fetch_failed x3, 2 rejected at 480p). Her planner
# only re-cut old refusals for days and her queue hit zero. Count only what can be planned.
_dead = {v for v, e in idx.items() if e.get("status") in ("fetch_failed", "rejected")}
_left = [v for v in order if f'"{v}.mp4"' not in plans_txt and v not in _dead]
if [v for v in order if v in _dead and f'"{v}.mp4"' not in plans_txt]:
    print("DEAD ON THE MONTH LIST (never downloaded / below 1080p, cannot be planned): "
          + ", ".join(v for v in order if v in _dead and f'"{v}.mp4"' not in plans_txt))
if len(_left) < 6:
    cat = json.load(open(os.path.join(HERE, "rumble_catalog.json")))
    series = json.load(open(os.path.join(HERE, "kt_series.json")))
    norm = lambda s: re.sub(r"[^a-z0-9]", "", s.lower())[:40]
    used = {norm(os.path.splitext(s.get("source", ""))[0]) for s in series.values()}
    # THE OTHER ACCOUNT'S LIST IS NEVER A CANDIDATE (14 Oct 2026). Her list ran dry on
    # 12 Oct and this block offered episodes from his list too, under his file name and
    # his "house episodes first" hint - so her planner extended nothing, and her queue
    # sat at zero while the planner only re-cut old refusals.
    try:
        _other = {e["id"] for e in json.load(open(os.path.join(
            HERE, "source_plan.json" if AR else "ar_source_plan.json")))["episodes"]}
    except (OSError, ValueError, KeyError):
        _other = set()
    # An episode he named may be short; one stocked by hand for a list may be too.
    # Listed episodes only need to hold a clip (rumble_stock.py takes 3 min and up).
    cands = [(e["date"], u, e) for u, e in cat.items() if not e["short"] and e["dur"] >= 300 and e["height"] >= 1080
             and norm(e["title"]) not in used and re.search(r"/(v[a-z0-9]+)-", u)[1] not in order
             and re.search(r"/(v[a-z0-9]+)-", u)[1] not in _other
             and f'"{re.search(r"/(v[a-z0-9]+)-", u)[1]}.mp4"' not in plans_txt]
    extra = [v for v, e in idx.items() if v not in order and v not in _other and not e.get("test")
             and f'"{v}.mp4"' not in plans_txt
             and e.get("status") not in ("fetch_failed", "rejected")]       # never downloaded: not stock
    if "--lean" not in sys.argv:  # the long list costs the planner tokens (16 Dec 2026)
        print("ALREADY STOCKED, not in the month list:", ", ".join(f"{v} '{idx[v]['title'][:60]}'" for v in extra) or "none")
    if AR:
        print(f"MONTH LIST RUNNING OUT - APPEND 6 to {PLAN_FILE} (AR_PLANNING.md step 2d). HER LANE ONLY: "
              "prayer, the Brotherhood, the subconscious, energy, meditation, manifesting, disclosure. "
              "Never money, health or politics. Stocked ones above can be planned on the next run.")
    else:
        if LANE:   # 16 Dec 2026: WB's list was handed only money episodes here
            _tw2 = set(json.load(open(os.path.join(ROOT, "my_brand", "lane.json"))).get("topic_words", [])) - {
                "energy", "body", "heart", "brain", "water", "drink", "life", "pressure", "recipe", "ingredient",
                "ingredients", "rich", "wealth", "healthy"}
            cands = [c for c in cands if _tw2 & set(re.findall(r"[a-z]+", c[2]["title"].lower()))]
            _hi = len(globals().get("_scored") or [])
            if _hi >= 10:   # 17 Dec 2026: this line read as "WB is running dry" - it is not
                print(f"NO NEW LIST EPISODES NEEDED: {_hi} HD episodes still hold Kevin's health talk no clip has "
                      f"used (HEALTH INSIDE above, {HEALTH_MIN} a run). Append one below only if it is clearly health or food.")
            print(f"CANDIDATES to append to {PLAN_FILE} - HEALTH AND FOOD EPISODES ONLY, KEVIN SPEAKING:")
        else:
            print(f"CANDIDATES to append to {PLAN_FILE} - PICK HOUSE/PROPERTY EPISODES FIRST:")
    for d, u, e in sorted(cands, reverse=True)[:25 if AR else 15]:
        print(f"  {re.search(r'/(v[a-z0-9]+)-', u)[1]} {d} {e['dur'] // 60}m {e['height']}p {e['title'][:80]}")
