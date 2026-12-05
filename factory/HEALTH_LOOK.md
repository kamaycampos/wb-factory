# THE WB HEALTH LOOK - measured 5 Dec 2026

Kamay, 5 Dec 2026: "in all platforms the style of WB is not good, it is driving people away ...
WE NEED THE BEST STYLE, find it and apply it." His rule since 25 Nov: find what is already working,
do not make it up. This is the same method that found KT's proven look (25 Nov): each account's
last 60 TikTok posts (yt-dlp listing = real view counts), then every cover and the frames at
0.3 / 1.5 / 3 s / middle / end of its best and typical posts, read by eye.
Evidence files (not in git): `work/health_look_2026-12-05/` (listings, covers sorted by views, frames).

## The numbers (TikTok, last 60 posts each)
| Account | What it posts | Median views | Best | Layout of its covers |
|---|---|---|---|---|
| @realbarbaraoneill | Barbara O'Neill, her own channel | **36,150** | 417,700 | 58/59 full-screen |
| @healthylivingclips | Barbara O'Neill lecture clips + shop | **15,150** | 428,600 | wide-on-black lectures 25,500 median (17) / full-screen 10,700 (43, mostly product videos) |
| @barbaraoneillclip | Barbara O'Neill tips, self-filmed | 10,350 | 472,100 | 56/59 full-screen |
| @barbaraoneill70 | Barbara O'Neill lecture/interview clips | 7,156 | **1,200,000** | 53/60 full-screen |
| @garybreckashorts | Gary Brecka podcast clips | 5,750 | 209,600 | 55/60 full-screen |
| @thekevintrudeau | Kevin's official | 3,873 | 99,300 | 51/60 full-screen |
| **@wb_organics (us)** | Kevin health clips | **114** | 481 | 57/60 wide-on-black; our 3 full-screen ones: 429, 310, 210 (median 310 vs 92 for wide) |

Weaker or dead pages checked and set aside: @ahealthyuprising_ 1,372 (product/ad posts),
@officialbarbaraoneil 1,181, @theultimatehumanpodcast 1,018, @garybreckaclips 1,527, @podcastcutupclips 363.
Kevin's money winners (@kevintrudeau_student 32,050, @trudeaumanifesting 16,350) post almost no health
clips, so they are not health evidence - that is why WB was not switched on 27 Nov.

## What the health winners share (and WB does not)
1. **The speaker fills the phone.** Full-screen 9:16 close-up in 4 of the 5 winning clip pages (53-58 of
   60 covers). WB: a 9:8 window in the middle of black, Kevin ~16% of the screen, unreadable in the grid.
2. **The health topic as a plain title, on the chest, from frame 1.** "Sparkling Water vs. Still Water"
   (564K), "Should Mothers Sleep With Their Babies?" (1.2M), "Most Effective Exercise: HIIT" (428K),
   "Is your beef nutrient dense?", "Gary Brecka on mold exposure!". Heavy sans, high contrast: white boxes
   with black letters (Brecka, healthylivingclips) or bold white with a shadow (barbaraoneill70), at
   45-60% of the height. Brecka and healthylivingclips keep it the whole clip. WB: a thin gold serif
   line above the picture.
3. **Captions small, 2-4 words, centred under the title**; Brecka's carry the key word in yellow.
4. **Clean picture** - no grade, grain or vignette. Length: medians 33-72 s (WB 52 s - fine).

## THE STYLE (switched on with KT_LOOK=cinema + KT_HEAD=health; code: shared/kt_render.py HEALTH)
- Kevin full-screen (the tracked 9:16 crop the factory already uses for YouTube), no colour grade.
- The hook as the health title: white rounded boxes, Montserrat Black near-black, as written, 1-2
  lines, just under his chin (face measured), on screen the whole clip, so every cover carries it.
- Captions: 2-3 words, white capitals, the word he is saying in yellow, centred at y=1400.
- Hooks stay as enforced (check_plan PROVEN + lane.json); their best form here is the plain health
  topic or question ("Why your vitamin C is missing", "What soy does to your testosterone").
- YouTube gets the same clip (the separate "__ytfull" copy only runs for the wide look).

## Honest limits
- Instagram (~120 views) and YouTube (median 0 since 1 Nov, also with the full-screen copy since 1 Dec)
  are held back at ACCOUNT level (Instagram "unoriginal content" flag + link ban; YouTube 0 whatever the
  look). A look cannot fix those; TikTok is where this is measured.
- WB's own full-screen sample is 3 posts. The outside evidence is strong; ours is a hint.

## Switched on, verified
- 4 Dec 10:33 pm DC: repo vars KT_LOOK=cinema + KT_HEAD=health. 9 of the 10 queued never-posted clips re-built
  in it and took their slots; WHY-MOST-PEOPLE-BREATHE-WRONG failed the caption-sync gate and keeps its wide file.
- First post: A-HOT-TUB-BOOSTS-YOUR-ENERGY, 5 Dec 8:23 am DC, all 4 platforms. Read back: TikTok 7715809343370808590
  (served 720x1280 max - TikTok/Buffer's cap, the same as before) and YouTube lz8bJISeV3o (1080x1920), both
  showing the title boxes and yellow-word captions.

## The check - 19 Dec 2026
WB TikTok typical (median) views of health-look clips vs the 14 days before the switch (median ~92-114).
Also Instagram skip rate (46-47% now), YouTube views, and TikTok AVERAGE WATCH TIME in Buffer Insights
(publish.buffer.com/insights/6b135d068541f09ecb4da08e; 5 Nov-4 Dec: 15.46 s over 24 posts, 3,866 views; per-post
watch time is there too). Baseline from look_check.py on 4 Dec: TikTok 222.5, IG 118.5, skip 47.2%, YT 0. Better or equal: stays. Worse: delete the
repo variable KT_HEAD and set KT_LOOK back to archive (two commands), and the wide look returns.
