"""Did the health look win? (5 Dec 2026, factory/HEALTH_LOOK.md)

Compares the typical (median) views of clips built in the health look with the clips posted in the
14 days before the switch: TikTok (state/tiktok.json), Instagram views + skip rate and YouTube views
(state/metrics.json, latest reading per clip). Only clips at least 3 days old count, so a fresh
clip's small number does not drag the new look down.

    python3 factory/look_check.py            # the switch date is read from HEALTH_LOOK.md's default
    python3 factory/look_check.py 2026-12-05

Verdict: new median >= old median on TikTok -> the look stays. Worse -> back to the wide look:
    gh variable delete KT_HEAD -R kamaycampos/wb-factory
    gh variable set KT_LOOK -b archive -R kamaycampos/wb-factory
"""
import datetime as dt
import json
import os
import statistics as st
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
STATE = os.path.join(HERE, "..", "state")
SWITCH = sys.argv[1] if len(sys.argv) > 1 else "2026-12-05"


def med(xs):
    xs = [x for x in xs if x is not None]
    return (round(st.median(xs), 1), len(xs)) if xs else ("-", 0)


def main():
    sw = dt.datetime.fromisoformat(SWITCH)
    old_from = sw - dt.timedelta(days=14)
    ripe = dt.datetime.utcnow() - dt.timedelta(days=3)
    man = json.load(open(os.path.join(STATE, "manifest.json")))["clips"]
    look = {c["file"]: c.get("look", "") for c in man}
    posted = {c["file"]: c.get("posted_at") for c in man}

    def group(f):
        p = posted.get(f)
        if not p:
            return None
        t = dt.datetime.fromisoformat(p[:16])
        if t > ripe:
            return None
        if "health" in look.get(f, ""):
            return "new"
        if old_from <= t < sw and "health" not in look.get(f, ""):
            return "old"
        return None

    tt = json.load(open(os.path.join(STATE, "tiktok.json"))).get("videos", {})
    met = {}
    for x in json.load(open(os.path.join(STATE, "metrics.json"))):
        if x["file"] not in met or x["at"] > met[x["file"]]["at"]:
            met[x["file"]] = x
    rows = {"old": {"tt": [], "ig": [], "skip": [], "yt": []}, "new": {"tt": [], "ig": [], "skip": [], "yt": []}}
    for f in set(posted):
        g = group(f)
        if not g:
            continue
        if f in tt:
            rows[g]["tt"].append(tt[f].get("view_count"))
        m = met.get(f, {})
        ig = m.get("instagram") or {}
        rows[g]["ig"].append(ig.get("views"))
        rows[g]["skip"].append(ig.get("reels_skip_rate"))
        rows[g]["yt"].append((m.get("youtube") or {}).get("views"))
    print(f"Health look since {SWITCH} vs the 14 days before (clips 3+ days old)")
    for k, name in (("tt", "TikTok views"), ("ig", "Instagram views"), ("skip", "Instagram skip %"), ("yt", "YouTube views")):
        (a, na), (b, nb) = med(rows["old"][k]), med(rows["new"][k])
        print(f"  {name:18s} before {a} ({na} clips)   health look {b} ({nb} clips)")
    (a, na), (b, nb) = med(rows["old"]["tt"]), med(rows["new"]["tt"])
    if nb < 5:
        print("VERDICT: too early - fewer than 5 health-look TikTok clips are 3+ days old")
    elif b >= a:
        print("VERDICT: the health look STAYS (TikTok median equal or better)")
    else:
        print("VERDICT: WORSE on TikTok - go back to the wide look (commands at the top of this file)")


if __name__ == "__main__":
    main()
