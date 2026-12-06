#!/usr/bin/env python3
"""Comment -> DM, checked against a fake Meta API. Run: python3 dm/test_dm_reply.py

Proves: a whole-word keyword in any case gets ONE DM, 'brainstorm' does not,
comments older than Meta's 7-day window are skipped, the member's own comments
are skipped, a comment the account already answered (Meta's own rule) is skipped,
a second run sends nothing twice, the link always rides, every answered comment gets ONE public
reply (Instagram /replies, Facebook /comments pointing to Messenger requests), and while WB's
Instagram link ban lasts (my_brand/offers.json) only Facebook is answered."""
import json
import os
import sys
import tempfile
from datetime import datetime, timedelta, timezone

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dm_reply as m

now = datetime.now(timezone.utc)
iso = lambda d: (now - d).strftime("%Y-%m-%dT%H:%M:%S+0000")
sent = []


class R:
    content = b"x"

    def __init__(self, j):
        self._j = j

    def json(self):
        return self._j


def get(url, params=None, timeout=None):
    if url.endswith("/IG"):
        return R({"username": "me_myself"})
    if url.endswith("/IG/media"):
        return R({"data": [{"id": "M1", "timestamp": iso(timedelta(days=1))}]})
    if url.endswith("/M1/comments"):
        return R({"data": [
            {"id": "c1", "text": "Brain!", "timestamp": iso(timedelta(hours=2)), "username": "ann"},
            {"id": "c2", "text": "brainstorm idea", "timestamp": iso(timedelta(hours=2)), "username": "bob"},
            {"id": "c3", "text": "BRAIN", "timestamp": iso(timedelta(days=9)), "username": "old"},
            {"id": "c4", "text": "money please", "timestamp": iso(timedelta(hours=1)), "username": "cy"},
            {"id": "c5", "text": "Comment BRAIN for the link", "timestamp": iso(timedelta(hours=1)), "username": "me_myself"},
            {"id": "c6", "text": "MONEY", "timestamp": iso(timedelta(hours=1)), "username": "dee",
             "replies": {"data": [{"username": "me_myself"}]}}]})
    if url.endswith("/PG/video_reels"):
        return R({"data": [{"id": "V1"}]})
    if url.endswith("/V1/comments"):
        return R({"data": [
            {"id": "f1", "message": "MONEY", "created_time": iso(timedelta(hours=3)), "from": {"id": "u9"}},
            {"id": "f2", "message": "money", "created_time": iso(timedelta(hours=3)), "from": {"id": "PG"}}]})
    raise AssertionError(url)


public = []


def post(url, params=None, json=None, timeout=None):
    if url.endswith("/replies") or url.endswith("/comments"):
        public.append((url.split("/")[-2], url.split("/")[-1], (params or {}).get("message", "")))
        return R({"id": "r1"})
    sent.append((json["recipient"]["comment_id"], json["message"]["text"]))
    return R({"message_id": "mid"})


m.requests.get, m.requests.post = get, post
m.STATE = os.path.join(tempfile.mkdtemp(), "dms.json")
os.environ.update(DM_AUTO="on", OFFER_URL="https://example.com/me", KT_CTA_KEYWORDS="BRAIN,MONEY",
                  IG_USER_ID="IG", IG_ACCESS_TOKEN="it", FB_PAGE_ID="PG", FB_ACCESS_TOKEN="ft")
m._ig_link_ban = lambda: ""          # the normal case: Instagram and Facebook both answered
m.run()
first = sorted(c for c, _ in sent)
m.run()
assert first == ["c1", "c4", "f1"], first
assert len(sent) == 3, "a second run must send nothing"
assert all("https://example.com/me" in t for _, t in sent)
assert set(json.load(open(m.STATE))["sent"]) == {"c1", "c4", "f1"}
pub = {c: (kind, text) for c, kind, text in public}
assert len(public) == 3 and sorted(pub) == ["c1", "c4", "f1"], public
assert pub["c1"][0] == pub["c4"][0] == "replies" and pub["f1"][0] == "comments", public
assert "Messenger" in pub["f1"][1], "Facebook reply must point to Messenger requests"
assert all("Messenger" not in x[2] for x in public if x[1] == "replies")

# WB's Instagram link ban (until 2 Jan 2027): Instagram is skipped, Facebook still answered
sent.clear(); public.clear()
m.STATE = os.path.join(tempfile.mkdtemp(), "dms.json")
m._ig_link_ban = lambda: "2027-01-02"
m.run()
assert sorted(c for c, _ in sent) == ["f1"], sent
print("comment -> DM: all checks pass")
