"""Check a clip plan before it is pushed (weekly agent). Exit 1 on any problem.

    python factory/check_plan.py factory/plans/ep_<id>.json [...]
"""
import json, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lengths import MIN_LEN, MAX_LEN  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "pipeline"))

WEAK_END = {"the", "a", "an", "your", "my", "his", "her", "our", "their", "its", "this", "that",
            "these", "those", "of", "to", "in", "on", "at", "for", "with", "from", "by", "into",
            "and", "or", "but", "so", "as", "than", "every", "each", "no", "any", "some"}

def trials_proven():
    """True once any experiment in state/variants.json posted every arm as a trial."""
    try:
        v = json.load(open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                                        "state", "variants.json")))
    except (OSError, ValueError):
        return False
    return any(e.get("arms") and not e.get("stopped") and all(a.get("id") for a in e["arms"])
               for e in v.values())

def _core(h, b):
    """The fallback. It enforces ONLY the hard rule - six words - and nothing
    else. 23 Sept 2026: a stricter fallback ("must open Why/How/What") threw out
    two whole episodes of good plans, including "He lost $65 million. Then this."
    A stand-in for a check must never be harsher than the check itself."""
    errs = []
    n = sum(len(l.split()) for l in h if l.strip())
    if not h or n == 0: errs.append("no hook")
    if n > 6: errs.append(f"{n} words - max 6")
    return errs


# THE REAL LINT IF IT LOADS, THE CORE RULES IF IT DOES NOT - NEVER A CRASH.
# 23 Sept 2026: two good plans were REJECTED by the merge job because kt_hooks
# pulls in the renderer, the renderer wants a font file, and that runner has no
# ~/Kamay. A missing font must never be able to throw away an episode's work.
try:
    import kt_hooks
    _real = kt_hooks.problems
    _real(["How rich people", "actually buy houses"], "KT_TEST")     # prove it runs
except Exception as e:
    print(f"(hook lint unavailable: {type(e).__name__}: {str(e)[:80]}; using the core rules)")
    _real = None


# THE WIDTH CHECK RUNS WHERE THE PICKER RUNS (17 Dec 2026). The renderer does not load in the
# picker's cloud session, so the pixel check waited for the factory: "you start rebounder exercise"
# (829px) and "How to spot the hidden salt" (783px) were pushed and dropped at build, 2 clips lost.
# Same font, same 44px floor, same 780px safe zone as the build gate - measured here before the push.
def _width(h):
    try:
        from PIL import ImageFont
        f = ImageFont.truetype(os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", "mont_black.ttf"), 44)
    except Exception:
        return []
    out = []
    for line in h:
        b = f.getbbox(str(line).upper())
        if b[2] - b[0] > 780:
            out.append(f'"{line}" is {b[2] - b[0]}px wide at 44px - over the 780px safe zone, '
                       f"will be cut off on a phone; shorten this line")
    return out


def lint(h, b):
    if _real is None:
        r = _core(h, b)
    else:
        try:
            r = _real(h, b)
        except Exception as e:
            print(f"(hook lint failed on {h}: {type(e).__name__}; using the core rules)")
            r = _core(h, b)
    if not any("px wide" in x for x in r):
        r = list(r) + _width(h)
    return r

# NO STAKES, NO HOOK. 5 Oct 2026, Kamay sent "WHY IT TOOK HER / 3 HOURS" (Ep. 86,
# KAMAY's account): "its so stupid, so useless... if i read that hook i absolutely pass
# by because it doesnt give me anything." It passed every rule above: opens on Why,
# carries a number, six words. A number is only a promise when it is attached to
# something the viewer wants, fears or recognises - "3 hours" of a stranger's walk is
# trivia. Same failure as "What a stranger / told him" and "The dog on / the nail".
# The hook must hold at least one of: the viewer (you/your), money or status, a loss
# or a cost, a result, or a named person/brand. KT brands get it as a rule. Yaren's stab rule is
# her own, and this word list is tuned to the money lane - so for AR_ it WARNS and never
# blocks (Kamay, 5 Oct: "merge for all projects"; it flags "Color came back / in one
# exhale" and "Ten strangers waited / in the basement", but also "Show me where / God
# is not", which is hers and good). Against the 152 KT hooks planned to 5 Oct this flags 40, and they are
# the weak ones ("Why it took her 3 hours", "The camping trip that changed everything").
STAKES = re.compile(
    r"(\byou\b|\byour\b|\byou'?re\b|[$%]|\bdollar|\bmillion|\bbillion|\bthousand|"
    r"\brich|\bwealth|\bmoney|\bbroke|\bpoor|\bcash|\bincome|\bdebt|\bsales|\bprofit|"
    r"\bfortune|\bpaid|\bpay|\bfinanc|\bfreedom|\bmansion|\binvest|\bbusiness|\bpower|"
    r"\bsuccess|\bmillionaire|\bbillionaire|\bwin\b|\bwon\b|\bwinners?\b|\bfail|\blost\b|"
    r"\blos(e|es|ing)\b|\bcancer|\bheal|\bprison|\bdied|\bdeath|\bfired|\bbanned|\bsued|\bhabit|"
    r"\bfear|\bpain|\bsuffer|\bsecret|\blie\b|\bmistake|\bnever|\bstop|\bwork(s|ing)?\b|"
    r"\bmanifest)", re.I)


# THE WINNERS' OPENERS (3 Dec 2026, Kamay: "the hooks in all brands ... are nonsense and weak ... go and prove
# it yourself"). Read off the screen of the 16 most-watched videos of the two biggest Kevin TikTok accounts
# (kevintrudeau_student median 32,500 a video, trudeaumanifesting 26,550; ours ~300): "The secret to increasing
# your credit score" 2.9M, "This is why you should write in cursive" 1.6M, "All wealthy people have this in their
# homes" 1.3M, "Be careful with who you associate with" 772K, "Billionaire reveals the ONLY 3 books you need to
# get rich" 655K, "Do these things if you want to be wealthy" 589K, "Did we ACTUALLY land on the moon in 1969?"
# 537K, "How to manifest $50k/week" 494K, "The rich see what you don't" 370K. Every one = a fixed plain opener +
# one concrete thing. Ours on 3 Dec: 15 of 77 KT hooks and 3 of 82 WB hooks fitted. A hook must now START with
# one of these openers (the old rule only needed "you" somewhere, and story teasers walked through it).
PROVEN = re.compile(
    r"^(the secret (to|of)|the secrets? (rich|wealthy|healthy)|this is (why|how|what)|why you should|"
    r"why (you|your)\b|you should|you need|you'?re|if you (want|feel|wake|can'?t|eat|drink)|"
    r"all (wealthy|rich|successful|healthy|smart|happy) (people|men|women)|"
    r"(rich|wealthy|successful|healthy|smart|happy|broke|poor) people|the (rich|wealthy|healthiest)|"
    r"(millionaires?|billionaires?|doctors|athletes)( reveals?| use| do| never| always| eat| read| know)?|"
    r"do (these|this|that)|do this|don'?t|never|stop|avoid|be careful|always|"
    r"how (to|i|he|she|you|rich|wealthy|healthy)|how [a-z]+ (is|are|can|will|make|made)\\b|what (is|are) the best|what (rich|wealthy|healthy|successful) people|"
    r"the (only|#1|number one|best|worst|real|truth about|one thing|biggest)|"
    r"(\d+|two|three|four|five|six|seven|ten) (things|books|habits|ways|words|rules|foods|signs|steps|minutes|"
    r"secrets|mistakes|drinks|vitamins|questions|seconds)|"
    r"(did|do|does|is|are|can|could|would|should) (you|we|your|they|it|this)\b)", re.I)


# ONE PLAIN SENTENCE (16 Dec 2026, Kamay on "Never miss / 30 people, one week": "one of the worst hooks").
# factory/hook_sense.py lists the bad shapes. Never a crash: no module, no check.
try:
    import hook_sense as _sense
except Exception as _e:
    _sense = None
    print(f"(hook_sense unavailable: {type(_e).__name__})")


def no_stakes(h, b):
    t = " ".join(h)
    named = any(re.search(r"(?<!^)\b[A-Z][a-z]{2,}", l.strip()) for l in h)
    if STAKES.search(t) or named:
        return None
    return ("no stakes - names nothing the viewer gets, fears or recognises. A number "
            "alone is trivia (\"Why it took her / 3 hours\"). Hook the money, the cost, "
            "the result, or say it to YOU")


# The merge job DELETES a plan that fails. A wording judgement must never throw an
# episode away there, so it only warns there (HOOK_STAKES=warn); the planner, which
# can rewrite, gets it as an error.
STAKES_WARN = os.environ.get("HOOK_STAKES") == "warn"


# WORD OVEREXPOSURE. A hook word that appears in more than a third of recent
# posts has stopped differentiating anything - it sits in the winners and the
# losers alike, so it can no longer be why either happened. Retire it for a
# season. (Daniel's system, Sept 2026, and it is the one rule here measured
# against what actually went out rather than against taste.)
STOP = set("a an and the is are was were be to of in on for it its this that with you your my his "
           "her their our how why what when who not no do does did can will would should i he she they "
           "we me him them from at as by or if so but into about more most just only".split())


def overexposed(recent, limit=1 / 3):
    from collections import Counter
    n = len(recent)
    if n < 12:
        return {}
    c = Counter()
    for h in recent:
        c.update({w for w in re.findall(r"[a-z']+", h.lower()) if w not in STOP and len(w) > 2})
    return {w: k for w, k in c.items() if k / n > limit}


def recent_hooks(n=40):
    try:
        man = json.load(open(os.path.join(os.path.dirname(HERE), "state", "manifest.json")))["clips"]
    except Exception:
        return []
    posted = [c for c in man if c.get("posted_at") and c.get("hook") and not c["file"].startswith("AR_")]
    return [c["hook"] for c in sorted(posted, key=lambda c: c["posted_at"])[-n:]]


# THE BRAND'S LANE, IN CODE (17 Oct 2026). WB's second post was a parenting story
# ("Why your mom yelled at you") on a health brand, opening on "You're not stupid".
# TikTok took it down. Kamay: "we are supposed to post high quality valuable health
# related information, not claims, just information." A brand that writes
# my_brand/lane.json gets three refusals: the clip must be ON the lane (a topic word in
# the hook or caption), our own words never claim (no cure / treat / heal / kills in the
# hook or caption), and nothing harsh in the opening seconds (start_words, hook, or the
# first 8s of the transcript when it is in work/). A brand without the file is untouched.
def _lane():
    p = os.path.join(os.path.dirname(HERE), "my_brand", "lane.json")
    try:
        return json.load(open(p))
    except Exception:
        return None


def _words(xs):
    return re.compile(r"\b(" + "|".join(re.escape(x) for x in xs) + r")\b", re.I) if xs else None


def _opening_text(src, t0, secs=8.0):
    """The transcript's words in the clip's first seconds, if the .srt is in work/."""
    vid = re.sub(r"\.mp4$", "", str(src))
    p = os.path.join(os.path.dirname(HERE), "work", vid + ".srt")
    if not os.path.exists(p):
        return ""
    def sec(t):
        h, m, s = t.replace(",", ".").split(":")
        return int(h) * 3600 + int(m) * 60 + float(s)
    out = []
    for block in open(p, encoding="utf-8", errors="ignore").read().split("\n\n"):
        m = re.search(r"(\d+:\d+:\d+[,.]\d+)\s*-->\s*(\d+:\d+:\d+[,.]\d+)\s*\n(.*)", block, re.S)
        if m and sec(m.group(2)) > t0 - 1 and sec(m.group(1)) < t0 + secs:
            out.append(m.group(3).replace("\n", " "))
    return " ".join(out)


def lane_problems(p, c):
    L = _lane()
    if not L:
        return []
    errs, s = [], c.get("slug", "?")
    hook, cap = " ".join(c.get("hook") or []), c.get("caption", "")
    body = cap.split("#")[0]
    topic, claim, harsh = (_words(L.get(k)) for k in ("topic_words", "claim_words", "harsh_words"))
    # The HOOK must name the subject: the mom clip's caption said "eating dirt" and
    # would have passed a caption test. Every good WB hook so far names it (water,
    # supplements, healthy 90-year-olds).
    if topic and not topic.search(hook):
        errs.append(f"{s}: OFF THE {L.get('name', '').upper()} LANE - the hook names nothing from "
                    f"my_brand/lane.json topic_words (food, water, vitamins, the body...)")
    for where, txt in (("hook", hook), ("caption", body)):
        m = claim and claim.search(txt)
        if m:
            errs.append(f"{s}: {where} makes a claim ('{m.group(0)}') - share the information, never "
                        f"a cure/treat/heal/kill claim in our own words")
    opening = " ".join([str(c.get("start_words") or ""), hook,
                        _opening_text(p.get("source"), float(c.get("in") or 0))])
    m = harsh and harsh.search(opening)
    if m:
        errs.append(f"{s}: harsh word in the first seconds ('{m.group(0)}') - platforms flag it and "
                    f"it is not the brand; open on a different sentence")
    # THE WHOLE CLIP, NOT ONLY THE OPENING (18 Oct 2026). WB's vitamin E clip ended on
    # "What the hell are we making?" and TikTok removed it - the 2nd removal in a row.
    # Harsh words anywhere, and the words TikTok removes health videos for, refuse the cut:
    # move an edge so they fall outside, or pick another moment.
    t0, t1 = float(c.get("in") or 0), float(c.get("out") or 0)
    whole = _opening_text(p.get("source"), t0, max(0.0, t1 - t0))
    risky = _words(L.get("tiktok_removal_words"))
    hit = harsh and (harsh.search(whole) or harsh.search(hook + " " + body))
    if hit and not m:
        errs.append(f"{s}: harsh word inside the clip ('{hit.group(0)}') - TikTok removed 2 WB clips "
                    f"with one ('stupid', 'hell'); move an edge so it falls outside, or choose another moment")
    # Words TikTok is known to remove health videos for: a WARNING (no removal has been
    # traced to one yet). Prefer a cut without them; in the hook or caption it is an error.
    rk = risky and risky.search(hook + " " + body)
    if rk:
        errs.append(f"{s}: '{rk.group(0)}' in our own hook/caption - TikTok removes health posts for it")
    rk = risky and risky.search(whole)
    if rk:
        print(f"   ~ {s}: '{rk.group(0)}' is spoken inside the clip - TikTok may remove it; prefer a cut without it")
    return errs


bad = 0
tired = overexposed(recent_hooks())
if tired:
    print("worn-out hook words (in over a third of recent posts): "
          + ", ".join(f"{w} x{k}" for w, k in sorted(tired.items(), key=lambda x: -x[1])))
WIND_UP = re.compile(
    r"(well|so|and|but|now|because|okay|ok|um|uh|look|listen|anyway|alright|all right)\b"
    r"|let me (tell|explain|show)|here'?s the thing|the reason (is|why)|that'?s why"
    r"|there'?s (two|three|four|five|six|seven|\d+) (reasons|things|ways|steps|keys)"
    r"|there are (two|three|four|five|six|seven|\d+) (reasons|things|ways|steps|keys)"
    r"|(first|number one|step one)\b", re.I)
# THE HOOK IS WHAT HE SAYS - the helpers (factory/hook_spoken.py). Never a crash: no module, no check.
try:
    import hook_spoken as _hs
except Exception:
    _hs = None
_SRT = {}


def _first_words(source, c):
    """His first ~12 words of the clip, from work/<id>.srt when the planner has it; else None."""
    vid = str(source)[:-4]
    if vid not in _SRT:
        try:
            _SRT[vid] = open(os.path.join(os.path.dirname(HERE), "work", vid + ".srt"), errors="ignore").read()
        except OSError:
            _SRT[vid] = None
    if not _SRT[vid]:
        return None
    try:
        return _hs.first_words(_SRT[vid], c.get("start_words"), float(c.get("in") or 0))
    except Exception:
        return None


# A FRESH CUT OF OLD FOOTAGE (27 Dec 2026, Kamay: "cut with differences and improvements the same videos ...
# to almost infinite clips"). Minutes of a clip POSTED at least RECUT_DAYS ago may be cut again as a NEW clip
# when it is really different: another start (RECUT_SHIFT s or more away), another hook. The posted clip itself is
# never touched; a queued, built or recent clip's minutes stay locked.
RECUT_DAYS = 28   # WB 30 Dec 2026 (gh_planner.py says why)
RECUT_SHIFT = 20.0
_POSTED = {}
try:
    import datetime as _dt
    for _m in json.load(open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                                          "state", "manifest.json"))).get("clips", []):
        _sl = re.sub(r"^\d+_|_\d+s\.mp4$", "", os.path.basename(str(_m.get("file", ""))))
        if _sl:
            _POSTED[_sl] = (_m.get("posted_at") or "", str(_m.get("hook") or "").lower())
except Exception:
    pass


try:   # clips the factory retired after failed builds: never posted, so their minutes are free again
    _FAILED = set(json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "plans", "_failed.json")))
                  .get("clips", {}).keys())
except Exception:
    _FAILED = set()


def fresh_recut(c, d, plan=""):
    if f"{plan}/{d.get('slug')}" in _FAILED and not (_POSTED.get(str(d.get("slug"))) or ("",))[0]:
        return c.get("slug") != d.get("slug")
    old = _POSTED.get(str(d.get("slug")))
    if not old or not old[0]:
        return False                       # never posted (queued, built, failed): its minutes stay locked
    try:
        age = (_dt.datetime.now() - _dt.datetime.fromisoformat(old[0][:16])).days
    except ValueError:
        return False
    hook = " ".join(str(x) for x in (c.get("hook") or [])).lower()
    return age >= RECUT_DAYS and abs(float(c["in"]) - float(d["in"])) >= RECUT_SHIFT \
        and hook != old[1] and c.get("slug") != d.get("slug")


OVERLAP_MAX = 10.0     # seconds two clips of one source may share (a border sentence)
others = {}
for f in os.listdir(os.path.join(HERE, "plans")):
    if f.endswith(".json") and not f.startswith("_"):
        try: others[f] = json.load(open(os.path.join(HERE, "plans", f)))
        except Exception: pass
for path in sys.argv[1:]:
    p = json.load(open(path)); name = os.path.basename(path); errs = []
    b = p.get("brand", "")
    # THE FENCE, AT THE DOOR. An ar_*.json plan may only carry AR_ folders and an
    # ep_*.json plan only KT_ ones, and no source video may serve both accounts.
    fam = "AR" if name.startswith("ar_") else "KT"
    if not re.fullmatch(fam + r"_[A-Z0-9]+", b):
        errs.append(f"brand '{b}' must be {fam}_<ONEWORD> in {name}")
    for f, o in others.items():
        if o.get("source") == p.get("source") and f.startswith("ar_") != name.startswith("ar_"):
            errs.append(f"FENCE: {p.get('source')} is already cut for the other account in {f}")
    if any(o.get("brand") == b for f, o in others.items() if f != name): errs.append(f"brand {b} already used by another plan")
    if not re.fullmatch(r"v[a-z0-9]+\.mp4", p.get("source", "")): errs.append("source must be <rumble id>.mp4")
    slugs = [c.get("slug") for c in p.get("clips", [])]
    if len(slugs) != len(set(slugs)): errs.append("duplicate slugs")
    # ONE ARC, ONE CLIP - ACROSS PLANS TOO (16 Oct 2026). An episode is not "done" after
    # its first 6-9 clips: KT's 37 planned episodes are 1,295 minutes and their plans
    # touch 302 of them. A SECOND PASS (PLANNING.md) goes back for new arcs, and this is
    # what keeps it honest: no clip may re-use another clip's minutes. A re-cut of the
    # same arc (same slug, or the slug its retry_of names) is the one exception; a shared
    # sentence at a border (up to OVERLAP_MAX) is not a repeat. Kamay's lane only.
    if fam == "KT":
        for c in p.get("clips", []):
            a, z = float(c["in"]), float(c["out"])
            same = {c.get("slug"), str(c.get("retry_of") or "").split("/")[-1]}
            for f, o in sorted(others.items()):
                if o.get("source") != p.get("source"):
                    continue
                for d in o.get("clips", []):
                    if d.get("slug") in same or str(d.get("retry_of") or "").split("/")[-1] == c.get("slug"):
                        continue
                    if fresh_recut(c, d, f[:-5]):
                        continue
                    ov = min(z, float(d["out"])) - max(a, float(d["in"]))
                    if ov > OVERLAP_MAX:
                        errs.append(f"{c.get('slug')}: re-uses {ov:.0f}s of {f[:-5]}/{d.get('slug')} "
                                    f"({float(d['in']):.0f}-{float(d['out']):.0f}s) - a new clip takes only "
                                    f"minutes no clip has used; move the edges or drop it")
    for c in p.get("clips", []):
        s = c.get("slug", "?"); d = float(c["out"]) - float(c["in"])
        if not re.fullmatch(r"[A-Z0-9]+(-[A-Z0-9]+)*", s): errs.append(f"{s}: slug must be UPPER-DASHED")
        if not MIN_LEN <= d <= MAX_LEN: errs.append(f"{s}: length {d:.0f}s outside {MIN_LEN:.0f}-{MAX_LEN:.0f}")
        for e in lint(c.get("hook") or [], b): errs.append(f"{s}: hook - {e}")
        if _sense:
            try:
                for _e in _sense.problems(c.get("hook") or []) + (_sense.vague_health(c.get("hook") or []) if _lane() else []):
                    if STAKES_WARN: print(f"   ~ {s}: hook - {_e}")
                    else: errs.append(f"{s}: hook - {_e}")
            except Exception as _e2:
                print(f"(hook_sense failed on {s}: {type(_e2).__name__})")
        # EVERY CLIP IS ONE PEOPLE SEND (3 Nov 2026, VIRALITY.md): who sends it to whom, and why.
        if len(str(c.get("send") or "").split()) < 6:
            errs.append(f"{s}: missing \"send\" - one line: who sends this to whom, why, and its "
                        "emotion (awe / anger / anxiety). See VIRALITY IS THE JOB in PLANNING.md")
        # A LINE BREAK INSIDE A PHRASE (3 Nov 2026, Kamay: "the hooks are so bad"): line 1 is
        # read alone first, so "The one book every / billionaire read" reads as half a thought.
        _h0 = str((c.get("hook") or [""])[0]).split()
        if _h0 and not _h0[-1].endswith((".", "!", "?", ":", ",")) and re.sub(r"[^a-z']", "", _h0[-1].lower()) in WEAK_END:
            errs.append(f"{s}: hook line 1 ends on '{_h0[-1]}' - break where a phrase ends")
        # SHOW THE LABEL (4 Nov 2026, Kamay: "Yes, build it in"): the ingredient circled on screen
        # must be on the product's REAL label (Open Food Facts), or the plan is refused.
        if c.get("label") is not None:
            try:
                sys.path.insert(0, os.path.join(os.path.dirname(HERE), "shared"))
                import kt_label
                info, why = kt_label.check(c["label"], save_to_repo=True)
            except Exception as e:
                info, why = None, f"label check failed ({type(e).__name__}: {e})"
            if not info:
                errs.append(f"{s}: {why} - fix the label or remove the \"label\" field")
            elif not (c["label"].get("circle_on") or c["label"].get("circle")):
                errs.append(f"{s}: label needs \"circle_on\": the words Kevin says the ingredient with")
        th = c.get("trial_hooks")
        if th is not None:
            if not isinstance(th, list) or not 3 <= len(th) <= 7:
                errs.append(f"{s}: trial_hooks must be a list of 3-7 hooks")
            else:
                for k, alt in enumerate(th, 1):
                    alt = alt if isinstance(alt, list) else [alt]
                    for e in lint(alt, b):
                        # the opening-word rule is exactly what trials test (1 Nov 2026): a trial
                        # hook may open on a name, a sum or a command; length and the rest still hold
                        if "not a direct promise" not in e:
                            errs.append(f"{s}: trial hook {k} - {e}")
                # EVERY CLIP, ONCE THE MECHANISM IS PROVEN (3 Nov 2026, Kamay: "so it runs
                # automatically for all clips the 7 different style hooks"). One clip a plan
                # until one experiment has posted all 7 arms as verified Trial Reels.
                if sum(1 for q in p.get("clips", []) if q.get("trial_hooks")) > 1 and not trials_proven():
                    errs.append("trial_hooks on more than one clip: until one experiment has posted "
                                "all its arms as Trial Reels (state/variants.json), one clip a plan")
        # THE PROVEN SHAPE (27 Nov 2026). PLANNING.md has said it since 25 Nov and the planner still wrote
        # headlines ("A $2 billion fortune / Forbes never lists", "$100 bills lit / just for a cigar"). The
        # accounts that win (median 36,500 a clip against our ~300) say ONE plain sentence TO the viewer:
        # "This is why you should write in cursive", "Be careful with who you associate with", "Do these
        # things if you want to be wealthy", "How to manifest $50k/week". A written rule did not hold, so
        # this one is code: the hook speaks to YOU, or is a command, or a how-to. The planner gets an
        # error and rewrites; the merge job only warns (it deletes what fails).
        if fam != "AR":
            _ht = " ".join(str(x) for x in (c.get("hook") or [])).strip()
            if not PROVEN.search(_ht):
                _pm = ("does not open like the winners (PLANNING.md 'THE HOOK FORMULA'). Start with: \"The secret to ...\", "
                       "\"This is why you should ...\", \"All wealthy people ...\", \"Do these things if you want ...\", "
                       "\"How to ...\", \"Never ...\", \"3 books/habits/foods ...\", \"The rich ...\". One concrete thing. "
                       "No story teaser, no riddle, no name")
                if STAKES_WARN: print(f"   ~ {s}: hook - {_pm}")
                else: errs.append(f"{s}: hook - {_pm}")
        ns = no_stakes(c.get("hook") or [], b)
        if ns and (STAKES_WARN or fam == "AR"): print(f"   ~ {s}: hook - {ns}")
        elif ns: errs.append(f"{s}: hook - {ns}")
        worn = [w for w in re.findall(r"[a-z']+", " ".join(c.get("hook") or []).lower()) if w in tired]
        if worn: errs.append(f"{s}: hook leans on worn-out word(s): {', '.join(sorted(set(worn)))}")
        cap = c.get("caption", "")
        # Words the platforms' filters read as an income/health guarantee or spam bait.
        # A warning, not a refusal: the poster softens them anyway (poster.soften).
        flag = re.findall(r"\b(guaranteed|get rich quick|free money|risk[- ]free|miracle|cures?|"
                          r"100% (?:guaranteed|sure)|click (?:the|my) link|dm me)\b", cap, re.I)
        if flag and fam == "KT":
            print(f"   ~ {s}: caption uses words platforms flag ({', '.join(sorted(set(f.lower() for f in flag)))}) - reword")
        if not 300 <= len(cap) <= 750: errs.append(f"{s}: caption {len(cap)} chars (want 400-600)")
        if "#kevintrudeau" not in cap: errs.append(f"{s}: caption needs #kevintrudeau")
        if c.get("cta_kind") not in (None, "offer"): errs.append(f"{s}: cta_kind must be 'offer' or absent")
        for k in ("start_words", "end_words"):
            n = len(str(c.get(k) or "").split())
            if not 2 <= n <= 8: errs.append(f"{s}: {k} must be the clip's exact first/last 3-5 words")
        # NO WIND-UP AT SECOND ZERO (11 Oct 2026). "THE BRAINWAVE ONLY THE RICH USE" opened on
        # "There's three reasons why..." - the hook promised the brainwave and the brainwave
        # arrived two minutes later. Kamay: "completely bad taken, it brokens the rule that
        # the most important of every single clips are the first 3 seconds." A list intro,
        # a filler word or a pointer back is the wind-up BEFORE the line; open on the line.
        if fam == "KT" and WIND_UP.match(str(c.get("start_words") or "").strip()):
            errs.append(f"{s}: opens on a wind-up ('{c.get('start_words')}') - start on the sharpest line itself (FIRST_3_SECONDS.md)")
        # THE HOOK IS WHAT HE SAYS (10 Dec 2026, Kamay: the reels that get views start at the exact
        # moment Kevin says the hook line, and the text on screen IS that line). In 87 posted KT clips
        # 63% showed a hook whose subject he never says in his first ~12 words; the top third passed
        # this 45% of the time, the bottom third 28% (FIRST_3_SECONDS.md rule 2). Checked whenever the
        # cues are in work/ (the planner's run); the merge job has no cues and skips it.
        if fam == "KT" and _hs is not None:
            _fw = _first_words(p.get("source", ""), c)
            if _fw and not _hs.spoken(c.get("hook"), _fw):
                errs.append(f"{s}: hook is not what he says - his first words are \"{_fw}\". Start the clip on the "
                            f"sentence where he SAYS the hook's claim/number/question, or write the hook from these "
                            f"words (FIRST_3_SECONDS.md rule 2)")
        # THE CINEMATIC OPENER (17 Oct 2026): a 2-6 word stock-footage search for a moving
        # shot that IS the hook's subject. Plain words only; never a person's, brand's or
        # film's name (stock libraries do not carry them and we never use film footage).
        op = c.get("opener")
        if op is not None:
            if not isinstance(op, str) or not re.fullmatch(r"[a-z][a-z ]{2,60}", op.strip()) \
                    or not 2 <= len(op.split()) <= 6:
                errs.append(f"{s}: opener must be 2-6 plain lowercase words, e.g. \"tap water pouring glass\"")
            elif re.search(r"\b(movie|film|scene|trailer|nba|nfl|celebrity|logo|jordan|kevin|trudeau)\b", op):
                errs.append(f"{s}: opener '{op}' names a film/brand/person - describe the picture instead")
        errs += lane_problems(p, c)
    # TIKTOK NEEDS ITS SHARE (30 Nov 2026, Kamay: "WB is not getting more clips"). The hold list
    # (state/tiktok_avoid.json, two strikes on the account) is right to keep pork, shellfish, GMO,
    # 'poison', drugs and disease off TikTok - but 12 of the 16 queued WB clips hit it, so his TikTok
    # inbox got ~1 a day while every other platform got 5. The list does not move; the planner
    # writes around it: at least half of every plan's clips must be TikTok-safe (hook + caption).
    try:
        _topics = json.load(open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                                              "state", "tiktok_avoid.json"))).get("topics", {})
    except (OSError, ValueError):
        _topics = {}
    if _topics and fam != "AR" and p.get("clips"):
        _held = []
        for c in p["clips"]:
            _t = (" ".join(c.get("hook") or []) + " " + (c.get("caption") or "")).lower()
            _hit = next((f"{k_} ('{mm.group(0)}')" for k_, rx in _topics.items() for mm in [re.search(rx, _t)] if mm), None)
            if _hit:
                _held.append(f"{c.get('slug')}: {_hit}")
        if len(_held) * 5 > len(p["clips"]) * 2:      # 1 Dec: 3 of every 5 (TikTok 3 a day of 5), was half
            _msg = (f"only {len(p['clips']) - len(_held)} of {len(p['clips'])} clips can go to TikTok - at least "
                    f"3 of every 5 must. Held: {'; '.join(_held)}. Pick arcs on everyday food, water, sleep, breathing, "
                    f"labels and habits, and keep these words out of hook AND caption (state/tiktok_avoid.json)")
            if STAKES_WARN: print("   ~ " + _msg)
            else: errs.append(_msg)
    print(f"{name}: {'OK' if not errs else 'PROBLEMS'} ({len(slugs)} clips)")
    for e in errs: print("   -", e)
    bad += bool(errs)
sys.exit(1 if bad else 0)
