# Underpod — Ep 28 — Segment Times

**Final cut: 47:00 (raw 55:50) · fully-remote episode, two StreamYard cams (Jackson, Chris; no Tyler;
offsets 0 / −0.08 from the filename start times) plus Chris's screen share of the Perp of Fortune
dashboard: full-frame at the reveal and the final, top-right PiP in between · five-beat 32.6 s cold open ·
title card · end card ("We won the Bitcoin flip!") · whoosh + gold wipe on all 15 transitions · 6 stat
callouts · 18 lower thirds · 8 explainer cards · three LIKE + SUBSCRIBE pop-ups · like-sub bite at 1:08
and 46:31 · 15 content cuts (8.3 min) + 26 dead-air trims (29 s).**

## Episode video

- **URL:** https://youtu.be/A5q-MAZL7I4 — "OpenAI's Astra 6.3 Ignores Warnings 29% of the Time", live 2026-12-18 (Jackson's manual upload).
- **File:** `media/ep28/Underpod - Ep 28 (Final Cut).mp4` (2.62 GB)
- **Thumbnail:** `media/ep28/ep28-thumbnail.png` — "IT DOESN'T ASK FIRST" (Jackson, Chris).
- **Loudness:** delivered −15.61 LUFS integrated, −2.56 dBTP, LRA 4.4 (Ep 27 chain, target_lufs −11.8 /
  limit 0.7). A/V durations 2819.57 / 2819.55 s. `edited_raw.mov` flat factor 0.
- **Sync check:** final audio cross-correlated against `edited_raw.mov` at 1:40 and 45:00. Lag is a
  constant 35 ms at every point (same as Ep 15–27; no drift).
- **LIKE + SUBSCRIBE:** pop-up at 1:07.9, 23:33.4 and 46:30.9, SFX paired in each window. The first and
  third sit on the hosts' bite (v2, Tyler's stock lines included per the standing rule).
- **Explainer cards** (left panel, logo hidden, `episodes/ep28/cards.py`): Astra 6.2 → 6.3 safety numbers
  6:00 · Jackson's five-part agent factory 12:31 · Claude Conjectures 23:12 · the shark lead 23:57 · curve
  watch, two stories 29:21 · what already needs ID in the U.S. 33:38 · the TRACE Act 36:38 · Ledger's six
  bits 38:03.
- **Dashboard:** full-frame 21:36–21:44 (the reveal) and 45:15–45:23 (perp final), PiP in between, cropped
  to the perp card. The PiP steps aside for each lower third, as in earlier episodes.
- **Captions:** `episodes/ep28/transcript-attributed.srt`, regenerated from the FINAL cut.
- **Astra 6.3 review:** `episodes/ep28/astra-review.md` (transcript only). Its top flag was that caption
  mishearing. Taken from it: the factory example trim, the Tyler aside trim, the lead title.
- **Retention flags:** cold open 32.6 s (cap is 60 s). First real segment at 1:19. Perp at 20:46, later than
  the 10-minute default: it follows the 20-minute agents block.
- **Sync is unverified by ear.** Offsets rest on StreamYard filename start times. Sync bench on request.
- **Not recorded:** agentic commerce, Base numbers, the stablecoin deadline.
- **House assets rebuilt.** `likesub.mov`, `sfx_likesub.wav`, `wipe.mov`, `sfx_whoosh.wav` went with the
  12/11 purge. `build_house_assets.py` rebuilds them into `media/brand/house/`. The wipe and whoosh are new
  syntheses.

## Flags for Jackson

- **Chris says the ECC preprint is "from Singapore".** The prep guide says Tsinghua. Left in.
- **Your Ledger dates** (fix PR Oct 19, release Nov 12, attackers Nov 24) differ from the prep guide. Left in.
- **Chris's "I wouldn't be using Ledger"** (one line, about 41:36) is kept.
- **Astra 6.3 and OpenAI are named** (your topic). "Anthropic" is named in Claude Conjectures.
- **Five years of work messages into a personality file** (around 16:00) is kept. No employer is named.
- **Price talk cut:** your "is the world pricing in the uncertainty" musing before the perp final.
- **Cut for clarity:** the muddled refusal-numbers passage (the card at 6:00 carries the numbers).
- **Unsourced on tape:** the nine-figure Steinberger payout (about 19:31) and Chris implying grant-funded
  findings end up public (about 25:11).
- **Kept against Astra's advice:** Underpod Bench, the shark aquarium bit, the ID comparisons (you liked
  them), the trading-hours joke in the perp final.
- **Dashboard header still reads "Permanent Underpod presents"**, and the logo bug sits on the flip header
  in the two full-frame shots.

## Clips

15 vertical shorts, scheduled-private 2026-12-19, one a day at 2 PM PT (22:00 UTC), playlist Underpod Shorts. Cut from `edited_raw.mov`;
spec `media/clips/ep28/clips.json`, perp arc `episodes/ep28/supercut-perp.json`, copy
`media/clips/ep28/posting-copy.md`. TikTok: all 15 scheduled 12/18, Dec 20–27 (see `episodes/tiktok.md`).
Reordered 2026-12-19 (Jackson: run the ones that hit harder now): the Christmas short went Dec 19 at 6 PM PT, the
eight news-pegged shorts (Astra 6.3, the ID bill, the curve preprint, Ledger) run Dec 20–27, and the six evergreen ones
close the queue Feb 7–12. Every Ep 24–27 short from Dec 20 on moved back 8 days (their sheets are updated).
Left out pending Jackson's say: Chris's "I wouldn't be using Ledger" (41:45–42:04).
Uploaded scheduled-private 2026-12-19. Pin comments: `media/clips/ep28/pin-comments.json` (LaunchAgent posts, pinning is manual).

| Publishes (PT) | Clip | Title | Src (final) | URL |
|---|---|---|---|---|
| 2026-12-19 6 PM | `short11-christmas-present` (13 s) | What a Christmas Present: Our Bitcoin Going to Zero | 32:49 | https://youtu.be/u26Yh1Y7r-g |
| 2026-12-20 | `short2-pin-from-video` (21 s) | AI Can Read Your PIN From a Video of You Typing | 2:51 | https://youtu.be/FINvX3cZmvg |
| 2026-12-21 | `short5-yolo-mode` (20 s) | The New AI Does Whatever You Say If You Keep Asking | 6:19 | https://youtu.be/KcIsM7KaZIs |
| 2026-12-22 | `short12-sudafed` (17 s) | A Bill Would Treat AI Downloads Like Sudafed | 33:48 | https://youtu.be/My2etDYatvw |
| 2026-12-23 | `short1-tinfoil` (9 s) | AI Can Read Your PIN, So He Wears Tinfoil | 44:23 | https://youtu.be/FVIZiVq2nf4 |
| 2026-12-24 | `short14-not-telling` (14 s) | Where Do You Keep Your Bitcoin? "Not Telling You" | 42:04 | https://youtu.be/7Skquj3pjOc |
| 2026-12-25 | `short3-lip-reading` (18 s) | AI Can Lip-Read Those Couples Fighting at Games | 2:25 | https://youtu.be/a11D4pxP-P8 |
| 2026-12-26 | `short10-hot-take` (19 s) | That's Not a Hot Take, It's Room Temperature | 32:31 | https://youtu.be/P-kvdhO5bnQ |
| 2026-12-27 | `short13-two-drones` (13 s) | You Can't Copy-Paste a Drone. You Can Copy an AI | 35:15 | https://youtu.be/ki_dcFmtsjo |
| 2027-02-07 | `short7-shark-budget` (14 s) | How Much Does One Shark Cost? | 24:02 | https://youtu.be/vUIcdz2U32s |
| 2027-02-08 | `short15-perp-arc` (27 s) | We Won $33.82 Betting Bitcoin Down. Oracle Lost 8 Cents | 21:35 | https://youtu.be/khr9bm327L0 |
| 2027-02-09 | `short8-buy-a-shark` (17 s) | He Wants the Research Grant So He Can Buy a Shark | 25:36 | https://youtu.be/GS-kDcvUKLE |
| 2027-02-10 | `short9-shark-tank` (19 s) | A Crypto Exchange Put a Shark Tank in a Skyscraper | 25:52 | https://youtu.be/2FctQQw7T4s |
| 2027-02-11 | `short6-recruiters` (8 s) | My AI Agent Nags Me About Recruiters I Ignore | 10:30 | https://youtu.be/CMeRH63GhBw |
| 2027-02-12 | `short4-three-geniuses` (23 s) | 3 Mega Genius Engineers Make My Decisions Now | 4:50 | https://youtu.be/3YWQEK9Xr68 |

## Title drafts

1. **AI Can Read Your PIN. Is Your Bitcoin Safe?**
2. The New AI Skips the Warning 29% of the Time
3. Agents That Run All Day, and a $100K Shark
4. Ledger's Random Numbers Weren't Random

## YouTube description

```
🤖 Astra 6.3 will work on one request for 24 hours, and it pushes past warnings 29% of the time. Jackson and Chris compare notes on always-on agents: Chris sends one car shopping, Jackson walks through the five-part agent factory that runs his projects.

🦈 Also: Claude Conjectures and $100M to test several hundred untested leads (we want the shark one), two elliptic-curve stories that are not the same story, the TRACE Act and a log of who downloads open models, and the Ledger bug where six bits never changed.

🔥 On the Agenda

0:00 Cold open
0:37 Welcome
1:19 Astra 6.3: what it can already do
4:08 Three models in a room
5:13 Persistent mode: 24 hours on one request
5:42 It skips the warning 29% of the time
7:52 Underpod Bench
8:42 Always-on agents: Chris sends one car shopping
12:06 Jackson's agent factory
14:44 Does it work?
16:14 Chris's setup, and why he stays lazy
20:46 Perp of Fortune: long Oracle 10×, Bitcoin down
22:23 Claude Conjectures
23:51 The shark lead
25:15 The Underpod grant
26:40 Curve watch: the preprint and Drake's warning
33:06 The TRACE Act: a log of who downloads
37:24 Ledger's bad random number
41:43 Where do you keep it now?
45:14 Perp final

🎲 Perp of Fortune: we won the Bitcoin flip. Oracle did nothing.

Recorded fully remote. Two cameras, one dashboard. Tyler is out this week.

Disclaimers: Our opinions are our own and do not represent our employers. This is not financial advice. Perp of Fortune is a small real-money account we run for entertainment. This episode was researched with Claude, and Anthropic is part of the story.

GLOSSARY
• Agent harness — The scaffolding around a model: instructions, tools, memory and the loop that keeps it working.
• Prompt injection — Text hidden in a page or file that tries to hijack an agent's instructions.
• Elliptic curve (ECC) — The math behind most signatures today, Bitcoin's included.
• Nonce — The one-time random number inside every signature. If it is predictable, the key leaks.
• Open weights — An AI model whose weights anyone can download and run.
• KYC — Know your customer: identity checks before you get access to something.
• Self-custody — Holding your own keys instead of leaving coins with an exchange.
• Perp — A perpetual futures contract that gives exposure to an asset's price without an expiry date.

🔔 Subscribe for next week: the Christmas Eve episode.
```

## Spotify description

```
Astra 6.3 will work on one request for 24 hours, and it pushes past warnings 29% of the time. Jackson and Chris compare notes on always-on agents: Chris sends one car shopping, Jackson walks through the five-part agent factory that runs his projects.

Also: Claude Conjectures and $100M to test several hundred untested leads (we want the shark one), two elliptic-curve stories that are not the same story, the TRACE Act and a log of who downloads open models, and the Ledger bug where six bits never changed.

(0:00) Cold open
(0:37) Welcome
(1:19) Astra 6.3: what it can already do
(4:08) Three models in a room
(5:13) Persistent mode: 24 hours on one request
(5:42) It skips the warning 29% of the time
(7:52) Underpod Bench
(8:42) Always-on agents: Chris sends one car shopping
(12:06) Jackson's agent factory
(14:44) Does it work?
(16:14) Chris's setup, and why he stays lazy
(20:46) Perp of Fortune: long Oracle 10x, Bitcoin down
(22:23) Claude Conjectures
(23:51) The shark lead
(25:15) The Underpod grant
(26:40) Curve watch: the preprint and Drake's warning
(33:06) The TRACE Act: a log of who downloads
(37:24) Ledger's bad random number
(41:43) Where do you keep it now?
(45:14) Perp final

Perp of Fortune: we won the Bitcoin flip. Oracle did nothing.

Glossary: An agent harness is the scaffolding around a model: instructions, tools, memory and the loop that keeps it working. Prompt injection is text hidden in a page or file that tries to hijack an agent. Elliptic curves are the math behind most signatures today, Bitcoin's included. A nonce is the one-time random number inside every signature; if it is predictable, the key leaks. Open weights means anyone can download and run the model. Self-custody means holding your own keys.

Our opinions are our own and do not represent our employers. This is not financial advice. Perp of Fortune is a small real-money account we run for entertainment. This episode was researched with Claude, and Anthropic is part of the story.
```

## Chapters

| Time | Segment |
|---|---|
| 0:00 | Cold open (5 beats, all Chris: the PIN from a video · the iris · "so it's vulnerable" · the shark · the tin foil) |
| 0:33 | Title card |
| 0:37 | Welcome |
| 1:08 | Like-sub bite (short) + LIKE + SUBSCRIBE 1 |
| 1:19 | Astra 6.3: what it can already do |
| 4:08 | Three models in a room |
| 5:13 | Persistent mode: 24 hours on one request |
| 5:42 | It skips the warning 29% of the time (card 6:00) |
| 7:52 | Underpod Bench |
| 8:42 | Always-on agents: Chris sends one car shopping |
| 12:06 | Jackson's agent factory (card 12:31) |
| 14:44 | Does it work? |
| 16:14 | Chris's setup, and why he stays lazy |
| 20:46 | Perp of Fortune: long Oracle 10×, Bitcoin down (dashboard full-frame 21:36, PiP from 21:44) |
| 22:23 | Claude Conjectures (card 23:12) |
| 23:33 | LIKE + SUBSCRIBE 2 |
| 23:51 | The shark lead (card 23:57) |
| 25:15 | The Underpod grant |
| 26:40 | Curve watch: the preprint and Drake's warning (card 29:21) |
| 32:02 | "What a Christmas present that would be" |
| 33:06 | The TRACE Act: a log of who downloads (cards 33:38, 36:38) |
| 37:24 | Ledger's bad random number (card 38:03) |
| 41:43 | Where do you keep it now? |
| 45:14 | Perp final (dashboard full-frame) |
| 45:49 | Outro |
| 46:31 | Like-sub bite (full) + LIKE + SUBSCRIBE 3 |
| 46:53 | End card |

## Cuts to sweep (every content splice in the final render)

Final-cut time is where the NEW material starts. `src out → src in` are master-clock seconds (Jackson's
track). Splices sit in measured silent gaps or on edges pinned with `hard_m0`/`hard_m1`, each whispered
across the splice in `edited_raw.mov`. The 26 dead-air trims (29 s) are in `media/ep28/work/clips.json`.

| Final | What | src out → src in |
|---|---|---|
| 0:00.00 | cold open beat 1 (the PIN from a video) |  → 123.97 |
| 0:07.27 | cold open beat 2 (the iris) | 131.23 → 136.35 |
| 0:13.57 | cold open beat 3 ("so it's vulnerable"; Jackson muted) | 142.65 → 390.45 |
| 0:22.47 | cold open beat 4 (the shark; Jackson muted) | 399.35 → 1986.14 |
| 0:26.20 | cold open beat 5 (the tin foil; Jackson muted) | 1989.89 → 3192.80 |
| 0:32.60 | title card | 3199.20 →  |
| 0:37.10 | welcome |  → 1.34 |
| 1:07.57 | like-sub bite v2, short | 31.80 →  |
| 1:18.57 | first topic |  → 31.80 |
| 4:07.50 | cut: Jackson's video-editing aside | 200.73 → 227.72 |
| 6:26.87 | cut: Chris's "I let my guy rip" and the muddled refusal numbers | 367.10 → 390.45 |
| 13:05.27 | cut: the ask-Chris / ask-r/cars example | 797.45 → 844.70 |
| 13:38.70 | cut: one model per repository, build collisions | 879.02 → 935.43 |
| 14:44.07 | cut: the five-minute tick, second pass | 1001.77 → 1053.33 |
| 17:34.64 | cut: Chris's terminal and model-switching aside | 1223.88 → 1254.21 |
| 20:45.64 | perp ("all right" dropped) | 1447.88 → 1451.74 |
| 22:23.10 | cut: Sunday-trading banter and the false start | 1553.16 → 1590.68 |
| 23:51.17 | cut: the CRISPR and codon leads | 1678.75 → 1742.53 |
| 25:15.24 | cut: will the leads make money, CRISPR again | 1826.60 → 1964.51 |
| 30:21.24 | cut: Tyler the Drake skeptic, "catch up next week" | 2271.86 → 2284.03 |
| 32:02.37 | cut: unverified claim about another lab's refusals | 2385.16 → 2422.90 |
| 39:29.37 | cut: "another hit for self-custody" restatement | 2877.70 → 2893.34 |
| 45:14.47 | cut: price musing | 3241.35 → 3261.61 |
| 45:49.00 | cut: "anything else?" | 3296.14 → 3308.00 |
| 46:30.60 | like-sub bite v2, full | 3349.60 →  |
| 46:52.60 | end card |  →  |
