#!/usr/bin/env python3
"""What does Meta itself say about our Facebook PAGE's reach? Read-only, counts only.

Written 6 Dec 2026 (FB_VIEWS.md): every WB Facebook reel since ~31 Oct shows 0 plays on the
public page while KT's page, fed the same kind of clip by the same code, gets ~200 each.
This asks Meta for: page-level numbers, per-reel insights (plays, reach, watch time),
per-reel status (publishing / copyright check / eligibility). The repo logs are PUBLIC:
it prints numbers and Meta's error text only - no token, no page name, no captions.
"""
import json
import os
import statistics

import requests

G = "https://graph.facebook.com/v21.0"
T = 30
page = os.environ["FB_PAGE_ID"]
tok = os.environ["FB_ACCESS_TOKEN"]
N = int(os.environ.get("FB_DIAG_N", "40"))


def get(path, **params):
    params["access_token"] = tok
    try:
        r = requests.get(f"{G}/{path}", params=params, timeout=T)
        return r.json()
    except Exception as e:                                      # noqa: BLE001
        return {"error": {"message": str(e)[:120]}}


def err(d):
    e = d.get("error") or {}
    return f"ERROR {e.get('code')}/{e.get('error_subcode')}: {str(e.get('message'))[:140]}" if e else ""


print("== PAGE ==")
for f in ("fan_count", "followers_count", "category", "is_published", "verification_status",
          "has_transitioned_to_new_page_experience", "is_eligible_for_branded_content",
          "is_restricted"):
    d = get(page, fields=f)
    print(f"  {f:42} {err(d) or json.dumps(d.get(f))}")

dt = get("debug_token", input_token=tok).get("data", {})
print(f"  {'key app_id / app / type':42} {dt.get('app_id')} / {dt.get('application')} / {dt.get('type')}")
print("  (an app in Development mode shows its posts ONLY to people with a role on the app - see FB_VIEWS.md)")

print("\n== PAGE INSIGHTS (28 days unless said) ==")
for m, period in (("page_impressions_unique", "days_28"), ("page_impressions", "days_28"),
                  ("page_impressions_organic_unique_v2", "days_28"),
                  ("page_posts_impressions_organic_unique", "days_28"),
                  ("page_video_views", "days_28"), ("page_media_view", "days_28"),
                  ("page_views_total", "days_28"), ("page_follows", "day"),
                  ("page_daily_follows_unique", "days_28")):
    d = get(f"{page}/insights", metric=m, period=period)
    if err(d):
        print(f"  {m:42} {err(d)}")
        continue
    vals = [(v.get("end_time", "")[:10], v.get("value")) for x in d.get("data", []) for v in x.get("values", [])]
    print(f"  {m:42} {vals[-3:] if vals else 'no data'}")

print(f"\n== LAST {N} REELS ==")
reels, url, params = [], f"{G}/{page}/video_reels", {
    "fields": "id,created_time,length,status,published,is_crossposting_eligible,"
              "copyright_check_information,content_category",
    "limit": 25, "access_token": tok}
while url and len(reels) < N:
    d = requests.get(url, params=params, timeout=T).json()
    if err(d):
        print("  list:", err(d))
        break
    reels += d.get("data", [])
    url, params = (d.get("paging") or {}).get("next"), None
reels = reels[:N]
print(f"  reels listed: {len(reels)}")

METRICS = ("blue_reels_play_count", "fb_reels_total_plays", "post_impressions_unique",
           "post_video_avg_time_watched", "post_video_followers", "post_media_view")
seen_err = {}
rows = []
for r in reels:
    row = {"day": r.get("created_time", "")[:10], "len": round(float(r.get("length") or 0)),
           "pub": (r.get("status") or {}).get("publishing_phase", {}).get("status"),
           "video": (r.get("status") or {}).get("video_status"),
           "xpost_ok": r.get("is_crossposting_eligible"),
           "copyright": json.dumps((r.get("copyright_check_information") or {}).get("status"))[:60]}
    for m in METRICS:
        d = get(f"{r['id']}/video_insights", metric=m)
        if err(d):
            seen_err.setdefault(m, err(d))
            continue
        v = [x.get("values", [{}])[0].get("value") for x in d.get("data", [])]
        row[m] = v[0] if v else None
    rows.append(row)

for m, e in seen_err.items():
    print(f"  metric {m}: {e}")
print("  day        len pub        video   xpost  plays  fb_plays reach  avg_ms  copyright")
for x in rows:
    print(f"  {x['day']} {x['len']:>4} {str(x['pub'])[:10]:10} {str(x['video'])[:7]:7} "
          f"{str(x['xpost_ok'])[:5]:5} {str(x.get('blue_reels_play_count')):>6} "
          f"{str(x.get('fb_reels_total_plays')):>8} {str(x.get('post_impressions_unique')):>5} "
          f"{str(x.get('post_video_avg_time_watched')):>7}  {x['copyright']}")
for m in ("blue_reels_play_count", "post_impressions_unique"):
    v = [x[m] for x in rows if isinstance(x.get(m), (int, float))]
    if v:
        print(f"  {m}: n={len(v)} median={statistics.median(v)} max={max(v)} zeros={v.count(0)}")

# POST TEST (6 Dec 2026, after the app went Live): proves the Reels upload route still works
# WITHOUT publishing anything - a 3-second black clip is uploaded as a DRAFT, then deleted.
if os.environ.get("FB_POST_TEST") == "1":
    import subprocess
    import time
    print("\n== POST TEST (draft, deleted after) ==")
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "lavfi", "-i", "color=c=black:s=1080x1920:d=3",
                    "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo", "-shortest",
                    "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", "t.mp4"], check=True)
    s = requests.post(f"{G}/{page}/video_reels", data={"upload_phase": "start", "access_token": tok}, timeout=T).json()
    vid, up = s.get("video_id"), s.get("upload_url")
    print("  start:", "ok" if vid else err(s))
    if vid:
        with open("t.mp4", "rb") as fh:
            u = requests.post(up, data=fh, timeout=120, headers={
                "Authorization": f"OAuth {tok}", "offset": "0",
                "file_size": str(os.path.getsize("t.mp4")), "Content-Type": "application/octet-stream"})
        print("  upload:", u.status_code, "ok" if u.ok else str(u.text)[:150])
        f = requests.post(f"{G}/{page}/video_reels", timeout=T, data={
            "access_token": tok, "video_id": vid, "upload_phase": "finish",
            "video_state": "DRAFT", "description": "test"}).json()
        print("  finish (DRAFT):", "ok" if f.get("success") else err(f) or str(f)[:150])
        time.sleep(10)
        d = requests.delete(f"{G}/{vid}", params={"access_token": tok}, timeout=T).json()
        print("  deleted:", "ok" if d.get("success") else err(d) or str(d)[:150])
