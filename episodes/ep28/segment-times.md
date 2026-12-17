# Underpod — Ep 28 — Segment Times

**Final cut: 48:03 (raw 55:50) · fully-remote episode, two StreamYard cams (Jackson, Chris; no Tyler;
offsets 0 / −0.08 from the filename start times) plus Chris's screen share of the Perp of Fortune
dashboard: full-frame at the reveal and the final, top-right PiP in between · five-beat 32.6 s cold open ·
title card · end card ("We won the Bitcoin flip!") · whoosh + gold wipe on all 15 transitions · 6 stat
callouts · 18 lower thirds · 8 explainer cards · three LIKE + SUBSCRIBE pop-ups · like-sub bite at 1:08
and 47:34 · 13 content cuts (7.3 min) + 26 dead-air trims (29 s).**

## Episode video

- **URL:** not uploaded yet (Jackson's manual upload).
- **File:** `media/ep28/Underpod - Ep 28 (Final Cut).mp4` (2.67 GB)
- **Thumbnail:** `media/ep28/ep28-thumbnail.png` — "IT DOESN'T ASK FIRST" (Jackson, Chris).
- **Loudness:** delivered −15.63 LUFS integrated, −2.56 dBTP, LRA 4.4 (Ep 27 chain, target_lufs −11.8 /
  limit 0.7). A/V durations 2882.73 / 2882.73 s. `edited_raw.mov` flat factor 0.
- **Sync check:** final audio cross-correlated against `edited_raw.mov` at 1:40, 25:00 and 46:40. Lag is a
  constant 35 ms at every point (same as Ep 15–27; no drift).
- **LIKE + SUBSCRIBE:** pop-up at 1:07.9, 24:24.4 and 47:34.1, SFX paired in each window. The first and
  third sit on the hosts' bite (v2, Tyler's stock lines included per the standing rule).
- **Explainer cards** (left panel, logo hidden, `episodes/ep28/cards.py`): Astra 6.2 → 6.3 safety numbers
  6:00 · Jackson's five-part agent factory 12:34 · Claude Conjectures 24:03 · the shark lead 24:48 · curve
  watch, two stories 30:12 · what already needs ID in the U.S. 34:41 · the TRACE Act 37:41 · Ledger's six
  bits 39:06.
- **Dashboard:** full-frame 22:27–22:35 (the reveal) and 46:18–46:26 (perp final), PiP in between, cropped
  to the perp card.
- **Captions:** `episodes/ep28/transcript-attributed.srt`, regenerated from the FINAL cut. One hand fix:
  whisper heard "It's a cold card bug"; Chris says "It's similar to the Coldcard bug".
- **Astra 6.3 review:** `episodes/ep28/astra-review.md` (transcript only). Its top flag was that caption
  mishearing. Open suggestions are under Flags.
- **Retention flags:** cold open 32.6 s (cap is 60 s). First real segment at 1:19. Perp at 21:37, later than
  the 10-minute default: it follows the 20-minute agents block.
- **Sync is unverified by ear.** Offsets rest on StreamYard filename start times. Sync bench on request.
- **Not recorded:** agentic commerce, Base numbers, the stablecoin deadline.
- **House assets rebuilt.** `likesub.mov`, `sfx_likesub.wav`, `wipe.mov`, `sfx_whoosh.wav` went with the
  12/11 purge. `build_house_assets.py` rebuilds them into `media/brand/house/`. The wipe and whoosh are new
  syntheses.

## Flags for Jackson

- **Chris says the ECC preprint is "from Singapore".** The prep guide says Tsinghua. Left in.
- **Your Ledger dates** (fix PR Oct 19, release Nov 12, attackers Nov 24) differ from the prep guide. Left in.
- **"I wouldn't use a Ledger" style advice** (38:18–43:07) is kept. Astra rates it the highest
  reputational risk in the episode.
- **Astra 6.3 and OpenAI are named** (your topic). "Anthropic" is named in Claude Conjectures.
- **Five years of work messages into a personality file** (around 16:00) is kept. No employer is named.
- **Price talk cut:** your "is the world pricing in the uncertainty" musing before the perp final.
- **Cut for clarity:** the muddled refusal-numbers passage (the card at 6:00 carries the numbers).
- **Astra's trim suggestions not taken:** Underpod Bench 8:02–8:45, a minute of the factory explainer
  12:05–15:34, the shark aquarium bit 24:59–27:30, guessing Tyler's view 30:33–31:31, the ID comparisons
  34:30–36:06. Say the word and they go.
- **Dashboard header still reads "Permanent Underpod presents"**, and the logo bug sits on the flip header
  in the two full-frame shots.

## Title drafts

1. **The New AI Skips the Warning 29% of the Time**
2. AI Can Read Your PIN. Is Your Bitcoin Safe?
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
7:56 Underpod Bench
8:46 Always-on agents: Chris sends one car shopping
12:09 Jackson's agent factory
15:35 Does it work?
17:05 Chris's setup, and why he stays lazy
21:37 Perp of Fortune: long Oracle 10×, Bitcoin down
23:14 Claude Conjectures
24:42 The shark lead
26:06 The Underpod grant
27:31 Curve watch: the preprint and Drake's warning
34:09 The TRACE Act: a log of who downloads
38:27 Ledger's bad random number
42:46 Where do you keep it now?
46:18 Perp final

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
(7:56) Underpod Bench
(8:46) Always-on agents: Chris sends one car shopping
(12:09) Jackson's agent factory
(15:35) Does it work?
(17:05) Chris's setup, and why he stays lazy
(21:37) Perp of Fortune: long Oracle 10x, Bitcoin down
(23:14) Claude Conjectures
(24:42) The shark lead
(26:06) The Underpod grant
(27:31) Curve watch: the preprint and Drake's warning
(34:09) The TRACE Act: a log of who downloads
(38:27) Ledger's bad random number
(42:46) Where do you keep it now?
(46:18) Perp final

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
| 7:56 | Underpod Bench |
| 8:46 | Always-on agents: Chris sends one car shopping |
| 12:09 | Jackson's agent factory (card 12:34) |
| 15:35 | Does it work? |
| 17:05 | Chris's setup, and why he stays lazy |
| 21:37 | Perp of Fortune: long Oracle 10×, Bitcoin down (dashboard full-frame 22:27, PiP from 22:35) |
| 23:14 | Claude Conjectures (card 24:03) |
| 24:24 | LIKE + SUBSCRIBE 2 |
| 24:42 | The shark lead (card 24:48) |
| 26:06 | The Underpod grant |
| 27:31 | Curve watch: the preprint and Drake's warning (card 30:12) |
| 33:06 | "What a Christmas present that would be" |
| 34:09 | The TRACE Act: a log of who downloads (cards 34:41, 37:41) |
| 38:27 | Ledger's bad random number (card 39:06) |
| 42:46 | Where do you keep it now? |
| 46:18 | Perp final (dashboard full-frame) |
| 46:52 | Outro |
| 47:34 | Like-sub bite (full) + LIKE + SUBSCRIBE 3 |
| 47:56 | End card |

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
| 6:30.60 | cut: the muddled refusal numbers, said twice | 370.83 → 390.45 |
| 14:29.70 | cut: one model per repository, build collisions | 879.02 → 935.43 |
| 15:35.07 | cut: the five-minute tick, second pass | 1001.77 → 1053.33 |
| 18:25.63 | cut: Chris's terminal and model-switching aside | 1223.88 → 1254.21 |
| 21:36.63 | perp ("all right" dropped) | 1447.88 → 1451.74 |
| 23:14.10 | cut: Sunday-trading banter and the false start | 1553.16 → 1590.68 |
| 24:42.17 | cut: the CRISPR and codon leads | 1678.75 → 1742.53 |
| 26:06.23 | cut: will the leads make money, CRISPR again | 1826.60 → 1964.51 |
| 33:05.53 | cut: unverified claim about another lab's refusals | 2385.16 → 2422.90 |
| 40:32.53 | cut: "another hit for self-custody" restatement | 2877.70 → 2893.34 |
| 46:17.63 | cut: price musing | 3241.35 → 3261.61 |
| 46:52.17 | cut: "anything else?" | 3296.14 → 3308.00 |
| 47:33.77 | like-sub bite v2, full | 3349.60 →  |
| 47:55.77 | end card |  →  |
