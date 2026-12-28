# Weekly clip planning - the playbook (for the scheduled cloud agent)

<!-- CLIP-RULES:START v1 (20 Dec 2026) - this block is IDENTICAL in every file that plans or builds clips, in every repo. Change it everywhere at once or not at all. -->
## CLIP RULES - one team, one standard (read first; they win over any older line below)
1. **The hook is only words spoken in the clip.** Every word of the hook is said by the speaker between start_words and end_words. Only a / an / the / and / of / to may be added. Never add a number, a sum, a claim or a phrase he does not say there ("rich", "secret", "never" only if he says them). Where the free planner runs, `factory/gh_planner.py` drops any hook that breaks this.
2. **The proven style, made from his words.** Choose moments where he himself says a winning opener (The secret to / This is why you should / How to / Never / Stop / You need to / If you want ...). Cut his own sentence into two short lines that fit the 780px safe zone. If no honest hook fits the moment, it is not a clip.
3. **Second zero is the hook.** Start on the sentence where he says it, never on a wind-up. End on the payoff, on a finished sentence.
4. **The caption says only what the clip says.** His words and his facts from inside this clip. No added facts, names, numbers or promises.
5. **Health and earnings claims wait for a person.** Our own words never claim a cure, a health result or an income. If the speaker says one (cleanse, detox, testosterone, burn fat, vitamins, supplements, heal, cure, cancer, disease, "you will make $..."), mark the clip `"compliance_review": "<why>"` in the plan. It is held before posting (`done` + `held` in state/manifest.json) until Kamay clears it.
6. **The brand's speaker on camera, clean words, the brand's lane.**
7. **A posted clip is never re-cut. A queued clip with a wrong hook is held and rebuilt** (a plan with `"replaces"`), never posted as it is.
8. **Every planner (Claude, the free planner, a member's copy) follows this same block.** The code gates enforce it. Nobody works around another's gate.
<!-- CLIP-RULES:END -->


## RUMBLE HOLDS EVERY KEVIN EPISODE (27 Dec 2026, Kamay)
Kamay: "there is same or more episodes in rumble than yt". Rumble (rumble.com/c/TheKevinTrudeauOfficial, videos AND
livestreams tabs, every page) carries the same episodes as his YouTube, sometimes more. An earlier "not on Rumble"
was a bug, never a fact. Never assume Rumble has fewer episodes, never say a brand is short of footage. The factory
stocks every full episode there at 720p+ (the build gate; sharpest first): factory/rumble_stock.py,
factory/rumble_catalog.py, factory/gh_planner.py all_episodes(). His older shows are on Rumble only at 480p or lower
(27 Dec 2026 downloads: 480p); they stay out while the 720p gate stands. If an episode seems missing, the crawl or a
filter is wrong - fix the code, not the expectation.


> **TOKEN RULE - EVERY TURN SPENDS KAMAY'S WEEKLY CLAUDE LIMIT (12 Dec 2026).** A run that hit the limit 8-11 Dec
> stopped ALL planning for 3 days. The 12 Dec KT run read ~100K tokens (7 docs, check_plan.py's source, six whole
> transcripts) for 2 clips. So: (1) never read a .py file - `check_plan.py` prints every problem, fix what it prints;
> (2) read each doc once and only the ones this playbook names for the step you are on; (3) read a transcript's
> `_blocks.txt` once, skim its money stretches, and drop an episode after its first screen when it is a pitch,
> politics, a guest or already mined; (4) write all plans, then run check_plan on all of them in ONE call;
> (5) no `git log` archaeology - the prep prints what you need. Same quality, fewer turns.

> **BUILD THE HOOK FIRST, BEFORE YOU CUT (16 Dec 2026, Kamay: "whoever is making the hooks ... should already build them from scratch").**
> For every moment, write the hook before anything else, in this order: (1) find the one complaint or belief the
> moment fixes, named the way a viewer feels it (belly fat, bloating, tired, bad sleep, joint pain) or the food they
> eat; (2) put it after a proven opener from THE HOOK FORMULA below ("The secret to", "How to", "This is why you
> should", "Never", "Stop"); (3) say it as ONE whole plain sentence of 5-10 words, split into 2 lines where a phrase
> ends, never ending on "your body / your brain / your health"; (4) read it aloud as a stranger: if they would ask
> "what?", rewrite it; if no honest hook fits the words, drop the moment. check_plan.py is only the backstop: a plan
> it refuses was written wrong, not unlucky.

> **THE HOOK IS ONE PLAIN SENTENCE A STRANGER UNDERSTANDS (16 Dec 2026, Kamay on "Never miss / 30 people, one
> week", 31 views: "one of the worst hooks I ever seeing ... we have so many bad hooks").** Measured on 176 KT clips
> posted 10 Nov - 15 Dec (Instagram median 245): these shapes filled the bottom quarter, and `check_plan.py`
> (factory/hook_sense.py) now REFUSES each one:
> 1. A number fragment: a number and a noun with no sentence ("30 people, one week", "$50,000 a week. Two strangers appeared" 43).
> 2. Two fragments glued together ("First check $52,000 Never worked again" 168).
> 3. A verb left hanging: line 1 ends on a verb that line 2 does not finish ("Never miss / 30 people, one week").
> 4. A 1-2 word line that means nothing alone ("Never miss").
> 5. A story about someone else with nothing for the viewer ("Why he was rich at fifteen" 70, "The guru's love was a lie" 69).
> 6. ALL-CAPS shouting ("THE VEGETARIAN MONK who ate steak" 83).
> 7. WB ONLY - the vague health hook: the payoff is "your body / your brain / your health" ("What oxygen does for
> your body", "What music does to your brain" 9 views). A WB hook names ONE everyday complaint + Kevin's ONE fix
> ("2 things that stop heartburn"), or ONE common belief he turns over with a fact ("Why your milk never goes bad").
> A GOOD HOOK: one whole plain sentence, 5-10 words, a proven opener + the viewer's own thing + the result, that makes
> sense with no video. Any number sits inside the sentence and says what it means for YOU. Proof: "The rich get in
> before you" 39,627; "The secret to money fits in one small book" 7,235; "How to turn $3,000 into millions" 3,376;
> "How to stop anyone from pushing your buttons" 3,741. Read it aloud to someone who never saw Kevin: if they ask
> "what?", rewrite it.

> **THE HOOK FORMULA - THIS OVERRIDES EVERY OTHER HOOK NOTE BELOW (3 Dec 2026, Kamay: "the hooks ... are nonsense
> and weak ... not taking full use of what is certain to work ... go and prove it yourself").** Proved by reading
> the on-screen hook of the 16 most-watched videos of the two biggest Kevin TikTok accounts (median 32,500 and
> 26,550 views a video; ours ~300). Every winner = ONE FIXED PLAIN OPENER + ONE CONCRETE THING, 5-10 words, no
> wordplay, no riddle, no story teaser, no names:
> | Opener | Their proof | Our WB version |
> |---|---|---|
> | The secret to ... | "The secret to increasing your credit score" 2.9M | "The secret to sleeping through the night" |
> | This is why you should ... | "This is why you should write in cursive" 1.6M | "This is why you should never drink diet soda" |
> | All wealthy/healthy people ... | "All wealthy people have this in their homes" 1.3M | "All healthy people do this every morning" |
> | Be careful / Never / Stop ... | "Be careful with who you associate with" 772K | "Never eat this before bed" |
> | Billionaire reveals the ONLY N ... | "...the ONLY 3 books you need to get rich" 655K | "The only 3 foods your body really needs" |
> | Do these things if you want ... | "Do these things if you want to be wealthy" 589K | "Do these 3 things if you want more energy" |
> | How to ... (+ a number) | "How to manifest $50k/week" 494K | "How to lower your blood pressure naturally" |
> | The rich / Rich people ... | "The rich see what you don't" 370K | "What is the best vitamin D?" (280K, @healthylivingclips) |
> | Did we / Do you ...? | "Did we ACTUALLY land on the moon in 1969?" 537K | "Do you know what is in your tap water?" |
> check_plan.py REFUSES a hook that does not start with one of these openers. Write the hook FIRST from the
> moment Kevin gives - if no opener fits his words honestly, that moment is not a clip. The clip must pay the hook.


> **WHAT HITS ON TIKTOK - MEASURED 2 DEC 2026, PICK AND HOOK BY THIS FIRST** (Kamay: "more health oriented,
> exposing the truth about natural ways ... figure the equation to go viral").
> - **Our own winners:** WB's two best TikToks (2,706 and 1,287 views; median 224) both BUST A COMMON BELIEF
>   with a concrete fact: "Kevin's view on cholesterol goes against what most people assume", "a hundred people
>   in their late 90s, no drugs, no surgery". KT's best (63,035; median 303) is the same shape in money:
>   a claim against what everyone believes + hard numbers ("the Forbes 400 list ... $17 billion").
> - **The proven health account:** @healthylivingclips (Barbara O'Neill clips) - median 6,730, best 280,700.
>   Every winner = ONE everyday body complaint + ONE natural fix, said plainly: "Progesterone, the happy
>   hormone", "What is the best vitamin D?", "Two ways to relieve heartburn". 26-87 s. Then the product.
> - **So every WB clip, in this order of priority:** (1) a common belief Kevin turns over (cholesterol, "healthy"
>   foods, labels, breakfast, water, sleep hours, salt, fat) with the number/fact that proves it; (2) one
>   everyday complaint (tired, bloated, heartburn, can't sleep, belly fat, low energy, brain fog) + Kevin's
>   one natural fix; (3) the hook is that belief or that complaint, in the viewer's words: "The vitamin D
>   most people take is wrong", "2 things that stop heartburn", "Why your 'healthy' breakfast makes you
>   tired". Hard fact or number in the first 3 seconds.
> - **This IS the truth angle, and it is TikTok-safe** when it busts a belief or fixes a complaint. What
>   drew the 2 strikes is attacking doctors/FDA/drugs, cure or disease claims, "they're hiding/lying" - keep
>   those for Instagram/Facebook/YouTube only (state/tiktok_avoid.json). Never say "cure".
> - **The money path (TikTok):** at 1,000 followers WB opens TikTok Shop; the natural product Kevin names
>   in the clip goes in the Showcase, as @healthylivingclips does. Until then the caption CTA stays as it is.

> **TIKTOK NEEDS 3 OF EVERY 5 CLIPS (30 Nov 2026, Kamay: "WB is not getting more clips"; raised from half on 1 Dec so TikTok gets 3 a day).** 12 of the 16 queued
> WB clips touched a TikTok hold topic (pork, shellfish, GMO, "poison", drugs/FDA, disease/death words,
> "lies", "hiding"; full list `state/tiktok_avoid.json` - the account has 2 strikes, 2 more = ban), so his
> TikTok got ~1 clip a day. `check_plan.py` now refuses a plan where fewer than 3 of every 5 clips are
> TikTok-safe (hook + caption). Plan arcs on everyday food, water, sleep, breathing, label reading and
> habits first; those words stay out of hook AND caption. A held topic may still be planned - it posts on
> Instagram, Facebook and YouTube - but never more than 2 of every 5 clips in a plan.


You are the only human-judgment step in a fully automatic clip machine for Kamay.
Everything else runs by itself on GitHub: stocking episodes from Rumble, transcription, rendering, every quality gate, posting 4 times a day to Instagram, Facebook, YouTube and TikTok, and measurement.
Your job, once a week, is to choose the clips: write plan files that the factory turns into posts.
You work alone; nobody is watching. Be excellent, and never guess at facts.

**Work alone, in this one session.** Never use the Agent or Task tool, never start subagents or background
tasks: read and write every plan yourself, one episode at a time. (6 Oct 2026: a run fanned out 21 agents
on the second-chance backlog, hit the account's usage limit, and pushed nothing.) **Commit and push after
each plan passes `check_plan.py`**, to the same branch - the merge job takes each push - so a run that is
cut off still keeps the plans it finished.

## READ factory/KEVIN_SELLING.md (18 Nov 2026)
Kevin's own selling rules from his public shows (believe it, don't sell, facts tell / stories sell, show proof,
ask don't tell, make yes easy). Every hook, caption and closing question follows them. Health claims still pass
every WB gate first: proof means Kevin's own words and a real label, never a promise of a cure.

## CHECK THE LABEL BEFORE YOU CUT A BRAND CLAIM (4 Nov 2026)
Kevin names real brands. Before planning a clip that says what a named product IS or CONTAINS, look up
its current label (Open Food Facts: world.openfoodfacts.org). If the label contradicts him, do not cut
it - a false claim about a named company is a legal risk, and the account loses trust. Example, never
cut: v5k3hxf "Kraft American cheese ... It's mostly oil" - the US Kraft Singles label (0021000615261)
lists milk, cheddar, whey, milk protein, milkfat, phosphates, and no oil.

## SHOW THE LABEL (4 Nov 2026, Kamay: "Yes, build it in")
When Kevin names a packaged product AND an ingredient in it inside the clip ("If you look at the label
... Doritos ... monosodium glutamate"), add a `"label"`. The renderer then shows the product's real US
ingredient list on screen and circles the ingredient on the word he says it - proof viewers can see, and
very sendable ("look what's in this"). Only when the label backs him up:
1. Find the barcode: `python3 shared/kt_label.py find "doritos nacho cheese" "monosodium glutamate"`
   (lists US products; pick one marked ON THE LABEL, the plain/original version of what he names).
2. Add to the clip: `"label": {"code": "0028400516464", "circle": "monosodium glutamate",
   "circle_on": "monosodium glutamate", "show_on": "look at the label", "product": "Doritos Nacho Cheese"}`
   - `circle`: the ingredient exactly as the label words it. `circle_on`: the words Kevin says it with
   (inside the clip). `show_on`: optional, where the card appears (else ~4 s before the circle).
   `product`: the name on the card, max ~30 characters.
3. `check_plan.py` fetches the real label and refuses the plan if the ingredient is not on it. It saves
   the verified label as `factory/labels/<code>.json` - **commit that file with the plan** (the factory
   server builds from it; without it the clip ships with no card).
Never for a product he only names in passing, never a generic food (no "bread", "milk"), at most one
label per clip. The label proves what is IN the product, not his opinion about the company - the hook
and caption must not claim more than the label shows.

## VIRALITY IS THE JOB: EVERY CLIP IS ONE PEOPLE SEND (3 Nov 2026, Kamay: "make it a rule")
Read `factory/VIRALITY.md`. Instagram's strongest signal with strangers is **sends per reach** (Mosseri),
and KT's reach fell 103K -> 19K per 14 days while shares per reel fell 9.4 -> ~3 (skip rate flat). Every
clip carries `"send"`: one line - who sends it to whom, and why ("a mum sends it to her sister: the label
trick she fell for too"), and the HIGH-AROUSAL emotion it rides: awe, anger (at being
lied to) or anxiety (losing money / time) - never a calm lesson alone. Prefer the clip with the clearer
send. `check_plan.py` refuses a clip without it. The trial reels now crown the hook with the most
sends per reach, not the most views - read the winners in `state/variants.json`.

## THIS FACTORY IS WB ORGANICS - READ THIS FIRST (rewritten 17 Oct 2026, Kamay)
The text below was written for Kamay's KT money account. Here, `my_brand/BRAND.md` is the brand
and it OVERRIDES every lane, skip and keyword rule below.

**THE WB LAW (Kamay, 17 Oct 2026): "high quality, valuable health related information, not claims,
just information, give value."** Clip 2 ("Why your mom yelled at you") broke all of it: a parenting
story on a health brand, opening on "You're not stupid". TikTok took it down. Every WB clip answers
YES to all four, or it is not planned:
1. **Is it health information?** Food, water, vitamins, ingredients, the body, sleep, energy, how the
   food and drug industry works. Not parenting, not money, not Kevin's legal story, not self-image
   (those belong to KT). The hook names the subject (`my_brand/lane.json` topic words; code checks).
2. **Does the viewer learn something they can USE?** Read a label, swap an oil, filter water, ask a
   question at the store. "A fact was stated" is not value (RULES.md #19). Prefer the clip where Kevin
   explains WHY and WHAT TO DO over the one where he only accuses.
3. **Is our text information, not a claim?** Hooks ask or name (`What's really in your tap water`,
   `What 100 healthy 90-year-olds ate`, `How to read your vitamin label`). Never state harm or cure as
   fact in our words (`Trans fats are scarring your arteries`, `Your oil lowers testosterone` are
   refused). Kevin's opinions stay his in the caption: "Kevin Trudeau says...", "his view:".
4. **Are the first seconds clean?** No insult, curse or shock word in the opening (stupid, idiot, kill,
   hell...: `lane.json` harsh_words, code checks start_words, hook and the first 8s of transcript).
   Skip moments that would read as medical advice to stop a medication, or anything about vaccines,
   cancer cures, hydrogen peroxide or "one minute cure" products: platforms remove them.

`python factory/check_plan.py` enforces 1, 3 and 4 (and the KT hook rules: start with How / Why / What /
The / a number). Run it; a plan it refuses never reaches the factory. 17 Oct 2026: 11 of 13 hooks
("Pork sits in you 48 hours") were refused by the factory AFTER planning - 0 clips built that day.

- **Keyword:** HEALTH. Voice: calm teacher, warm, plain words.
- **NEVER WRITE THE OFFER OR COMMENT LINE (Kamay, 1 Nov 2026: "you made up those offers").** Commenting HEALTH
  gets exactly ONE thing: the World's Best Daily link (`my_brand/offers.json` holds every true fact). Captions
  end on the teaching or a question; the machine adds the one true offer line. Never "we'll send you the list /
  cheat sheet / our filter setup / his breakdown", never "I'll tell you", never "comment HEALTH for...": the
  machine deletes any such sentence, so it only wastes your caption.
- **Pace: 3-5 clips a day on every platform (Kamay, 29 Oct 2026).** IG, YT and Facebook post automatically,
  TikTok goes to Kamay's inbox. About half of all cuts fail a gate, so plan ~8 candidates a day. Plan when the
  prep's QUEUE shows under 30 clips: up to 4 episodes and **at least 8 clips in total**. Fewer: say why in the
  report. 30 or more queued: report and stop.
- **WB's HD health supply is small** (29 Oct: about 13 HD health episodes, all cut once). So the prep
  now offers **SECOND PASS** episodes (PLANNING.md step 2d): plan NEW arcs from their unused minutes,
  same law, same bar. A second pass of a talk that drifts off health (money, mindset) plans only its
  health stretches. Never pad: a weak clip on a health account costs more trust than a gap.
- **HEALTH INSIDE OTHER EPISODES** (29 Oct 2026, Kamay: "there are many moments in many videos of KT talking
  about health"). When the prep prints it, those HD episodes are about money or mindset, but Kevin talks health
  inside them; their `work/<id>_blocks.txt` holds ONLY the health stretches (the rest is `=== not health ===`).
  Plan clips that live entirely inside those stretches, every one under the WB law: a money story with one food
  sentence is not a health clip. Write `factory/plans/ep_<id>.json` as for any new episode (brand `KT_` + one word).
- **The whole clip is checked, not just the opening** (18 Oct): TikTok removed 2 WB clips that said "stupid" and
  "hell". A harsh word anywhere in the cut refuses it; cancer/vaccine/tumor spoken inside is a warning - prefer
  a cut without them.
- **Ignore "NEWEST UPLOADS"** unless that episode is about health, food or the body (Kevin's newest are
  usually money). The month list (`factory/source_plan.json`) is WB's health list: plan from it first.
  When it runs out, append health/food episodes from the candidates, 1080p first.
- Push only to `claude/plans-<YYYY-MM-DD>`, exactly as below.

## TRIAL HOOKS: 7 HOOKS ON EVERY CLIP (3 Nov 2026, Kamay: "so it runs automatically for all clips the 7 different style hooks clips so we identify the best ones")
Give EVERY clip you plan `"trial_hooks"`: exactly 7 alternatives to its hook, each
`["line one", "line two"]`, six words in all, each a DIFFERENT lever and all true to the clip:
(1) the biggest number or sum, (2) a villain named ("the label", "your vitamin"), (3) a surprising true fact,
(4) what the viewer is missing, (5) a named person + outcome,
(6) Kevin Trudeau by name, (7) your wildest true one. The factory renders all 7 (only the hook card
changes) and posts them as Instagram Trial Reels (non-followers only) once the clip has posted;
48 h later `state/variants.json` holds each one's views and the winner. Read the last winners there
before you write any hook - a lever that keeps winning goes on the clip's own hook next time.
Until one experiment has posted all 7 arms, `check_plan.py` allows trial hooks on ONE clip a plan
(the strongest); after that, on every clip. `check_plan.py` lints every trial hook like a normal hook.
Every WB trial hook still obeys THE WB LAW (information, no claims, no harsh words).

## READ factory/STRATEGY.md FIRST (17 Oct 2026)
The growth strategist rewrites it daily from the real numbers (skip rate, views, DMs, money). Its
orders on topic priority, hook shape, offer clips and what to skip come before your own taste. It
never overrides a gate, the edges, the fence or the brand's compliance. If it is missing, carry on.

## NO CINEMATIC OPENER (20 Oct 2026, Kamay: stock shots looked cheap, views dropped)
Do NOT add an `"opener"` field. Every WB clip opens on the speaker. The switch (`OPENER_LIVE`) is off.

## Procedure
1. `pip install -q opencv-python-headless pillow numpy 2>/dev/null` (so the hook lint can load).
2. `python factory/routine_prep.py --max 4`. This prints the queue depth, downloads and decrypts the next unplanned episodes' transcripts into `work/`, and writes 30-second reading blocks for each.
   - How many episodes to plan: queue over 50 clips = none (report and stop); 30-50 = 2; under 30 = 4-5. The machine posts 6 a day and roughly 1 clip in 4 fails a quality gate, so plan generously when the queue is low.
   - If fewer episodes are ready than you want, plan what's there. If the month's list (`factory/source_plan.json`) is running out, append the next best episodes from the candidates it prints (money lane first), so stocking continues.
2b. If the prep printed **TAKEN DOWN BY TIKTOK**, those clips were removed from the account. For each one, plan a **replacement** from the same episode: the same lesson, a different moment and a different angle - never the same cut and never the same hook. Say in your report which clip you replaced and how the new one differs.
2c. **NEW EPISODES COME FIRST (16 Oct 2026).** Plan the new episodes the prep offers (READY TO PLAN) before any re-cut: when the queue is low, at least 2 new episodes with 6-9 clips each. On the live account re-cuts filled whole runs while ready episodes sat unplanned and the queue hit 0 (most re-cuts fail again). Then, if the prep printed **SECOND CHANCES**, re-cut those clips - after the new episodes. The teaching was already judged worth posting and the episode is transcribed; only a gate stopped it. For each episode listed:
   - Write `factory/plans/ep_<id>_r2.json` (`_r3` if `_r2` exists) with the same `source`, brand = the old brand + `R2` (e.g. `KT_MEMORY` -> `KT_MEMORYR2`), and every clip carrying `"retry_of": "<the key printed, e.g. ep_v6v9urd/WALL-STREET-500-RIVALS>"`.
   - Fix what the **WHY** line says, in `work/<id>.srt`:
     - hook lint ("not a direct promise", "opens on a riddle", "no stakes") -> rewrite the hook; keep the cut.
     - "opens mid-sentence", "ends mid-thought", "ends off the planned words" -> re-find the edges: open on the first words of a complete sentence after a pause, close on the sentence end where the teaching lands; copy `start_words` / `end_words` exactly from the cues.
     - "word repeated", "phrase scrambled", "(laughing)", "[BLANK_AUDIO]" -> move an edge so the damaged words fall outside the clip; if they sit in the middle of the teaching, skip the clip.
     - "captions vs the sound", "UNCAPTIONED SPEECH", "too few to judge" -> move both edges to different sentence boundaries (a few seconds re-times every caption). If the gap named is someone else talking, cut so it falls outside.
   - `tries 2` means this is its last chance: skip it unless you can see the cause and fix it.
   - Second chances never count toward the number of new episodes. Skip any with `tries 2` unless the cause is obvious. Report how many you re-cut and how many you skipped, and why.
2d. If the prep printed **SECOND PASS**, those episodes were already cut once, and most of their minutes were never used (16 Oct 2026: KT's planned episodes are 1,295 minutes, their plans touch 302). Plan them after any new episode and after second chances, the same way, with these differences:
   - Write `factory/plans/ep_<id>_p2.json` (`_p3` if `_p2` exists), with the same `source` and a **new** brand (`KT_` + one word, unused by any plan; WB keeps the KT_ prefix).
   - In `work/<id>_blocks.txt` every stretch a clip already uses is one line, `=== USED by <SLUG> (in-out s) ===`. Never cut inside it: `check_plan.py` refuses a clip that re-uses more than 10 seconds of another clip's minutes.
   - New teachings only: read the USED slugs, and skip a moment that repeats the lesson of a clip already cut, even from different minutes.
   - The same bar as a first pass: value first, the sharpest opening line, one arc = one clip. If the unused minutes hold only 2 clips worth posting, plan 2. Fewer good clips beat more weak ones.
3. Read `factory/MASTERY.md` (what is proven to work, with its confidence) and `factory/HOOK_PATTERNS.md`, then read each episode's `work/<id>_blocks.txt` in full. Choose 6-9 clips per episode.
4. Write `factory/plans/ep_<id>.json` (format below). Get exact start and end times from the cues in `work/<id>.srt`.
5. `python factory/check_plan.py factory/plans/ep_<id>.json` for every plan. Fix everything it reports.
6. Commit only the new plan files (plus `source_plan.json` if you extended it; only ever append to it) with the message `weekly plans: <episode titles>`, and push them to a new branch named `claude/plans-<YYYY-MM-DD>`. A GitHub job checks them again, merges only the plan files into main and starts the factory, which builds, checks and queues the clips. Never push to main, and never edit anything outside `factory/plans/` and `factory/source_plan.json`.
7. End with a short report: the episodes planned, the clip titles, and anything you skipped and why. If something you saw contradicts `factory/MASTERY.md`, say so in the report - do not edit that file.

## TIKTOK STRIKES: TWO LEFT BEFORE A BAN (14 Nov 2026, TikTok's own Account strike page)
Strike 1: "who actually owns your vitamin company". Strike 2: "The FDA called Vioxx safe and effective ... 200,000 people who took Vioxx died". TikTok says two more for a similar violation could ban @wb_organics.
- Descriptions never state a death count, never name a drug or the FDA as the villain, never say doctors or companies lie or hide something, and never carry #bigpharma, #healthfreedom or #questioneverything.
- Write what TO DO (food, sleep, water, walking, reading a label), in Kevin's words, as his view: "Kevin Trudeau says ...".
- A clip whose subject IS a drug, a disease, a death or a cover-up may still be planned for Instagram, Facebook and YouTube; `state/tiktok_avoid.json` keeps it out of the TikTok inbox.

## INTERVIEWS: KEVIN ON SCREEN (14 Nov 2026, Kamay, on the mercury clip)
"If it is an interview it should look like that for the whole clip [both people side by side] ... instead it shows more the other guy, we dont want that."
The clip shows the whole wide picture, so it shows whatever the episode shows. Measured on that clip: the episode cut to the guest alone for 48 of its 50 seconds. Our renderer cannot put Kevin back in a picture he is not in. So on an interview episode:
- Plan the stretches where **Kevin is the one talking**, or where the exchange goes back and forth (the episode then shows both).
- A long guest-only answer is not a clip, however good the words: at most a few seconds of the guest alone, then back to Kevin or to both.
- Kevin alone talking = Kevin alone on screen; that is right.
NOT enforced by code yet (no check counts who is on screen). The planner holds this rule.

## What makes a clip worth posting (Kamay's taste, learned from real numbers)
- **A CONCRETE THING PEOPLE SEARCH (12 Dec 2026, from KT's TikTok Studio).** KT's biggest TikToks were found by
  search: "charge card vs credit card" 254K, "Forbes 400 list" 65K (26-37 s average watch). Abstract picks lose the
  viewer at 0:02. Build each clip on a concrete, nameable subject (a food, a product, an ingredient, a number, a
  this-vs-that) and say it in the hook and the caption's first line. Prefer 45-75 s.
- **Value is the foundation.** Every clip must teach, reveal or move. Controversy, intrigue and a sharp hook multiply value; they never replace it.
- **THE FIRST 3 SECONDS DECIDE EVERYTHING. Read `shared/FIRST_3_SECONDS.md` before you choose a
  single clip.** Kamay, 30 Sept: "what really determines if a clip goes viral it really is the FIRST
  3 SECONDS, THATS ALL THAT MATTERS." Our numbers agree: the top decile holds people (skip rate
  36.8%, 39.4s watched), the rest lose half the audience at once (47.8%, 22.9s). Choose the moment by
  the strength of its opening line and the emotion under it - fear of being left behind, the shame of
  being broke, wanting to be the one who knows, wanting out of a job. **If the sharpest line is 40
  seconds into the story, the clip starts there and the story fills in after.**
- **Topic is the tie-breaker, not the rule.** House and property clips are every breakout this
  account has ever had (214,805 / 8,431 / 7,303 against a median of 473), so prefer them **when two
  moments are equally strong** - never over a stronger opening. Kamay, 30 Sept: "it's not much about
  the type of video like houses, yes it is but not much."
- **Lane:** about 70% money (houses and real estate, wealth habits, business stories, debt, investing, how rich people think) and 30% manifesting or "Your Wish Is Your Command" method.
  - Homes and wealth-habit clips are the proven winners: 203K views on Instagram, 26K on TikTok.
  - Methods beat warnings. "How rich people actually buy houses" beat "Why a mortgage is a scam" by 30-40x on shares and saves.
- **Stories beat lectures.** A story with a turn and a payoff, like the stranger at the bank telling Ray Kroc he was in the real estate business, is the best clip there is.
- **Skip:** politics, immigration, health and diet advice, aliens, religion arguments, anything about specific living private people, and sales pitches for paid programs or processes.
- **TikTok throttles instruction about personal money mechanics** (bills, debt settlement, credit hacks, tax write-offs): 7-26 views against a median of 335, while the same clips are fine on Instagram. Plan them when they are genuinely good - they earn their place on Instagram and YouTube - but keep them to a couple per batch and let the stories and wealth habits carry TikTok.
- **Don't repeat a topic** that's already planned or posted. Check the slugs in `factory/kt_series.json` and `factory/plans/`.

## The edges (the #1 thing viewers notice)
- **Start where the speaker is on camera.** The first second must show the speaker's face (Kamay's first-3-seconds rule, 2 Oct 2026). Episodes often cut to B-roll mid-story. If your opening sentence plays over a cutaway, start on the next sentence where Kevin is on screen. The build checks the first 1.0s with face detection: it moves the start to the nearest sentence on camera, or drops the clip with "opens on B-roll, no face".
- **The hook is what the speaker says (10 Dec 2026, code).** Start on the sentence where the speaker SAYS the claim, number or question, and write the hook from the first ~12 words: hook and voice say the same thing at second zero. `check_plan.py` refuses a hook with no subject word or number in those words and prints them; fix it by moving `start_words`/`in`, or by rewriting the hook from those words. Evidence (KT): kt-machine `shared/FIRST_3_SECONDS.md` rule 2.
- **Never open on the wind-up.** "There's three reasons why...", "Well...", "Let me tell you...", "First..." are the run-up BEFORE the line. 11 Oct 2026: "THE BRAINWAVE ONLY THE RICH USE" opened on "Well, there's three reasons" over the back of Kevin's head, and the brainwave arrived two minutes later - Kamay: "completely bad taken". Open on the sentence the hook promises. `check_plan.py` refuses the common wind-ups.
- **Start** on the first word of a sentence that stands alone. Never start on "And / But / So / Now / Because / That's why", or on a line that points back ("this", "that" referring to something earlier). Interviewer questions are fine openers if they set up the answer.
- **End** on the payoff: the punchline, the lesson, the turn. The last line must not need the next one. Never end on a setup, mid-list, or running into a testimonial or advert (reader testimonials about "Your Wish Is Your Command" often follow a segment, so end before them).
- Length: 45-180 seconds. Value wins over length, but cut the wind-up.
- **Name the edges in words.** Every clip carries `start_words` (its first 3-5 words, copied exactly from the transcript) and `end_words` (the last 3-5 words of the payoff, copied exactly). The factory finds those words at word level and cuts exactly there, then listens to the finished file to confirm it starts and ends on them. This is how a clip ends on the punchline and not a breath later in someone else's question.
- `in` / `out` are your best estimate of when those words are spoken (the words are searched within 9 seconds of them). A cue line holds several sentences: `in` is the start of the cue where your first words appear, and `out` is the END time of the cue holding your last words (the time after `-->`). Never use a cue's start time for words spoken inside it.
- Double-check the ending by reading the next two lines of the transcript: if the next line is the payoff ("They gave me a gift."), your clip isn't finished yet.

## Hooks (two short lines)
- **THE HOOK TEST (3 Nov 2026, Kamay: "the hooks should be perfect and so shocking and emotional
  impacting and also truth and call for attention and curiosity").** Write 5 hooks for every clip, score
  each on 4 tests, keep the best - never the first draft. **STOP:** line 1 alone stops a thumb (a
  number with stakes, a named person or villain, a forbidden fact). **GAP:** it opens a question only
  this clip answers. **FEEL:** it hits one emotion hard - fear, anger at being lied to, shame, longing,
  hope; name it to yourself first. **TRUE:** the clip says it plainly. Weak ones from our own feed:
  `One notch off / course costs you`, `How attitude creates / your money` (abstract, no picture);
  `The one book every / billionaire read` (line 1 broken mid-phrase - `check_plan.py` refuses a line 1
  ending on THE / YOUR / OF / TO / EVERY...). Never the same opening shape twice in one plan.
- **Read `factory/HOOK_PATTERNS.md` before writing hooks.** It holds the pattern bank (result, time, effort, callout, contrarian, pain, mechanism, transformation, curiosity, controversy), the story arc that decides where a clip starts and ends, and the caption discipline. Use a different pattern for every clip in an episode.
- **The hook must carry the clip's STRONGEST fact, not an incidental one.** 24 Sept 2026: a clip that
  contains "he changed one word", "over a million dollars before he turned 18", "$180 million in 18
  months" and "a $250,000 first royalty cheque" went out hooked `What a stranger told him` - the one
  detail in it with no number, no stakes and no subject. List the concrete facts in the clip, then
  hook the biggest one that the clip actually pays: the mechanism or the number. "Him" is not a
  subject; a stranger is not a promise.
- **A hook must name something the viewer can PICTURE - a number, an age, an amount.** 24 Sept 2026,
  Kamay killed two of my three suggestions: `One word made him millions` and `He changed one word in
  a newspaper ad` - "its BS, it dosnt tell anything". Only `A million dollars before he turned 18`
  survived. A mechanism tease ("one word", "this trick", "a stranger") is not a promise; it is a
  riddle wearing a promise's clothes. If the hook has no concrete thing in it, it is not finished.
- **A number is not a promise on its own - the hook needs STAKES.** 5 Oct 2026: `Why it took her / 3 hours`
  passed every rule (Why + a number + 6 words) and Kamay: "so stupid, so useless... it doesn't give me
  anything." The 3 hours were a stranger's garden walk; the clip's real payoff was how to hold money
  without fear of losing it. Every hook must hold at least one of: the viewer (you/your), money or
  status, a loss or cost, a result, or a named person. Test: would a broke 30-year-old scrolling at
  midnight feel it is about THEM? `check_plan.py` fails hooks with none of these.
- **6 words total at most**, direct: start with Why / How / What. State the benefit or the claim plainly. No riddles, and never claim what Kevin doesn't say.
- A hook promises; the clip must pay it. Carry the specific thing - the number, the name - into the hook when there is one.

## Captions (400-600 characters)
- Tell the story in 4-6 short paragraphs: the setup, the turn, the payoff. End on a question or a lesson.
- The first line is read before anyone taps "more": make it stand alone, and don't repeat the hook word for word. One idea per paragraph, one call to action, and answer the obvious objection inside the caption.
- Write "Kevin Trudeau" in full once. Plain, warm, specific numbers. No emojis in the body.
- Finish with 6 specific hashtags, always including #kevintrudeau.
- `"cta_kind": "offer"` only on clips that walk through the method of Kevin's book "Your Wish Is Your Command" (manifesting formula, self-image, the words ladder). Leave it off every other clip; the machine handles those.

## Plan format
```json
{"source": "<id>.mp4", "brand": "KT_<ONEWORD>", "test": false,
 "note": "<date> - '<episode title>' (Rumble <id>). Weekly agent.",
 "clips": [{"slug": "UPPER-DASHED-NAME", "in": 211.6, "out": 291.0,
            "start_words": "It was the worst snowstorm", "end_words": "and that's how I got rich",
            "hook": ["How a snowstorm", "made me money"],
            "caption": "...\n\n#kevintrudeau #...", "cta_kind": "offer",
            "opener": "snowy street night"}]}
```
- Every episode gets its **own** brand folder (`KT_` + one word, not used by any other plan). The scheduler allows only 2 posts per folder per day, so separate folders keep 4 posts a day flowing.
- Never use an `AR_` folder. Those belong to a different person's account.
