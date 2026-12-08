# WB FACEBOOK = 0 VIEWS: THE CAUSE (measured 6 Dec 2026, ~3:30 am UTC / Sat 5 Dec ~10:30 pm DC)

Kamay, 5 Dec 2026: WB's Facebook page has had ~0 views since the start; he wants to "crack the code"
on Facebook as a PAGE. Method: every play count read off the pages themselves in Chrome (the reels
tab shows each reel's plays), Meta's API asked by `fb_diag.py` / workflow `fb_diag` (read-only,
counts only, runs 47601482677 + 47601780705), Meta's developer dashboard and docs read in Chrome.
Screenshots (not in git): `work/fb_views_2026-12-06/`.

## The answer in one line
**Every WB reel the machine has posted since 29 Oct went out through a Meta app that is still in
DEVELOPMENT MODE, and Meta shows content made by a development-mode app ONLY to people who hold a
role on that app. Nobody else can see those reels, so they get 0.** [Likely - strong; every
measured fact fits, see the test below that makes it Certain]

## The evidence
| Fact | How we know | Tag |
|---|---|---|
| WB page `WB.organicsno1` (id 61595435722094): **183 reels; the newest 159 show 0 plays** (every reel 31 Oct 19:52 UTC -> 6 Dec) | reels tab read in Chrome, all 183 loaded | [Certain] |
| The only WB reels with plays are the **20 oldest (15-29 Oct): 2-261 plays** (261, 257, 177, 127, 89, 58...); 29-31 Oct machine reels: 1 play each, then 0 | same read; ids matched to `state/manifest.json` | [Certain] |
| 15-29 Oct **Facebook was posted BY HAND** (Kamay's decision 15 Oct, review 29 Oct); the machine took over FB from 29 Oct. The manifest holds 164 FB posts, the page 183: the ~20 extra = the hand posts = the only ones with plays | MASTER_HISTORY 15 Oct block; manifest counts | [Certain] |
| KT page "What do you want?" (id 61595924525556, 28 followers): Kevin clips posted **by hand** until 6 Dec -> **median 216 plays over its last 30 reels**, 0 zeros, best 2,600. **Its first machine-posted reel (KT_LASERFOCUS, 6 Dec 01:28 UTC) shows 1 play** | reels tab read in Chrome; kt manifest | [Certain] numbers, [Likely] for the 1 (only ~2 h old when read) |
| WB's posting key belongs to app **KT_Student (1375569221086887), type PAGE**, and that app is **"Modo: En desarrollo"** | fb_diag debug_token line; developers.facebook.com/apps screenshot `meta_app_kt_student_development_mode.jpg` | [Certain] |
| Meta's rule: in development mode only users with a role can see data the app generates; it becomes visible to non-role users when the app switches to Live (docs "Modos de las apps", updated 5 May 2025) | developers.facebook.com/docs/development/build-and-test/app-modes, read in Chrome | [Certain] |
| The "1 play" on 29-31 Oct reels = a role user (Kamay, app admin) watching | fits the rule; not proven per view | [Likely] |
| Meta API sees nothing else wrong: all 40 newest WB reels `published`, `ready`, copyright check `matches_found: false`, crossposting eligible; page published, category "Fan page", 1 follower, not verified | fb_diag run 47601482677 | [Certain] |
| Same app posts WB/KT **Instagram** and those get strangers' views (WB IG ~120) -> Instagram publishing is not hidden the same way; the hiding is Facebook-side | metrics.json | [Likely] |

What it is NOT (ruled out by the numbers above): not the "Unofficial Fan Page / This is @kamay" bio (KT's page has the
same and gets ~216), not copyright matching (none found), not video length/quality (same files get views on IG/TikTok),
not a removed/unpublished reel (all `published`).

**Page Insights / Page quality were NOT read:** Chrome is signed in as Kamay Herranen, whose profile list holds
"What do you want?", "Kevin Trudeau Wisdom", "WB.Organics" (a different page) - not WB.organicsno1. That needs the
WB login ("Camilo Herranen" / iknowwhatisneeded@gmail.com). The API cannot read insights either: both keys lack
`read_insights` ((#200) on every reel metric).

## The test that makes it Certain (1 minute, any non-role person)
Someone who is NOT Kamay and has no role on KT_Student (Yaren works) opens, signed in on their own Facebook:
facebook.com/reel/1852274352475895 (WB, machine-posted 5 Dec). "This content isn't available" or a page with no
such reel = confirmed. Or simply: switch the app to Live and watch the plays of new reels (below).

## Same disease, KT and the DMs
- **KT Facebook went automatic 6 Dec ~00:07 UTC through the same app** -> from now on KT FB reels are also
  invisible to the public (KT_LASERFOCUS: 1 play) until the app is Live. [Likely]
- **The KT Facebook comment -> DM "proof" (6 Dec 02:39 UTC) came from Kamay's own personal profile = an app admin.**
  A stranger's comment -> DM is unproven while the app is in development mode. [Likely risk, not tested]

## How Facebook pages that post speaker/health clips win (measured 6 Dec, reels tab, newest first)
| Page | Followers | Reels read | Median plays (last 30) | Range | Zeros | Notes |
|---|---|---|---|---|---|---|
| Barbara O'Neill fans | 189K | 14 | **476,000** | 38K-1.3M | 0 | reposted lecture clips, even other accounts' watermarks ("Follow @barbara_oneill_selfheal"); big topic title on top ("ROOT CANAL / Danger"); caption = hashtags only; 90 s; 4.6K shares on one |
| Kevin Trudeau Secrets (page as new as ours, id 6159...) | 8.5K | 130 | **1,000** | 175-50K | 0 | Kevin clips, burned-in captions; caption = a short story, then hashtags; **no "comment X", no link in the caption** (link only in the page bio); **3 posts/day, ~3-4 h apart**; 33 s sample |
| Gary brecka health tips | 20K | 39 | **1,500** | 209-8.1K | 0 | Gary podcast clips |
| Gary brecka Lectures | 24K | 80 | **685** | 159-32K | 0 | lecture clips |
| Dr Barbara O'Neill fan club | 34K | 4 visible | 1,400 | 660-40K | 0 | |
| Kevin Trudeau Teachings | 44 | 40 | 8 | 0-68 | 2 | small affiliate page ("Ad/Affiliate link" in bio) - loses |
| **KT "What do you want?" (hand-posted)** | 28 | 135 | **216** | 1-2,600 | 0 | |
| **WB.organicsno1 (machine since 29 Oct)** | **1** | 183 | **0** | 0-0 | **30/30** | |

What the winners share [Certain for these pages, Likely as a cause]: reposted speaker clips are NOT punished on
Facebook pages (the 476K page reposts with others' watermarks); captions sell nothing - no comment-keyword ask, no
product line, link only in the bio; 3/day spaced; the topic is a big title on screen. WB's current FB caption ends
"Kevin Trudeau founded World's Best Nutritionals & Organics. Comment HEALTH and we'll DM you the link to World's
Best Daily." - and WB's key cannot send Facebook DMs at all (no `pages_messaging`), so that promise is never kept.
None of this matters until the reels are visible; measure first, then change captions.

## Proposed (each waits for Kamay's yes - Meta app settings are his)
1. **Switch app KT_Student to Live** (developers.facebook.com -> KT_Student -> Mode toggle; Meta asks for a privacy
   policy URL, app icon and category first). Meta's docs: everything made in development mode, including the 159
   hidden WB reels and the new KT reels, becomes visible to everyone at the switch. RISK [Guessing]: in Live a
   Business app's standard-access permissions only work for assets of its own business or role users; WB's key is a
   system user of the wb_organics portfolio while the app sits in WealthFrequency, so WB posting could break.
   Check right after: `check_keys` + the next WB/KT post read back; if posting breaks, switch back (one click) and
   give WB its own app inside the wb_organics portfolio instead.
   **Until then, KT FB posts are invisible too** -> either Live tonight, or KT FB back to hand posting
   (`KT_PLATFORMS_OFF=facebook` on kt-machine).
2. **Add `read_insights` (+ `pages_messaging` for WB) to both page keys** when the keys are re-made, so the machine
   measures FB plays/reach itself (today the metrics show FB likes/comments only, never views).
3. **After 7 days of visible reels, test the winners' caption** on WB Facebook: story + hashtags, no "Comment HEALTH",
   no product line (RULE 24 says FB asks for the comment - changing that is his call).

## Check after the switch
Re-read the WB reels tab: plays on the 159 old reels and on each new reel at +24 h. Plays > 0 from strangers on new
reels = cause confirmed [Certain]. Baseline to beat: KT hand-posted median 216, WB hand-posted Oct 2-261.

## DONE 6 Dec ~03:20 UTC (Kamay: "Yes, switch to Live")
- App KT_Student settings: privacy-policy + data-deletion URL `https://kamaycampos.github.io/kt-machine/privacy.html`
  (new page, kt `d33d0c2d`), category "Negocios y paginas". Then Publicar -> **"Tu app se publico correctamente"**;
  dashboard now says **"Modo: Publicada"** [Certain, read in Chrome].
- Right after: `check_keys` WB (run 47603040634) + KT (47603043235) reach all their accounts as before [Certain].
  **WB Reels upload proven in Live**: fb_diag post test (run 47603300990) = start ok, upload 200, finish as DRAFT ok,
  draft deleted [Certain] - nothing visible was posted. The "Guessing" risk (WB key breaking in Live) did not happen.
- Undo if ever needed: developers.facebook.com -> KT_Student -> Publicar -> "Anular publicacion".
- **Check:** scheduled task `wb-fb-live-check` (Mon 7 Dec 8 pm DC) re-reads WB + KT reel plays; new machine reels
  with plays well above 1 = cause CONFIRMED.

## CHECK 7 Dec 2026 ~8 pm DC (~41 h after Live) - read in Chrome, reels tabs, post times from each manifest
**KT "What do you want?"** (28 followers) - 10 machine reels since 6 Dec 01:00 UTC:
261, 312, 287, 181, 42, 1, 13, 174, 2, 2 plays (oldest first). Reel 1481023790624722 went **1 -> 261**.
The 5 reels older than 24 h: median **261** vs hand-posted median 216. The rest are under 24 h and still growing.
**WB.organicsno1** (1 follower) - 9 machine reels since 6 Dec 03:20 UTC: 5, 25, 0, 0, 10, 5, 2, 5, 4 (median 5).
Older machine reels (29 Oct - 5 Dec): still dead. Only 4 show plays > 1 (2-3 each, all from 1-5 Dec); the rest 0-1.
Hand posts from Oct unchanged (1-261).

**Verdict:**
- Development mode was the cause: **CONFIRMED [Certain]**. KT went from 1 play to the hundreds, at or above its hand-posted level.
- The old hidden reels did **not** come back after the switch [Certain]. Meta's docs said they would; they did not. They stay buried.
- WB new reels are visible (25 max), but reach is about 50x below KT [Certain]. Likely reasons: the page has 1 follower,
  and 159 zero-play reels in a row taught Facebook the page is dead [Guessing]. The app is not the problem any more,
  so the next lever is WB's content and captions (Proposed 3), not Meta settings. Re-read WB at +7 days.
