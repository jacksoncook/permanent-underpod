# Underpod — Ep 25 — Segment Times

**Final cut: 47:18 (raw 57:00) · fully-remote episode, two StreamYard cams (Jackson, Chris; no Tyler;
offsets 0 / −0.015 from the filename start times) plus Chris's screen share of the Perp of Fortune
dashboard: full-frame at the reveal, then a persistent top-right PiP to the end · five-beat 49.8 s cold
open · title card · end card · whoosh + gold wipe on all 11 transitions · 23 stat callouts (two are on-screen corrections) · 14 lower
thirds · three LIKE + SUBSCRIBE pop-ups · recorded order kept · 15 content cuts (9.4 min) · 16 dead-air
pauses trimmed (18.8 s).**

## Episode video

- **URL:** https://youtu.be/mTf4gX1Zt78 (Jackson's manual upload, live 2026-11-27 as "These AI Prompts Were Supposed to Stay Private", 47:18). Captions + 15 tags patched via API 2026-11-30.
- **File:** `media/ep25/Underpod - Ep 25 (Final Cut).mp4` (2.63 GB)
- **Thumbnail:** `media/ep25/ep25-thumbnail.png` — "YOUR AI PRIVACY IS FAKE" (Chris + Jackson).
- **Loudness:** delivered −15.37 LUFS integrated, −2.76 dBTP, LRA 3.9 (Ep 24 chain with `volume=8dB`,
  target_lufs −11.8 / limit 0.7). A/V durations 2837.93 / 2837.93 s. `edited_raw.mov` peak −1.84 dB,
  flat factor 0.
- **Sync check:** final audio cross-correlated against `edited_raw.mov` at 1:40, 23:45, 29:50 and 47:04 —
  lag a constant 35 ms at every point (same as Ep 15–24; no drift).
- **LIKE + SUBSCRIBE:** pop-up on frame at 2:14.7, 22:38.8 and 47:00.7, SFX paired in each window. Plain
  pop-ups; the stored bite has Tyler's line, so it sits this one out.
- **Dashboard:** full-frame 19:08.9–19:15.9 (cropped to the dashboard), PiP from 19:15.9 to the end card.
- **The flip result:** the Bitcoin flip did not resolve on the pod. "POST-SHOW UPDATE · the Bitcoin flip
  lost: −$25" callout at 46:33 (9 s) and again on the end card. Cold open and the perp segment both tease
  "result at the end".
- **Captions:** `episodes/ep25/transcript-attributed.srt` — regenerated from the FINAL cut. Uploaded 2026-11-30 (track `standard`).
- **On-screen corrections:** "CORRECTION · Jackson means encode, not encrypt" at 27:18; the probe callout
  at 28:01 reads "93%. Beat the LoRA's 92%." over Jackson's "I believe 91%" (92 is what he said first).
- **Jev exchange restored (29:22–31:31)** at the end of the fine-tune segment, with a "PROBING VS JEV"
  callout at 30:11. Chris's 16 s repeat of "what other cool use cases" is out.
- **Retention flags:** cold open is 49.8 s (under the 60 s cap). Perp retainer lands at 18:24, not inside
  the first 10 min (recorded order kept: the dashboard PiP has to stay up once it starts, and Chainflip was
  recorded before the screen share). Runtime is inside the 45–55 target. The fine-tune segment runs 11 min.
- **Sync is unverified by ear.** Offsets rest on StreamYard filename start times. Sync bench on request.
- **Not recorded:** the witness encryption deep dive. The end card teases it with Tyler's return.

## Flags for Jackson

- **Codex mention kept (~35:37).** Chris: "people are doing this with Codex and Grokbot". One word, incidental.
  Say the word and it gets cut.
- **MiniMax (5:34 block).** Chris first says a provider was "stealing credentials"; Jackson corrects on air.
  Left in with the correction.
- **"$12 million" Chainflip figure** is Chris's number, unchecked.
- **Factoring rumor** is unconfirmed; the callout says UNCONFIRMED and the description disclaims it.
- **"−$25"** is your number. The dashboard showed $40.88 staked on the flip.
- **Two mild profanities** left in ("not eating that shit", "not shit").

## Title (live: Jackson's own)

**These AI Prompts Were Supposed to Stay Private**

Drafts not used:

1. **We Put Fake API Keys in AI Prompts. Someone Used Them.**
2. Your AI Privacy Setting Is Fake
3. Fake Secrets. Real Thieves.
4. An AI Agent Tried to Pay $600 for a $25 Flight

## YouTube description

```
🔑 Fake API keys went into AI prompts through OpenRouter. Months later, someone tried to use them. Jackson and Chris walk through the four providers, the four different ways the prompts got out, and what "zero data retention" is worth when nobody enforces it. Chris ranks where your credentials are actually safe.

🔐 Then: how a single validator walked out of Chainflip with the vault, and whether open source dependencies are still worth the risk. Jackson fine-tunes a small open model on his laptop to watch tennis, and a probe halfway through the model beats the fine-tune. Plus how long the web browser has left, the agent that tried to pay $600 for a $25 flight, what a secure enclave actually is, and the rumor that someone cracked factoring.

🔥 On the Agenda

0:00 Cold open
0:54 No Tyler, no turkey
1:31 OpenRouter: fake API keys went in, someone used them
4:05 What OpenRouter actually is
5:34 Four providers, four ways the prompts got out
9:08 Chris's tier list for your credentials
10:29 Who enforces zero data retention?
11:41 The Chainflip hack: a validator took the vault
16:25 Is open source still worth the risk?
18:24 Perp of Fortune: short MiniMax 10×, Bitcoin down
20:30 Jackson fine-tunes a model on his laptop
22:58 LoRA, explained
25:24 Probing: stop the model halfway
27:53 The probe beats the fine-tune
31:31 How long does the web browser have left?
33:16 Top of the funnel: why Amazon blocks agents
36:53 The agent that tried to pay $600 for a $25 flight
38:44 Secure enclaves: what a TEE actually is
42:18 Gossip corner: the factoring rumor
46:30 Outro and the flip result

🎲 Perp of Fortune: the Bitcoin flip settled after the show. It lost $25.

Recorded fully remote. Two cameras, one dashboard, no Tyler.

Disclaimers: Our opinions are our own and do not represent our employers. This is not financial advice. Perp of Fortune is a small real-money account we run for entertainment. The factoring rumor is unconfirmed, and details of the OpenRouter and Chainflip incidents were still emerging when we recorded.

GLOSSARY
• Zero data retention (ZDR) — A provider's promise not to store your prompts after answering.
• Threshold signature — A key split across validators so that enough of them must sign together.
• LoRA — Low-rank adaptation. Fine-tuning by training a small add-on instead of the full model weights.
• Probe — A small classifier trained on a model's internal activations at one layer.
• TEE / secure enclave — Hardware that runs code in encrypted memory the host can't read.
• Factoring — Finding the primes that multiply to a number. RSA relies on it being slow.
• Perp — A perpetual futures contract that gives exposure to an asset's price without an expiry date.

🔔 Subscribe for next week: Tyler returns, and we go deep on witness encryption.
```

## Spotify description

```
Fake API keys went into AI prompts through OpenRouter. Months later, someone tried to use them. Jackson and Chris walk through the four providers, the four ways the prompts got out, and what "zero data retention" is worth when nobody enforces it.

Then: how a single validator walked out of Chainflip with the vault, Jackson's laptop fine-tune that lost to a probe, how long the web browser has left, the agent that tried to pay $600 for a $25 flight, secure enclaves, and the rumor that someone cracked factoring.

(0:00) Cold open
(0:54) No Tyler, no turkey
(1:31) OpenRouter: fake API keys went in, someone used them
(4:05) What OpenRouter actually is
(5:34) Four providers, four ways the prompts got out
(9:08) Chris's tier list for your credentials
(10:29) Who enforces zero data retention?
(11:41) The Chainflip hack: a validator took the vault
(16:25) Is open source still worth the risk?
(18:24) Perp of Fortune: short MiniMax 10x, Bitcoin down
(20:30) Jackson fine-tunes a model on his laptop
(22:58) LoRA, explained
(25:24) Probing: stop the model halfway
(27:53) The probe beats the fine-tune
(31:31) How long does the web browser have left?
(33:16) Top of the funnel: why Amazon blocks agents
(36:53) The agent that tried to pay $600 for a $25 flight
(38:44) Secure enclaves: what a TEE actually is
(42:18) Gossip corner: the factoring rumor
(46:30) Outro and the flip result

Perp of Fortune: the Bitcoin flip settled after the show. It lost $25.

Glossary: Zero data retention (ZDR) is a provider's promise not to store your prompts. A threshold signature splits a key across validators. LoRA fine-tunes a model by training a small add-on. A probe is a small classifier trained on a model's internal activations. A TEE, or secure enclave, runs code in encrypted memory the host can't read. Factoring is finding the primes that multiply to a number; RSA relies on it being slow.

Our opinions are our own and do not represent our employers. This is not financial advice. Perp of Fortune is a small real-money account we run for entertainment. The factoring rumor is unconfirmed.
```

## Chapters

| Time | Segment |
|---|---|
| 0:00 | Cold open (5 beats: Chris on the factoring rumor ×2 · the Chainflip validator · the OpenRouter confession · the perp tease) |
| 0:50 | Title card |
| 0:54 | No Tyler, no turkey |
| 1:31 | OpenRouter: fake API keys went in, someone used them |
| 2:15 | LIKE + SUBSCRIBE 1 |
| 4:05 | What OpenRouter actually is |
| 5:34 | Four providers, four ways the prompts got out |
| 9:08 | Chris's tier list for your credentials |
| 10:29 | Who enforces zero data retention? |
| 11:41 | The Chainflip hack: a validator took the vault |
| 16:25 | Is open source still worth the risk? |
| 18:24 | Perp of Fortune: short MiniMax 10×, Bitcoin down (dashboard full-frame 19:09, PiP from 19:16) |
| 20:30 | Jackson fine-tunes a model on his laptop |
| 22:39 | LIKE + SUBSCRIBE 2 |
| 22:58 | LoRA, explained |
| 25:24 | Probing: stop the model halfway |
| 27:53 | The probe beats the fine-tune (91% vs 93%) |
| 31:31 | How long does the web browser have left? |
| 33:16 | Top of the funnel: why Amazon blocks agents |
| 36:53 | The agent that tried to pay $600 for a $25 flight |
| 38:44 | Secure enclaves: what a TEE actually is |
| 42:18 | Gossip corner: the factoring rumor |
| 46:30 | Outro; post-show update: the flip lost $25 (pop-up 3 at 47:01) |
| 47:10 | End card (flip result · Tyler returns · witness encryption · disclaimer) |

## Cuts to sweep (every content splice in the final render)

Final-cut time is where the NEW material starts. `src out → src in` are master-clock seconds (Jackson's
track). Splices sit in measured silent gaps or on edges pinned with `hard_m0`/`hard_m1`, each whispered
across the splice in `edited_raw.mov`. The 16 dead-air trims are in `media/ep25/work/clips.json`.

| Final | What | src out → src in |
|---|---|---|
| 0:00.00 | cold open beat 1 (Chris: the factoring rumor) |  → 3157.40 |
| 0:06.33 | cold open beat 2 (Chris: rumor, part two) | 3163.72 → 3227.90 |
| 0:11.23 | cold open beat 3 (the Chainflip validator) | 3232.81 → 954.50 |
| 0:24.70 | cold open beat 4 (the OpenRouter confession) | 967.95 → 174.50 |
| 0:32.03 | cold open beat 5 (Jackson: the perp tease) | 181.85 → 1266.50 |
| 0:49.83 | title card | 1284.30 →  |
| 0:54.33 | intro |  → 0.51 |
| 9:07.67 | cut: OpenRouter regulatory tangent (2.6 min) | 494.95 → 649.18 |
| 15:30.00 | cut: Chris guessing which library it was | 1035.60 → 1042.30 |
| 17:44.37 | cut: Jackson's dependency ramble | 1178.43 → 1225.05 |
| 20:30.23 | cut: "moving on, what do we got" | 1393.31 → 1403.08 |
| 23:40.67 | cut: Jackson's LoRA trail-off, in on Chris's "These are separate LoRA weights" | 1595.52 → 1601.85 |
| 27:52.73 | cut: next-token aside (1.4 min) | 1856.50 → 1941.80 |
| 29:22.13 | cut: LoRA-size question, "not the best podcast content"; in on Chris's "I wonder" (Jev) | 2031.19 → 2081.47 |
| 29:45.87 | cut: Chris's repeat of "what other cool use cases" | 2105.20 → 2121.95 |
| 31:31.40 | cut: planning what to talk about + Chris on what he can't talk about | 2228.45 → 2291.81 |
| 32:21.03 | cut: Chris's lab-CEO line | 2341.43 → 2351.15 |
| 36:52.73 | cut: interface / Neuralink / glasses tangent (1.9 min) | 2624.83 → 2740.90 |
| 38:01.17 | cut: Chris's chatbot-funnel bit | 2809.32 → 2843.19 |
| 38:44.37 | cut: "on to the final topic" + topic-order aside | 2886.40 → 2898.63 |
| 42:18.40 | cut: "what else do I have for you" | 3112.66 → 3120.03 |
| 47:09.93 | end card; tail after "press the bell button" dropped | 3413.50 →  |

## Clips

13 shorts, one a day Wed Dec 23 → Mon Jan 4, 2 PM PT (22:00 UTC), after Ep 24's run ends Dec 22. 12 face-crop verticals off `edited_raw.mov` plus the perp-arc supercut (`supercut-perp.json`), branded ender; spec `media/clips/ep25/clips.json`. Scheduled-private via `yt_upload.py` 2026-11-30. `verify_clips.py --rendered`: 4 tail-hot WARNs (short3, 6, 7, 9), each ends on a complete word per whisper. TikTok: same 13 as doubles Dec 1–7 (19:00 + 21:00 local), see `episodes/tiktok.md`. Funnel comments auto-post via the LaunchAgent (`pin-comments.json`); related-video + pinning are Jackson's in Studio.

| Date | Clip | Final | Title | URL |
|---|---|---|---|---|
| Wed Dec 23 | short10-600-flight | 37:03 | My AI Tried to Pay $600 for a $25 Flight | https://youtu.be/pfb6fPGqYjo |
| Thu Dec 24 | short1-turkey-trash | 1:06 | I Just Throw the Turkey in the Trash | https://youtu.be/8-8Tm53-ey4 |
| Fri Dec 25 | short7-browser-garbage | 31:59 | The Internet Browser Is a Piece of Garbage | https://youtu.be/bMG6gjbd9nI |
| Sat Dec 26 | short2-million-times | 3:47 | Have You Ever Pasted an API Key Into an AI? | https://youtu.be/OMT1Eoy1vXw |
| Sun Dec 27 | short13-perp-arc | 18:52 | The Dumbest AI Picked Our Trade. The Coin Flip Lost $25. | https://youtu.be/WOyn4JuBi7I |
| Mon Dec 28 | short9-captcha | 36:28 | Some AI Agents Can Solve Captchas. Mine Can't. | https://youtu.be/ZcR_QHTjUoc |
| Tue Dec 29 | short12-tiny-computer | 39:13 | A Tiny Computer or a Big Computer. What's the Difference? | https://youtu.be/-qvGp_wePis |
| Wed Dec 30 | short3-super-hacked | 7:31 | Committing Your API Key to GitHub Is Getting Hacked a Little | https://youtu.be/mRvT_7jv68s |
| Thu Dec 31 | short11-bad-takes | 38:32 | Our Bad Takes Are on the Internet Forever | https://youtu.be/wWKAC-P2n0I |
| Fri Jan 1 | short5-heat-your-home | 18:10 | Heat Your Home With Nvidia Chips | https://youtu.be/qD51Znu9OlQ |
| Sat Jan 2 | short6-barely-know-llms | 20:30 | I Tried Fine-Tuning an AI on My Laptop | https://youtu.be/CzGfHDOc4_s |
| Sun Jan 3 | short8-dartboard | 35:02 | How Does Amazon Know You're Not a Bot? | https://youtu.be/vmjJhgiQ9JE |
| Mon Jan 4 | short4-is-negative | 16:36 | A JavaScript Library Just to Check If a Number Is Negative | https://youtu.be/7iTjOgXleUA |

### Posting copy

**short10-600-flight** (9:16) · Dec 23 2 PM PT
- Title:   My AI Tried to Pay $600 for a $25 Flight
- Caption: Jackson let an agent book a domestic flight in Turkey. It picked the $600 ticket on a route that costs $25 and runs 30 times a day. Full episode: https://youtu.be/mTf4gX1Zt78
- Tags:    #shorts #ai #aiagents

**short1-turkey-trash** (9:16) · Dec 24 2 PM PT
- Title:   I Just Throw the Turkey in the Trash
- Caption: No Tyler this week, no Thanksgiving for Jackson and Chris, and no pardon for the turkey. Full episode: https://youtu.be/mTf4gX1Zt78
- Tags:    #shorts #thanksgiving #funny

**short7-browser-garbage** (9:16) · Dec 25 2 PM PT
- Title:   The Internet Browser Is a Piece of Garbage
- Caption: Chris on how long the web browser has left, and whether anyone will miss it. Full episode: https://youtu.be/mTf4gX1Zt78
- Tags:    #shorts #ai #tech

**short2-million-times** (9:16) · Dec 26 2 PM PT
- Title:   Have You Ever Pasted an API Key Into an AI?
- Caption: Fake API keys leaked out of AI prompts this month. Jackson and Chris admit how often they paste real ones in. Full episode: https://youtu.be/mTf4gX1Zt78
- Tags:    #shorts #ai #cybersecurity

**short13-perp-arc** (9:16) · Dec 27 2 PM PT
- Title:   The Dumbest AI Picked Our Trade. The Coin Flip Lost $25.
- Caption: This week's bet, start to finish: the smallest model picks the trade, it goes up 39 cents, and the Bitcoin coin flip loses $25 after the show. Full episode: https://youtu.be/mTf4gX1Zt78
- Tags:    #shorts #bitcoin #trading

**short9-captcha** (9:16) · Dec 28 2 PM PT
- Title:   Some AI Agents Can Solve Captchas. Mine Can't.
- Caption: Chris can't get his agent past a captcha, and nobody knows why some can. Full episode: https://youtu.be/mTf4gX1Zt78
- Tags:    #shorts #ai #aiagents

**short12-tiny-computer** (9:16) · Dec 29 2 PM PT
- Title:   A Tiny Computer or a Big Computer. What's the Difference?
- Caption: Jackson asks Chris to explain secure enclaves. Chris did not prep for this one. Full episode: https://youtu.be/mTf4gX1Zt78
- Tags:    #shorts #tech #funny

**short3-super-hacked** (9:16) · Dec 30 2 PM PT
- Title:   Committing Your API Key to GitHub Is Getting Hacked a Little
- Caption: AI providers say attackers read their logs of every prompt. One of them leaked its own key first. Full episode: https://youtu.be/mTf4gX1Zt78
- Tags:    #shorts #cybersecurity #ai

**short11-bad-takes** (9:16) · Dec 31 2 PM PT
- Title:   Our Bad Takes Are on the Internet Forever
- Caption: The plan for when these predictions age badly: new name, new face. Full episode: https://youtu.be/mTf4gX1Zt78
- Tags:    #shorts #podcast #funny

**short5-heat-your-home** (9:16) · Jan 1 2 PM PT
- Title:   Heat Your Home With Nvidia Chips
- Caption: Jackson's security advice: stop trusting AI providers and run the model in your living room. Full episode: https://youtu.be/mTf4gX1Zt78
- Tags:    #shorts #ai #nvidia

**short6-barely-know-llms** (9:16) · Jan 2 2 PM PT
- Title:   I Tried Fine-Tuning an AI on My Laptop
- Caption: Jackson fine-tuned a small open model on a MacBook and learned how little he knew. Full episode: https://youtu.be/mTf4gX1Zt78
- Tags:    #shorts #ai #machinelearning

**short8-dartboard** (9:16) · Jan 3 2 PM PT
- Title:   How Does Amazon Know You're Not a Bot?
- Caption: Jackson asks what is stopping AI agents from shopping, and whether it is just a bad captcha day. Full episode: https://youtu.be/mTf4gX1Zt78
- Tags:    #shorts #ai #amazon

**short4-is-negative** (9:16) · Jan 4 2 PM PT
- Title:   A JavaScript Library Just to Check If a Number Is Negative
- Caption: Chris remembers the joke library that mocked how developers pull in a dependency for everything. Full episode: https://youtu.be/mTf4gX1Zt78
- Tags:    #shorts #programming #javascript
