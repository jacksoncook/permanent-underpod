# TikTok — @underpodpodcast (show rebranded to Underpod 2026-10-26; handle renamed from @permanentunderpod by 2026-11-01)

Posting sheet for TikTok. Every clip goes to TikTok (house rule since 2026-10-03):
`tt_enqueue.py` adds an episode's YouTube manifest to `media/clips/tiktok/queue.json`, and
`tt_upload.py` schedules every pending item in TikTok Studio in one pass (clipify step 5).
Live state: `media/clips/tiktok/*.results.json`.

## Batch 1 — top 7 YouTube Shorts by lifetime views (pulled 2026-10-03)

| Day | Short (YT rank · views) | File | TikTok |
|---|---|---|---|
| Fri Oct 3 | Claude helps decipher lottery ticket (1 · 1,304) | ep1/short-lottery-ticket | https://www.tiktok.com/@permanentunderpod/video/7692560210329701634 (posted 5:42 PM ET) |
| Sat Oct 4 | Make me a millionaire (2 · 1,216) | ep9/short1-make-me-a-millionaire | https://www.tiktok.com/@permanentunderpod/video/7692590170503122198 (scheduled 17:00 ET) |
| Sun Oct 5 | Name one programmer better than Fable (3 · 1,168) | ep13/short1-i-know-zero | https://www.tiktok.com/@permanentunderpod/video/7692590318918700310 (scheduled 17:00 ET) |
| Mon Oct 6 | Baby egg allergy test (4 · 1,152) | ep8/short3-seven-times-one-evening | https://www.tiktok.com/@permanentunderpod/video/7692590462128934166 (scheduled 17:00 ET) |
| Tue Oct 7 | AI 25x long the yen, R-E-K-T (5 · 1,087) | ep15/short1-rekt-25x | https://www.tiktok.com/@permanentunderpod/video/7692590659961752854 (scheduled 17:00 ET) |
| Wed Oct 8 | "Astra is my top guy" (6 · 1,051) | ep14/short2-top-guy | https://www.tiktok.com/@permanentunderpod/video/7692590859979722006 (scheduled 17:00 ET) |
| Thu Oct 9 | Rolled dice 100 times (7 · 1,011) | ep9/short3-rolled-dice-100-times | https://www.tiktok.com/@permanentunderpod/video/7692591063843802390 (scheduled 17:00 ET) |

- Captions live in the manifest: hook + "Full episode: Underpod" (since 2026-10-26; earlier posts say "Permanent Underpod") + 3–4 hashtags.
- The Ep 1 short had no local master; it was pulled from YouTube with yt-dlp (1080x1920 h264).
- Live state after each post: `media/clips/tiktok/manifest.json.results.json` and `tt_upload.log`.
- Owed (manual, Jackson): YouTube channel link in the TikTok bio.

## Ep 17 clips — 4 PM PT daily (two hours after the top-7 slot)

| Day | Clip | TikTok |
|---|---|---|
| Fri Oct 3 | short1-chopstick | https://www.tiktok.com/@permanentunderpod/video/7692580371065539862 (posted 7:00 PM ET) |
| Sat Oct 4 | short3-resume | https://www.tiktok.com/@permanentunderpod/video/7692591257998216470 (scheduled 19:00 ET) |
| Sun Oct 5 | short5-trump-account | https://www.tiktok.com/@permanentunderpod/video/7692591528853736726 (scheduled 19:00 ET) |
| Mon Oct 6 | short6-telescope | https://www.tiktok.com/@permanentunderpod/video/7692591710354066710 (scheduled 19:00 ET) |
| Tue Oct 7 | short10-captcha | https://www.tiktok.com/@permanentunderpod/video/7692591864586800406 (scheduled 19:00 ET) |
| Wed Oct 8 | short7-headline-inflation | https://www.tiktok.com/@permanentunderpod/video/7692592071126928643 (scheduled 19:00 ET) |
| Thu Oct 9 | short2-cig-order | https://www.tiktok.com/@permanentunderpod/video/7692592282758810902 (scheduled 19:00 ET) |

Same seven as the YouTube release, same order. Holds (short4, short11) stay held.

## Ep 18 clips — 4 PM PT daily (19:00 ET)

| Day | Clip | TikTok |
|---|---|---|
| Sat Oct 10 | short6-half-a-cigarette | https://www.tiktok.com/@permanentunderpod/video/7694712381988982038 (scheduled 19:00 ET) |
| Sun Oct 11 | short4-economy-crash-bro | https://www.tiktok.com/@permanentunderpod/video/7694712584733429015 (scheduled 19:00 ET) |
| Mon Oct 12 | short9-unemployed-brother | https://www.tiktok.com/@permanentunderpod/video/7694712743399673110 (scheduled 19:00 ET) |
| Tue Oct 13 | short1-36-doubles | https://www.tiktok.com/@permanentunderpod/video/7694713001366097175 (scheduled 19:00 ET) |
| Wed Oct 14 | short2-kendrick-on-drake | https://www.tiktok.com/@permanentunderpod/video/7694713295663680790 (scheduled 19:00 ET) |
| Thu Oct 15 | short11-bank-history-slack | https://www.tiktok.com/@permanentunderpod/video/7694713478187093270 (scheduled 19:00 ET) |
| Fri Oct 16 | short3-one-guy-at-cloudflare | https://www.tiktok.com/@permanentunderpod/video/7694713716922797334 (scheduled 19:00 ET) |
| Sat Oct 17 | short8-drool-and-youtube | https://www.tiktok.com/@permanentunderpod/video/7694714253617401110 (scheduled 19:00 ET) |
| Sun Oct 18 | short10-gpu-farm | https://www.tiktok.com/@permanentunderpod/video/7694714508736154902 (scheduled 19:00 ET) |
| Mon Oct 19 | short5-browser-history | not yet scheduled: beyond Studio's 10-day window on Oct 9; rerun `tt_upload.py` on/after Oct 10 |
| Tue Oct 20 | short7-feudal-salesforce | not yet scheduled: beyond Studio's 10-day window on Oct 9; rerun `tt_upload.py` on/after Oct 10 |

Same eleven as the YouTube release, same order, two hours after the 2 PM PT YouTube slot. Nine
scheduled 2026-10-09; the last two sit outside TikTok Studio's 10-day scheduling window and need a
rerun of `tt_upload.py media/clips/tiktok/queue.json` once inside it (the script skips them as
"later" and picks them up unchanged).

## Ep 19 clips — two a day, 6 PM + 8 PM PT (21:00 / 23:00 ET), Oct 16–21

Jackson: "start today, double up … lets see if we get banned again." Per-item `postHourLocal` (new) puts
them beside Ep 18's 19:00 slot (through Oct 20). All twelve fit TikTok's 10-day window in one pass. The
two Ep 18 stragglers (short5-browser-history Oct 19, short7-feudal-salesforce Oct 20) ride the same run.

| Slot | Clip | TikTok |
|---|---|---|
| Fri Oct 16 21:00 ET | short9-horcruxing-himself | https://www.tiktok.com/@permanentunderpod/video/7697169698907065622 (scheduled 21:00 ET) |
| Fri Oct 16 23:00 ET | short10-butter-hostage | https://www.tiktok.com/@permanentunderpod/video/7697171283305352470 (scheduled 23:00 ET) |
| Sat Oct 17 21:00 ET | short8-goblin-in-my-toaster | https://www.tiktok.com/@permanentunderpod (row link not found yet) (scheduled 21:00 ET) |
| Sat Oct 17 23:00 ET | short4-chris-wallet | PENDING — session logged out mid-run; re-clone cookies and rerun `tt_upload.py` |
| Sun Oct 18 21:00 ET | short3-talking-like-cockroach | PENDING — session logged out mid-run; re-clone cookies and rerun `tt_upload.py` |
| Sun Oct 18 23:00 ET | short7-not-good-buddy | PENDING — session logged out mid-run; re-clone cookies and rerun `tt_upload.py` |
| Mon Oct 19 21:00 ET | short12-ken-griffin-took-us-out | PENDING — session logged out mid-run; re-clone cookies and rerun `tt_upload.py` |
| Mon Oct 19 23:00 ET | short5-store-sells-the-scales | PENDING — session logged out mid-run; re-clone cookies and rerun `tt_upload.py` |
| Tue Oct 20 21:00 ET | short1-haiku-or-fable | PENDING — session logged out mid-run; re-clone cookies and rerun `tt_upload.py` |
| Tue Oct 20 23:00 ET | short2-perp-of-fortune-index | PENDING — session logged out mid-run; re-clone cookies and rerun `tt_upload.py` |
| Wed Oct 21 21:00 ET | short6-saasless-dude | PENDING — session logged out mid-run; re-clone cookies and rerun `tt_upload.py` |
| Wed Oct 21 23:00 ET | short11-half-a-token-a-second | PENDING — session logged out mid-run; re-clone cookies and rerun `tt_upload.py` |

- Run 1 (03:49 ET): item 1 scheduled, but Studio listed its row late and the 120 s row check aborted
  the run; URL recovered from the list. `wait_for_posts_list` now reloads the list every 30 s.
- Run 2 (03:53 ET): items 2–3 scheduled (item 3's row link not found yet), then the session was
  logged out server-side on item 4 (`/login` redirect; Chrome Profile 1 holds the same Oct 3
  sessionid, so it is logged out too). Owed: Jackson logs into TikTok in Chrome, re-clone the Cookies
  file, rerun `tt_upload.py media/clips/tiktok/queue.json` for the remaining 9 + the 2 Ep 18 items.

## Ep 20 clips — 4 PM PT daily (19:00 ET, the queue default), Oct 24 – Nov 5

Enqueued 2026-10-24 from `media/clips/ep20/upload-manifest.json` (13 items, one per day, same day as the
YouTube release). Session: the clone was logged out again (server-side, 10/16); cookie cloning from Chrome is blocked by
macOS TCC for this process, Finder and Terminal alike, and Chrome 155 refuses a DevTools port on the
default profile. Fix that worked: open the clone profile headful on the login page and have Jackson log in
there. Scheduling run 2026-10-24 ~04:30 ET: `tt_upload.py queue.json --headful --slow 3 --pause 900`, one
browser session, 15–30 min between clips (Jackson: "be careful not to trigger bot detection", "go a little
slower", "we don't gotta close the browser after each vid"). Nov 3–5 fall outside the 10-day window
until Oct 26; rerun then. Log: `media/clips/ep20/_tiktok.log`; URLs land in `queue.json.results.json`.

The 11 Ep 18/19 items that never got scheduled (Oct 17–21) are retired in `queue.json.results.json`
(`dropped: true`; Jackson 10/24: "lets just do ep 20").

| Slot | Clip | TikTok |
|---|---|---|
| Sat Oct 24 4 PM PT | `short4-hotfix-it-for-you` | https://www.tiktok.com/@permanentunderpod/video/7700149342006430998 |
| Sun Oct 25 4 PM PT | `short9-egg-tracking-follower` | https://www.tiktok.com/@permanentunderpod/video/7700149765656300822 |
| Mon Oct 26 4 PM PT | `short10-who-coded-this-crap` | https://www.tiktok.com/@permanentunderpod/video/7700151735481928982 |
| Tue Oct 27 4 PM PT | `short1-five-is-legit` | https://www.tiktok.com/@permanentunderpod/video/7700153609178139926 |
| Wed Oct 28 4 PM PT | `short7-eight-microphones` | https://www.tiktok.com/@permanentunderpod/video/7700154709897923862 |
| Thu Oct 29 4 PM PT | `short12-jail-for-a-year` | https://www.tiktok.com/@permanentunderpod/video/7700156400491646230 |
| Fri Oct 30 4 PM PT | `short5-dont-tell-claude` | https://www.tiktok.com/@permanentunderpod/video/7700157842749132054 |
| Sat Oct 31 4 PM PT | `short2-less-than-a-pin` | https://www.tiktok.com/@permanentunderpod/video/7700159013798939926 |
| Sun Nov 1 4 PM PT | `short11-his-basement` | https://www.tiktok.com/@permanentunderpod/video/7700160708238970134 |
| Mon Nov 2 4 PM PT | `short8-dumb-contract` | https://www.tiktok.com/@permanentunderpod/video/7700162094636862742 |
| Tue Nov 3 4 PM PT | `short3-test-answers` | PENDING — outside the 10-day window; rerun `tt_upload.py media/clips/tiktok/queue.json --headful --slow 3 --pause 180` on/after Oct 26 |
| Wed Nov 4 4 PM PT | `short13-permanent-underclass` | PENDING — outside the 10-day window; rerun `tt_upload.py media/clips/tiktok/queue.json --headful --slow 3 --pause 180` on/after Oct 26 |
| Thu Nov 5 4 PM PT | `short6-platos-cave` | PENDING — outside the 10-day window; rerun `tt_upload.py media/clips/tiktok/queue.json --headful --slow 3 --pause 180` on/after Oct 26 |

Run log 2026-10-24 04:31–05:22 ET: one Studio session, `--slow 3 --pause 180`. One hiccup: after the third schedule the
next upload page bounced to the posts list and the caption editor never appeared; `tt_upload.py` now retries an item
once when the failed attempt left nothing in flight (`page_is_clean`). Studio showed no partial rows.

## Ep 21 batch (scheduled 2026-11-01, 4 PM PT daily; Ep 20 tail first)

Captions = YouTube hook + sentence + "Full episode: Underpod." + dropdown-picked tags ending `#podcastclips` (`#podcast`/`#funny` never get a suggestion list — dropped at enqueue). Handle is now @underpodpodcast.

| Date (ET) | Clip | URL |
|---|---|---|
| 2026-11-03 19:00 | `ep20/short3-test-answers` | https://www.tiktok.com/@underpodpodcast/video/7703284162488274198 |
| 2026-11-04 19:00 | `ep20/short13-permanent-underclass` | https://www.tiktok.com/@underpodpodcast/video/7703285698954136854 |
| 2026-11-05 19:00 | `ep20/short6-platos-cave` | https://www.tiktok.com/@underpodpodcast/video/7703287449014979862 |
| 2026-11-06 19:00 | `ep21/short5-bathroom-roll-call` | https://www.tiktok.com/@underpodpodcast/video/7703291444995443990 |
| 2026-11-07 19:00 | `ep21/short1-five-b-illions` | https://www.tiktok.com/@underpodpodcast/video/7703293242418220310 |
| 2026-11-08 19:00 | `ep21/short11-negative-alpha` | https://www.tiktok.com/@underpodpodcast/video/7703294804527959318 |
| 2026-11-09 19:00 | `ep21/short6-wearing-pants` | https://www.tiktok.com/@underpodpodcast/video/7703295910477974806 |
| 2026-11-10 19:00 | `ep21/short2-dont-need-5-billion` | https://www.tiktok.com/@underpodpodcast/video/7703297809994272022 |

**Doubles (Jackson 11/1: "do double days, tiktok doesn't punish that"):** the six past the 10-day horizon re-dated to a 6 PM PT second slot, same session. Nothing owed.

| Date (ET) | Clip | URL |
|---|---|---|
| 2026-11-05 21:00 | `ep21/short10-biceps-globe` | https://www.tiktok.com/@underpodpodcast/video/7703307206757797142 |
| 2026-11-06 21:00 | `ep21/short8-ugly-simulation` | https://www.tiktok.com/@underpodpodcast/video/7703309073143434518 |
| 2026-11-07 21:00 | `ep21/short7-astrology-for-men` | https://www.tiktok.com/@underpodpodcast/video/7703310657776651542 |
| 2026-11-08 21:00 | `ep21/short3-steam-games` | https://www.tiktok.com/@underpodpodcast/video/7703312163015888150 |
| 2026-11-09 21:00 | `ep21/short9-lost-another-40` | https://www.tiktok.com/@underpodpodcast/video/7703313973294173462 |
| 2026-11-10 21:00 | `ep21/short4-none-of-this-makes-sense` | https://www.tiktok.com/@underpodpodcast/video/7703315328247303446 |

**Ep 21 supercut (scheduled 2026-11-05, Jackson approved the billion montage):** YouTube goes Nov 17, but Studio's 10-day window puts TikTok inside it.

| Date (ET) | Clip | URL |
|---|---|---|
| 2026-11-11 19:00 | `ep21/short12-billion-supercut` | https://www.tiktok.com/@underpodpodcast/video/7704646037780073750 |

## Ep 22 batch (scheduled 2026-11-06, doubles — 11 clips, "14 is a lot" trimmed to 11 for YouTube too)

| Date (ET) | Clip | URL |
|---|---|---|
| 2026-11-11 21:00 | `ep22/short1-evil-qwen` | https://www.tiktok.com/@underpodpodcast/video/7704962771913395478 |
| 2026-11-12 19:00 | `ep22/short2-thank-you-ueno` | https://www.tiktok.com/@underpodpodcast/video/7704964515028274454 |
| 2026-11-12 21:00 | `ep22/short3-one-million` | https://www.tiktok.com/@underpodpodcast/video/7704966465648168214 |
| 2026-11-13 19:00 | `ep22/short4-no-bitcoin-flip` | https://www.tiktok.com/@underpodpodcast/video/7704967565965020438 |
| 2026-11-13 21:00 | `ep22/short6-punish-instinct` | https://www.tiktok.com/@underpodpodcast/video/7704971194662980886 |
| 2026-11-14 19:00 | `ep22/short7-protein-mail` | https://www.tiktok.com/@underpodpodcast/video/7704972472193535254 |
| 2026-11-14 21:00 | `ep22/short8-pm-dot-me` | https://www.tiktok.com/@underpodpodcast/video/7704973924077030678 |
| 2026-11-15 19:00 | `ep22/short9-long-live-engineers` | https://www.tiktok.com/@underpodpodcast/video/7704975480570547478 |
| 2026-11-15 21:00 | `ep22/short11-cracked-team` | https://www.tiktok.com/@underpodpodcast/video/7704977370675023126 |

**Ep 22 tail (scheduled 2026-11-13 with the Ep 23 batch):**

| Date (ET) | Clip | URL |
|---|---|---|
| 2026-11-16 19:00 | `ep22/short12-robot-us` | https://www.tiktok.com/@underpodpodcast/video/7707589170281155862 |
| 2026-11-16 21:00 | `ep22/short14-perp-arc` | https://www.tiktok.com/@underpodpodcast/video/7707590994379934978 |

## Ep 23 batch (scheduled 2026-11-13, doubles — 11 clips)

| Date (ET) | Clip | URL |
|---|---|---|
| 2026-11-17 19:00 | `ep23/short1-interim-ceo` | https://www.tiktok.com/@underpodpodcast/video/7707592847255457046 |
| 2026-11-17 21:00 | `ep23/short7-on-the-payroll` | https://www.tiktok.com/@underpodpodcast/video/7707594266637389078 |
| 2026-11-18 19:00 | `ep23/short2-have-to-suck` | https://www.tiktok.com/@underpodpodcast/video/7707595861693418774 |
| 2026-11-18 21:00 | `ep23/short6-frying-pan` | https://www.tiktok.com/@underpodpodcast/video/7707597814213119255 |
| 2026-11-19 19:00 | `ep23/short5-collectors-item` | https://www.tiktok.com/@underpodpodcast/video/7707599174757305622 |
| 2026-11-19 21:00 | `ep23/short8-first-win` | https://www.tiktok.com/@underpodpodcast/video/7707600978949737750 |
| 2026-11-20 19:00 | `ep23/short4-tree-monkey` | https://www.tiktok.com/@underpodpodcast/video/7707602282614885654 |
| 2026-11-20 21:00 | `ep23/short3-just-us` | https://www.tiktok.com/@underpodpodcast/video/7707603402871639318 |
| 2026-11-21 19:00 | `ep23/short9-vol-index` | https://www.tiktok.com/@underpodpodcast/video/7707605077917322518 |
| 2026-11-21 21:00 | `ep23/short10-why-liquid` | https://www.tiktok.com/@underpodpodcast/video/7707606573748686102 |
| 2026-11-22 19:00 | `ep23/short11-perp-arc` | https://www.tiktok.com/@underpodpodcast/video/7707608118418541846 |
| 2026-11-23 19:00 | `ep24/short5-corn1234` | https://www.tiktok.com/@underpodpodcast/video/7710154661432413462 |
| 2026-11-23 21:00 | `ep24/short4-jim-bahamas` | https://www.tiktok.com/@underpodpodcast/video/7710155879118621974 |
| 2026-11-24 19:00 | `ep24/short12-so-hungry` | https://www.tiktok.com/@underpodpodcast/video/7710157414766693654 |
| 2026-11-24 21:00 | `ep24/short7-no-voting-rights` | https://www.tiktok.com/@underpodpodcast/video/7710158670482459926 |
| 2026-11-25 19:00 | `ep24/short2-old-router` | https://www.tiktok.com/@underpodpodcast/video/7710160373021674774 |
| 2026-11-25 21:00 | `ep24/short8-hair-dryer` | https://www.tiktok.com/@underpodpodcast/video/7710162258994810134 |
| 2026-11-26 19:00 | `ep24/short13-perp-arc` | https://www.tiktok.com/@underpodpodcast/video/7710163500546657538 |
| 2026-11-26 21:00 | `ep24/short10-hospital` | https://www.tiktok.com/@underpodpodcast/video/7710165050400460054 |
| 2026-11-27 19:00 | `ep24/short3-nsa` | https://www.tiktok.com/@underpodpodcast/video/7710166529383550211 |
| 2026-11-27 21:00 | `ep24/short6-abliterated` | https://www.tiktok.com/@underpodpodcast/video/7710168325715660054 |
| 2026-11-28 19:00 | `ep24/short1-new-router` | https://www.tiktok.com/@underpodpodcast/video/7710169663895768342 |
| 2026-11-28 21:00 | `ep24/short9-10000-claudes` | https://www.tiktok.com/@underpodpodcast/video/7710170948988603670 |
| 2026-11-29 19:00 | `ep24/short11-curry-math` | https://www.tiktok.com/@underpodpodcast/video/7710172590286982422 |

## Ep 25 batch (scheduled 2026-11-30, doubles — 13 clips)

| Date (ET) | Clip | URL |
|---|---|---|
| 2026-12-01 19:00 | `ep25/short10-600-flight` | https://www.tiktok.com/@underpodpodcast/video/7714074516023954710 |
| 2026-12-01 21:00 | `ep25/short1-turkey-trash` | https://www.tiktok.com/@underpodpodcast/video/7714076178423893270 |
| 2026-12-02 19:00 | `ep25/short7-browser-garbage` | https://www.tiktok.com/@underpodpodcast/video/7714077813145652502 |
| 2026-12-02 21:00 | `ep25/short2-million-times` | https://www.tiktok.com/@underpodpodcast/video/7714079617014844694 |
| 2026-12-03 19:00 | `ep25/short13-perp-arc` | https://www.tiktok.com/@underpodpodcast/video/7714081020030569750 |
| 2026-12-03 21:00 | `ep25/short9-captcha` | https://www.tiktok.com/@underpodpodcast/video/7714082992947252502 |
| 2026-12-04 19:00 | `ep25/short12-tiny-computer` | https://www.tiktok.com/@underpodpodcast/video/7714084418876427542 |
| 2026-12-04 21:00 | `ep25/short3-super-hacked` | https://www.tiktok.com/@underpodpodcast/video/7714086662669618454 |
| 2026-12-05 19:00 | `ep25/short11-bad-takes` | https://www.tiktok.com/@underpodpodcast/video/7714088024983817494 |
| 2026-12-05 21:00 | `ep25/short5-heat-your-home` | https://www.tiktok.com/@underpodpodcast/video/7714089509494852886 |
| 2026-12-06 19:00 | `ep25/short6-barely-know-llms` | https://www.tiktok.com/@underpodpodcast/video/7714091201007226134 |
| 2026-12-06 21:00 | `ep25/short8-dartboard` | https://www.tiktok.com/@underpodpodcast/video/7715797619850726678 |
| 2026-12-07 19:00 | `ep25/short4-is-negative` | https://www.tiktok.com/@underpodpodcast/video/7715798977744194819 |

## Ep 26 batch (scheduled 2026-12-05, doubles — 12 clips)

| Date (ET) | Clip | URL |
|---|---|---|
| 2026-12-08 19:00 | `ep26/short2-google-email` | https://www.tiktok.com/@underpodpodcast/video/7715801203455757591 |
| 2026-12-08 21:00 | `ep26/short1-satoshi-auction` | https://www.tiktok.com/@underpodpodcast/video/7715802338732068118 |
| 2026-12-09 19:00 | `ep26/short3-hot-car` | https://www.tiktok.com/@underpodpodcast/video/7715804001010191638 |
| 2026-12-09 21:00 | `ep26/short12-perp-arc` | https://www.tiktok.com/@underpodpodcast/video/7715805627041189142 |
| 2026-12-10 19:00 | `ep26/short5-who-is-core` | https://www.tiktok.com/@underpodpodcast/video/7715807311926709526 |
| 2026-12-10 21:00 | `ep26/short7-bet-my-heart` | https://www.tiktok.com/@underpodpodcast/video/7715809169948839190 |
| 2026-12-11 19:00 | `ep26/short11-team-burn` | https://www.tiktok.com/@underpodpodcast/video/7715810293019905302 |
| 2026-12-11 21:00 | `ep26/short9-claude-screwed-me` | https://www.tiktok.com/@underpodpodcast/video/7715811859638668566 |
| 2026-12-12 19:00 | `ep26/short6-fork-chaos` | https://www.tiktok.com/@underpodpodcast/video/7715813004494867734 |
| 2026-12-12 21:00 | `ep26/short10-north-virginia` | https://www.tiktok.com/@underpodpodcast/video/7715814779482377494 |
| 2026-12-13 19:00 | `ep26/short4-no-lock` | https://www.tiktok.com/@underpodpodcast/video/7715816605908880662 |
| 2026-12-13 21:00 | `ep26/short8-galaxy-computer` | https://www.tiktok.com/@underpodpodcast/video/7715818427218251030 |

## Ep 27 batch (scheduled 2026-12-10, doubles — 13 clips)

| Date (ET) | Clip | URL |
|---|---|---|
| 2026-12-14 19:00 | `ep27/short1-ban-on-math` | https://www.tiktok.com/@underpodpodcast/video/7717799113928068374 |
| 2026-12-14 21:00 | `ep27/short5-quail-legs` | https://www.tiktok.com/@underpodpodcast/video/7717800781755239702 |
| 2026-12-15 19:00 | `ep27/short13-perp-arc` | https://www.tiktok.com/@underpodpodcast/video/7717802611184897302 |
| 2026-12-15 21:00 | `ep27/short9-twitter` | https://www.tiktok.com/@underpodpodcast/video/7717804045808848150 |
| 2026-12-16 19:00 | `ep27/short3-croissant` | https://www.tiktok.com/@underpodpodcast/video/7717805292448173334 |
| 2026-12-16 21:00 | `ep27/short8-snowden` | https://www.tiktok.com/@underpodpodcast/video/7717806600295140630 |
| 2026-12-17 19:00 | `ep27/short2-dog-fields-medal` | https://www.tiktok.com/@underpodpodcast/video/7717808079517027606 |
| 2026-12-17 21:00 | `ep27/short6-8mm-film` | https://www.tiktok.com/@underpodpodcast/video/7717809749282131222 |
| 2026-12-18 19:00 | `ep27/short10-ferrari` | https://www.tiktok.com/@underpodpodcast/video/7717811441616686358 |
| 2026-12-18 21:00 | `ep27/short4-waterwheel` | https://www.tiktok.com/@underpodpodcast/video/7717813412000058627 |
| 2026-12-19 19:00 | `ep27/short7-quantum-scam` | https://www.tiktok.com/@underpodpodcast/video/7717814809214897430 |
| 2026-12-19 21:00 | `ep27/short11-soapbox` | https://www.tiktok.com/@underpodpodcast/video/7717816361355037955 |
| 2026-12-20 19:00 | `ep27/short12-hungry-tokens` | https://www.tiktok.com/@underpodpodcast/video/7718086567658589462 (scheduled 2026-12-11) |
| 2026-12-20 21:00 | `ep28/short11-christmas-present` | https://www.tiktok.com/@underpodpodcast/video/7720802558004022550 |
| 2026-12-21 19:00 | `ep28/short1-tinfoil` | https://www.tiktok.com/@underpodpodcast/video/7720804179270290710 |
| 2026-12-21 21:00 | `ep28/short7-shark-budget` | https://www.tiktok.com/@underpodpodcast/video/7720805927233916182 |
| 2026-12-22 19:00 | `ep28/short12-sudafed` | https://www.tiktok.com/@underpodpodcast/video/7720807079610469654 |
| 2026-12-22 21:00 | `ep28/short2-pin-from-video` | https://www.tiktok.com/@underpodpodcast/video/7720808248869178646 |
| 2026-12-23 19:00 | `ep28/short14-not-telling` | https://www.tiktok.com/@underpodpodcast/video/7720809593068145942 |
| 2026-12-23 21:00 | `ep28/short10-hot-take` | https://www.tiktok.com/@underpodpodcast/video/7720811174115167510 |
| 2026-12-24 19:00 | `ep28/short15-perp-arc` | https://www.tiktok.com/@underpodpodcast/video/7720812910578060566 |
| 2026-12-24 21:00 | `ep28/short8-buy-a-shark` | https://www.tiktok.com/@underpodpodcast/video/7720814546851515670 |
| 2026-12-25 19:00 | `ep28/short9-shark-tank` | https://www.tiktok.com/@underpodpodcast/video/7720816122747997462 |
| 2026-12-25 21:00 | `ep28/short5-yolo-mode` | https://www.tiktok.com/@underpodpodcast/video/7720817851656834326 |
| 2026-12-26 19:00 | `ep28/short3-lip-reading` | https://www.tiktok.com/@underpodpodcast/video/7720819595400973590 |
| 2026-12-26 21:00 | `ep28/short6-recruiters` | https://www.tiktok.com/@underpodpodcast/video/7720820752190082326 |
| 2026-12-27 19:00 | `ep28/short13-two-drones` | https://www.tiktok.com/@underpodpodcast/video/7720822088801602838 |
| 2026-12-27 21:00 | `ep28/short4-three-geniuses` | https://www.tiktok.com/@underpodpodcast/video/7720823523127659798 |
