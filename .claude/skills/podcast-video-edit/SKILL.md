---
name: podcast-video-edit
description: Edit a raw podcast video recording into a polished episode — reorder segments, cut dead air safely, normalize/level audio, add title cards, lower thirds, stat callouts, a logo bug, and SFX. Use when editing, cutting, swagifying, reordering, or polishing a podcast/interview/panel recording (video or audio), or when asked to "make a podcast" from a raw recording.
---

# Podcast Video Edit

Turn a single raw recording (e.g. `.mov` from a camera) into a polished, reordered,
branded episode using only ffmpeg + whisper-cpp + Python/Pillow. No NLE needed.

> **Companion skill — `clipify`:** to carve shareable pieces out of a recording
> (short branded teasers/shorts, or long-form chapter pulls from the finished
> cut), use the `clipify` skill. It shares this skill's frame-aligned anti-drift
> recipe and logo/lower-third styling. This skill makes the episode; clipify
> slices it.

## Scripted pipeline (use this — scripts in `scripts/`, examples in `examples/`)

The mechanical work is automated; your job is the three JSON decision documents.

```
1. bash scripts/analyze.sh <raw.mov> <workdir>      # probe, audio, transcript, silence candidates, loudness
2. python3 scripts/verify_silences.py <workdir>      # band-RMS-verified dead air -> verified_cuts.json
       (run --calibrate first on a known silence + faintest speech if levels look unusual)
   >>> YOU: read transcript.csv, design the episode -> write plan.json, brand.json, render.json
       (see examples/ep1_*.json for the schemas and a real episode's decisions)
3. <workdir>/.venv/bin/python scripts/graphics.py <workdir> brand.json   # logo, cards, lower thirds, stats
4. python3 scripts/cut_render.py <workdir> plan.json # clips -> concat -> edited_raw.mov + overlays.json + sheet.md
5. python3 scripts/final_render.py <workdir> render.json --test=75   # ALWAYS test-render the head first
   # verify frames of test_head.mp4 (title card, lower third, logo bug), then run without --test
6. <workdir>/.venv/bin/python scripts/thumbnail.py <workdir> brand.json   # episode thumbnail — MANDATORY
   # (packaging is a launch-day gate). Driven by brand.json "thumbnail": you pick 3 expressive
   # frames (extract a candidate contact sheet and LOOK — shock/laugh beats neutral) + an
   # ALL-CAPS hook (~18-28 chars, complements the title, doesn't repeat it). Cutouts via macOS
   # Vision (scripts/cutout.swift, auto-compiled). ALWAYS eyeball the 320x180 shrink-test it writes.
```

The LLM judgment lives in: segment order + boundaries (from the transcript), teaser
clip picks, protect zones (visual moments), pause-keep zones, overlay titles/timing,
card copy, chapter labels. Everything else is the scripts' problem.

After the full render: spot-check frames at overlay windows (`overlays.json` has
exact final times), confirm A/V durations match, loudnorm-measure the result
(target ≈ -16 LUFS, TP ≤ -1 dBTP), and check all three LIKE + SUBSCRIBE picture-and-sound
windows per the house rule below. If peaks are hot, re-render AUDIO ONLY from
edited_raw.mov and remux with `-c:v copy` — never re-encode video for an audio fix:
`final_render.py <work> render.json --audio-only` does exactly this (~72 s on a
52-min episode vs ~10 min for a full re-encode, and the video stays bit-identical).

## Retention-informed edit defaults (channel analytics, Jul 2026 — applies from Ep 6)

When designing `plan.json`, these are the defaults; deviate knowingly. Evidence in
`analytics/report.html` (refresh with the `channel-analytics` skill):

- **Cold open ≤60 s — HARD CAP** (Jackson, 2026-08-10; applies from Ep 10), still
  the episode's single best moment (the fill landing, the confession, the clone
  reveal) + tease the end-of-show bit ("stay for the lottery tickets"). Ep 9
  proved the leak is INSIDE the teaser, not at the welcome seam: 96% still
  watching at 0:33, −51pp by 1:07, in a 94 s cold open — the hook lands, then
  overstays. Get to the marquee before it decays; measure success as the
  0:30–1:45 retention loss vs Ep 6's −26.9pp benchmark.
- **First real segment by ~2 min.** Keep welcome + check-in to ≤60 s of final-cut
  time; reorder Pico/gamer-thumb updates into mid-show palate cleansers.
- **Front-load a retainer**: one of Perp-of-Fortune / confession / AI-bit lands in
  the first 10 minutes of the cut (Ep 5 opened Perp at 27:08 — after most viewers
  had left).
- **Target 45–55 min final cut.** Median viewer stays 3–7 min of a 60–85 min
  episode. Trim hardest inside long explainers — every episode's retention cliff
  sits in one (Ep 4: 22:00 'Freeze functions'; Ep 2: the perps explainer;
  Ep 1: stablecoins-to-zero). An explainer that can't be tied to live stakes or a
  personal story is the first candidate to shorten.

## Pipeline overview (what the scripts do, for debugging or extending)

1. **Probe & context** — `ffprobe` the file (duration, streams, fps, loudness).
   Look for a prep doc / rundown near the file (e.g. `*prep*.md` on the Desktop):
   it tells you the intended segments AND production intent (e.g. "record the cold
   open last, cut it to the front").
2. **Extract audio** — `ffmpeg -vn -c:a copy` to m4a; also a 16 kHz mono WAV for whisper.
3. **Transcribe** — `brew install whisper-cpp`, download `ggml-small.en.bin` from
   huggingface ggerganov/whisper.cpp, run `whisper-cli -m model -f audio16k.wav -ocsv`.
   The CSV (start ms, end ms, text) is the map for everything: real segment
   boundaries, reorder anchors, overlay timing, teaser quotes.
4. **Plan the order** — find structural lines in the transcript ("welcome to the show",
   "let's transition", "our last segment"). Classic shape: cold-open teaser clips →
   title card → official intro (often recorded mid/late!) → segments → outro →
   bloopers/meta as post-credits stinger → end card. Segment boundaries usually land
   where blocks are *contiguous* in the source — exploit that to minimize cuts.
5. **Cut dead air SAFELY** (see below — naive silencedetect WILL cut quiet speakers).
6. **Graphics with Pillow** (homebrew ffmpeg often lacks drawtext!): title card and
   end card (blurred video frame + text), lower-third PNGs per segment, stat-callout
   PNGs, logo badge. Copy system fonts (e.g. `/System/Library/Fonts/Supplemental/Arial
   Black.ttf`) to a path without spaces.
7. **Render clips** — one ffmpeg per keep-interval: `-ss S -t D -i src -vf
   fps=30,format=yuv420p -c:v h264_videotoolbox -b:v 10M -c:a pcm_s16le -ac 1`
   into `.mov`. PCM audio makes concat gapless (AAC priming causes clicks at joins).
   Parallelize with ~3 workers. Re-encoding per clip keeps every cut frame-accurate
   and avoids cumulative A/V drift (never use one giant select= graph for 50+ cuts).
8. **Concat** — concat demuxer with `-c copy`. ffprobe each clip's *actual* duration and
   build a source-time → final-time map for overlay scheduling and the segment sheet.
9. **Final pass** — single re-encode: overlay chain (looped PNG inputs with
   `enable='between(t,a,b)'`), logo bug (`format=rgba,scale=170:-1,
   colorchannelmixer=aa=0.8`, disabled during cards), audio chain + SFX mix,
   `h264_videotoolbox -b:v 7500k`, `-movflags +faststart`.
10. **Deliverables** — final mp4 + a segment-times markdown sheet. The sheet ALWAYS
    includes BOTH a paste-ready **YouTube description** (HOUSE FORMAT, set by the
    Ep 4 published copy: hook paragraph → `🔥 On the Agenda` heading + bare `m:ss`
    chapters (>=10s spacing) → location line + `Disclaimers:` → `GLOSSARY` as
    condensed `•` bullets at the BOTTOM → `🔔 Subscribe for next week:` teaser;
    no tags on the episode) AND a paste-ready **Spotify description**
    (same body, glossary inlined as plain text since Spotify ignores markdown, and
    chapters in parenthesized `(m:ss)`/`(h:mm:ss)` form with >=30s spacing — Spotify's
    parser prefers that format). Also a clickbait title + alternates, a chapter table,
    and the captions note (upload the SRT regenerated from the FINAL cut).

## The dead-air trap (critical)

Far-mic / laptop-speaker participants can speak at **−55 dB RMS** while normal speech
is −37 dB. `silencedetect` at any sane threshold flags their speech as silence, and
whisper word timestamps tile contiguously (words stretch across real pauses), so
transcript gaps can't verify either. The fix that works:

- Get candidates: `silencedetect=noise=-38dB:d=2.0`.
- Verify each candidate by measuring speech-band RMS of its interior
  (`highpass=f=200,lowpass=f=3500,astats=measure_overall=RMS_level`, on
  `[start+0.3, end-0.3]`). Only cut if RMS < **−62 dB** (calibrate: measure a known
  true silence and the faintest real speech first).
- Keep ~0.7 s of each cut pause (1.2 s where pauses are content, e.g. on-camera
  business); skip protected zones (visual moments). Require ≥1 s net removal.
- Expect to reject ~60% of candidates. ~2–3 min of true dead air per 90 min is normal.

## Audio chain — stable & equal speaker levels (uneven multi-mic recordings)

```
highpass=f=70,
afftdn=nr=22:nf=-52:tn=1,
acompressor=threshold=-20dB:ratio=3:attack=15:release=250:knee=6,
loudnorm=I=-16:TP=-1.5:LRA=5
```

The goal is every presenter at a stable, equal loudness — critical when one mic
is far/remote (e.g. a laptop) and others are close. The right metric is **LRA
(loudness range)**, NOT a peak/RMS spread: LRA captures the slow, macro variation
*between speakers and sections* that you actually hear as "fluctuation."

- **Measure LRA** with `loudnorm=...:print_format=json` (read `input_lra`) on a
  representative 10-min multi-speaker chunk. Raw conversational ≈ 10 LU; target
  **≈ 5 LU** for "stable and equal." Also check std of short-term loudness
  (`ebur128=metadata=1,ametadata=print:key=lavfi.r128.S`) — should roughly halve.
- **`loudnorm` (dynamic, low LRA target) is the leveler that works.** LRA=5 pulls
  the range from ~10 → ~4.7 LU. It's the EBU reference leveler — smoother on speech
  than alternatives and the only thing here that meaningfully reduces *macro*
  variation between speakers.
- **`acompressor` first** tames within-speaker peaks/micro-dynamics (plosives,
  emphasis) so loudnorm has less to do; keep it gentle (ratio 3, soft knee).
- **DON'T use `dynaudnorm` for this** — it's a windowed normalizer that *pumps*
  on a single mixed track, ramping gain up/down as speakers alternate. Measured:
  it INCREASED the range (raw 4.8 → 11.7 LU in a uniform-quiet window) and was the
  main cause of the perceived fluctuation. Compressors with ms timing also don't
  help LRA — they only touch micro-dynamics, not the between-speaker macro level.
- The final pass then measures the chain output and applies a small constant
  `volume` correction + `alimiter` to land exactly −16 LUFS / −1.5 dBTP. (`linear`
  two-pass loudnorm does NOT fix fluctuation — it's constant-gain; you need the
  dynamic low-LRA stage above for that.)
- **A sample-limited master decodes ~1.35× HOT, so `limit` is not the delivered
  ceiling and `target_lufs` is not the delivered loudness.** Ep 8 measured the
  overshoot factor twice, consistently: `limit` 0.84 (−1.5 dBFS) → **+1.1 dBTP**;
  `limit` 0.65 (−3.7 dBFS) → −1.1 dBTP. It's the 192k→48k resample plus the AAC
  encode reconstructing peaks between the limited samples, and it can be as few as
  4 samples in a 52-min program — so *measure the decoded file*, don't trust `limit`.
  Budget ≈1.4 dB: for TP ≤ −1 dBTP use `limit` ≈ 0.65. Then note the limiter EATS
  loudness at that ceiling (−16.5 → −17.4 LUFS on Ep 8). Because the limiter fixes
  true peak regardless of how much gain precedes it, raise `target_lufs` as pure
  make-up (Ep 8: −14.5 → delivered −16.8) and re-check — it's a *pre-limiter
  setpoint*. Stop when extra gain stops buying loudness (+1.5 dB → +0.6 LU means the
  limiter is absorbing the rest; pushing on just flattens transients). Use
  `--audio-only` for these iterations — each one is ~72 s.
- For true per-speaker equality with zero pumping you'd diarize + apply per-speaker
  static gain; the chain above gets ~90% of the way with no extra deps. Revisit
  diarization only if a single track still isn't enough.
- Mix SFX *after* the chain: `adelay=<ms>:all=1` + `amix=normalize=0` + alimiter.
  Pre-normalize SFX to ~−20 LUFS so they sit under speech.

### Voice-enhancement front-end (de-essing, EQ, declick) — for shaky/far-mic feeds

When a feed is rough (sibilant, boxy, clicky, far-mic), put a cleanup front-end
*ahead of* the leveler. Order matters: **repair → denoise → (pre-gain if the feed is
quiet) → corrective EQ → de-ess → compress → air → loudnorm** (declick before denoise
so it repairs the artifact, not a smeared copy; pre-gain *after* denoise so `afftdn`
still sees the native floor and `nf` stays valid; EQ before de-ess so the de-esser only
chases true sibilance; air *after* de-ess so it isn't immediately chased; loudnorm
always last). Drop-in front-end (Ep 3's `render.json` chain), all ffmpeg-native:

```
highpass=f=80, adeclick,
afftdn=nr=18:nf=-50:tn=1,                                   # gentle (nr 12–18, not 22); nudge nr/nf up when pre-gaining a quiet feed
volume=16dB,                                                # ONLY for quiet inputs — see bullet below; omit if peaks already sit above the comp threshold
equalizer=f=260:t=q:w=1.2:g=-3,                             # cut 200–400 Hz mud/boxiness
equalizer=f=2800:t=q:w=1.4:g=2.8,                           # presence/intelligibility lift
equalizer=f=6500:t=q:w=2:g=-2,                              # pre-tame harshness
adynamicequalizer=dfrequency=6800:dqfactor=2.5:tfrequency=6800:tqfactor=2.5:\
mode=cutabove:threshold=0:ratio=4:range=8:attack=2:release=40,   # transparent dynamic de-esser
acompressor=threshold=-20dB:ratio=3:attack=15:release=250:knee=6,
treble=f=9500:width_type=q:w=0.8:g=2,                       # gentle "air"/sheen for clarity — safe default polish, keep ≤2–3 dB
loudnorm=I=-16:TP=-1.5:LRA=5
```

- **De-ess with `adynamicequalizer`**, not ffmpeg's broadband `deesser` — it only
  attenuates the sibilance band when it gets loud, and `range=8` caps reduction at 8 dB
  so it can't lisp the voice. (ffmpeg `deesser`'s default `i=0` is a no-op — easy to
  "add a de-esser" and ship zero effect.) Target 5–9 kHz, 3–8 dB on peaks only.
- **Verify it's tonal-only**: measure mud/presence/sibilance band RMS before vs after
  (`bandpass + astats`) — expect presence ↑, sibilance ↓, with integrated/TP/LRA
  unchanged. If sibilance constant-gain drops or the voice dulls, back off.
- **Quiet inputs silently DISABLE the compressor — pre-gain it into range (do this by
  default for quiet feeds).** A fixed-threshold `acompressor=threshold=-20dB` is a *no-op*
  when input peaks sit below the threshold, so the chain ships with the leveler doing all
  the work and plosives/emphasis untamed. Camera-/room-mic episodes run very quiet (Ep 3
  was −43 LUFS integrated, peaks −21.6 dBFS — right *at* the −20 dB threshold, so it never
  engaged). Check early: `astats=measure_overall=Peak_level+RMS_level` (plus `input_i`
  from analyze.sh). If peaks are within ~3 dB of (or below) the comp threshold, insert a
  clean `volume=<makeup>dB` **after** denoise to land peaks ≈ −6 dBFS (Ep 3: +16 dB).
  The trailing `loudnorm` re-normalizes to −16, so the pre-gain only changes the
  level-dependent stages (compressor, de-ess detection, final `alimiter`) — it does NOT
  change final loudness. **Confirm it engaged** via crest factor (Peak − RMS) on a chunk
  before/after: it should drop ~0.5–1.5 dB (Ep 3: 16.2 → 15.6 dB) and RMS should rise at
  matched peak (denser, steadier voice). A/B three short renders (raw-leveled / current /
  pre-gained) and listen before committing.
- **Always include the high-shelf "air" lift** (`treble=f=9500:w=0.8:g=2`, after the
  de-esser): it's a safe default polish that adds clarity/sheen. The 6.5 kHz dip already
  upstream keeps it from stacking into harshness; keep it ≤2–3 dB and the de-esser will
  still cap any sibilance it lifts.
- **Denoise ONCE.** Stacking `afftdn`+`arnndn`(+`anlmdn`) or a deep denoiser on top of
  `afftdn` robotizes the voice. `arnndn` needs an external `.rnnn` model
  (GregorR/rnnoise-models; `somnolent-hogwash` is a sane podcast default).
- **DeepFilterNet** (`deep-filter` CLI, MIT/Apache, ~25× realtime on CPU, 48 kHz) is the
  one external dep worth it — but ONLY when the feed is genuinely *noisy*. For a quiet
  recording (good speech-band SNR), it adds a sterile/"underwater" character for no gain;
  prefer the native chain. If you do use it, cap with `--atten-lim-db 18` and drop `afftdn`.
- **Skip `adeclip`** unless the input actually clips — check `input_tp` first (Ep 2 was
  −11.8 dBTP, no clipping, so declip was a no-op and omitted).

## SFX & music

freesound.org preview MP3s are fetchable without auth: scrape
`https://freesound.org/search/?q=<query>` for `cdn.freesound.org/previews/*.mp3`
(use a browser User-Agent). Good queries: "whoosh transition", "logo sting".
Trim/fade and loudnorm before mixing.

### HOUSE RULE — every transition gets BOTH a sound AND a wipe

Jackson's standing instruction (Ep 8): "always do transition sound + wipe." A block
boundary that only whooshes reads as a glitch; only wiping reads as silent-movie. They
are two separate keys in `render.json` and it is easy to ship one and forget the other —
**Ep 8 v1 had 12 `sfx` entries and `"anim": []`, so the wipes were simply absent** and
the user noticed. Enumerate the transition block list ONCE and write both arrays from it:

```
"sfx":  [{"block": "S2a", "file": "sfx_whoosh.wav", "offset": -0.3}, ...]   # block-relative
"anim": [{"file": "wipe.mov", "start": <FINAL s>, "end": <FINAL s>, "x": 0, "y": 0}, ...]
```

- **`sfx` is block-relative, `anim` is absolute FINAL time.** That asymmetry is why
  `anim` must be written AFTER `remote_cut.py`/`cut_render.py` produce final times (read
  them out of `sheet.md`/`clips.json`); `sfx` can be authored up front. Sequence the work
  so the `anim` pass is a mandatory step, not an afterthought.
- **Start each wipe ~0.18 s BEFORE the cut**, `end = start + 0.4`. `wipe.mov` (qtrle
  alpha, 12 frames @ 30 fps) peaks at only ~12.6% screen coverage around t≈0.18 — it is
  a decorative gold accent bar, NOT a masking transition, so line its peak up with the
  splice or it just looks like a stray graphic.
- `anim` entries also carry document-style overlays (a dimmed frame + a paper table, Ep 13's
  `levels_*.mov`); give those `"hide_logo": true` so the corner bug drops out for the window.
- Verify transition wipes and whooshes against transition blocks only: each transition
  block has one `wipe.mov` anim and one `sfx_whoosh.wav` sfx. Count other anim/sfx
  separately (the CTA rule below adds three other pairs), then spot-check frames at 2–3
  wipe start times in the finished mp4.

### HOUSE RULE — three LIKE + SUBSCRIBE pop-ups

- Every full episode, couch/remote/gallery, needs the existing animated pop-up and
  matching sound three times: approximately **2:00 of FINAL time**, approximately the
  halfway point of FINAL time, then approximately the final few minutes before the end
  card. Move each to the nearest natural pause, light reaction, or segment lull. Never
  cover punchlines, key explanations, or emotional beats. Require a clear 6s window
  with no cards, wipes, lower-thirds, PiP entrances, or important on-screen content.
- Keep the pop-up unobtrusive. Reuse the existing 6s animation and matching SFX, with
  the sound soft under voices rather than an attention spike.
- Copy `likesub.mov`, `sfx_likesub.wav`, `wipe.mov` and `sfx_whoosh.wav` from `media/brand/house/`
  into the workdir. All are purge-safe there. If the folder is gone, rebuild it with
  `scripts/build_house_assets.py <outdir> <scratch>`; never skip the pop-ups.
- Add one paired `anim` and `sfx` entry per placement. `episodes/ep15/render.json` is
  the schema reference; its late timestamps are not the target timing for new edits.
```json
{"anim":[{"file":"likesub.mov","start":120.0,"end":126.0,"x":0,"y":0}],
 "sfx":[{"file":"sfx_likesub.wav","block":"INTRO","offset":12.0}]}
```
- Use the real block and block-relative offset. Require an exact 6s window and
  `anim.start == blk_start(block) + offset`.
- Before the full render, count exactly 3 `likesub.mov` anim entries and 3 matching
  `sfx_likesub.wav` sfx entries. Copying assets alone is not enough.
- After render, inspect ALL THREE windows in the FINAL MP4: frames near `start+1.5` and
  `start+3.9`, plus a picture and audio preview confirming the clicks and bell are in
  sync. Verify each stays unobtrusive, does not step on speech or punchlines, mask
  voices, or create a distracting spike. `--test=75` does not reach the first pop-up.
  Record all three timestamps and QA in `segment-times.md`.
- Static end-card wording, a description subscribe teaser, or host speech does not
  replace any animated+sound pair. Do not fabricate host narration.

### HOUSE RULE — every host is on screen when their name is said in the intro

Jackson's standing instruction (2026-12-11): Eps 26 and 27 never showed Chris or Tyler
during the roll call. Cause: the intro opened with a `force_shots` solo on Jackson that
ran across the whole roll call (Ep 27: `1.9–10.0`, while "Hey, it's Tyler" / "It's
Chris" landed inside it), and a 1 s name is far under `min_shot`, so the planner would
have absorbed it anyway.

- **Remote episodes:** find the roll call in `session.md` (each host saying their own
  name, or Jackson naming them). Pin ONE `force_shots` trio from just before the first
  name to just after the last: `{"m0": .., "m1": .., "type": "trio"}` (duo for a
  two-host episode). Split-screen is the default because each name is ~1 s and solo
  cuts that short flicker. A solo per host is fine only when each intro runs ≥2 s.
- Any forced solo on the welcome line must END before the first name. Never let a
  forced window on one host span another host's name.
- An absent host named in the intro needs no shot.
- **Gallery episodes:** the roll call must land on `wide` or on the named host's tile;
  check `shots.json` at each name. **Single-cam:** no punch-in that crops a host out while their name is said.
- **Verify before the full render:** in `remote_preview.py` output (or `cutlist.json`),
  the shot at each name's timestamp includes that host. Then pull a frame at each name
  from `test_head.mp4` and look.

## Branding quickly with Pillow

- Logo badge: rounded-rect dark card + flat icon drawn from rounded rectangles +
  show name in Arial Black; export PNG with alpha, reuse at 3 sizes (card centerpiece,
  end-card mark, 170 px corner bug at ~0.8 alpha).
- Lower thirds: dark rounded box, accent side-bar, yellow kicker line + white title,
  auto-width from `textbbox`. Show each for ~6 s at segment starts.
- Stat callouts (top-right) for "numbers" moments (confessions, prices) ~10–12 s.
- Cards: grab a frame (`-ss T -frames:v 1`), GaussianBlur(22) + 55% black blend.

## Creative reframes (punch-ins / face-cuts / slow pushes)

A locked-off single-camera wide (e.g. a couch two-shot) goes visually flat over an
hour. Simulate a multicam by cropping-and-scaling the static frame to a tighter shot
of the active speaker, or a slow Ken-Burns push for emphasis. Author in `plan.json`:

```
"reframes": [
  {"block": "MAIN", "src_time": 1035.0, "dur": 7, "preset": "tyler"},   # punch right host
  {"block": "MAIN", "src_time": 869.0,  "dur": 7, "preset": "center"},  # group / laptop guest
  {"block": "MAIN", "src_time": 1380.0, "dur": 6, "preset": "push"}     # eased push for a zinger
]
```

`cut_render.py` maps each `(block, src_time)` to final time exactly like overlays
(→ `reframes.json`; `dur` is FINAL-time seconds). `final_render.py` applies the WHOLE
schedule as **one `zoompan` pass** with piecewise expressions of `on/30`:

- **One scaler pass, not N crop/scale branches.** Splitting the stream into a branch
  per window costs N× the per-frame scaling over a 60-min file; a single `zoompan`
  whose `z`/`x`/`y` are piecewise-by-time is O(1 pass). Outside every window `z=1` →
  the crop is the full frame (≈ identity), so wide shots are untouched.
- **Frame-exact.** `d=1:s=1280x720:fps=30` is 1:1 in→out, so the anti-drift work
  (PTS restamp, frame↔sample match) is preserved — verify on the final file anyway.
- Presets live in `render.json` (`reframe_presets`): `{zoom, cx, cy}` per name. Defaults:
  `jackson`/`tyler` (zoom ~1.85 on a side seat), `center` (zoom ~1.5 on the laptop/group),
  `push` (eases `z` 1→1.12 across the window). An explicit `"rect":[x,y,w,h]` overrides.
- Keep upscale ≲1.85× (720p source) or it softens; static presets are hard "face cuts",
  `push` is the only animated one. Lower-thirds/logo composite AFTER, so captions stay
  full-frame and sharp even over a punch-in.
- **Don't reframe where the camera already moves.** If the operator tilts/pans for a
  beat (e.g. to a dog), leave that span wide — cropping the non-standard framing looks
  wrong, and the real camera move already supplies the variety. Space punches ~30–60 s
  apart, hold 5–7 s; favor the safe `center`/`push` when speaker attribution is uncertain.

## Gallery recordings (one video of the call grid + one mixed track — built for Ep 17)

When the call client records ONE file (a fixed grid of host tiles on black, e.g. a
Meet/Zoom gallery) instead of per-host cams, neither the couch flow nor the remote
flow fits: there is no per-person audio, no active-speaker border, and the full
grid is visually dead for an hour. The gallery mode simulates a multicam by
cropping the active speaker's TILE to full frame and hard-cutting between tiles.

```
1. analyze.sh <src.mp4> <work>  +  verify_silences.py <work>        # as single-cam
   mkdir -p <work>/audio && ln -s ../audio16k.wav <work>/audio/mix_16k.wav
   echo '{"mix": 0.0}' > <work>/offsets.json                        # check_bounds works on the mix
2. uv venv --python 3.12 <work>/.venv-dia && uv pip install torch torchaudio speechbrain numpy scipy
   <work>/.venv-dia/bin/python gallery_diarize.py <work> enroll.json  # -> speech.json
3. <work>/.venv-dia/bin/python gallery_layout.py <work> plan.json     # -> layout.json (shares/spotlights)
4. <work>/.venv-dia/bin/python gallery_shots.py  <work> plan.json     # -> shots.json
   >>> YOU: plan.json (with the "gallery" key), brand.json, render.json; gate every
       block edge with check_bounds.py <work> <t> ...  (12 boundaries on Ep 17, all OK)
5. graphics.py -> cut_render.py (splits every keep-interval at shot boundaries and
   renders each piece as crop+scale) -> final_render.py --test=75 -> full -> thumbnail.py
```

- **Tile geometry comes from a frame, not a guess.** Threshold a full-res frame
  (`luma > 18`) and take the row/column bands of the non-black regions: Ep 17's
  1080p Meet grid was three ~916×516 tiles (Chris top-left, Jackson top-right,
  Tyler bottom-centre). Use EVEN w/h. `plan.json["gallery"]`:
  `tiles` {person: [x,y,w,h]}, optional `tight` (a 768×432 face crop inside the tile,
  1.67× upscale — the ceiling before it goes soft), `badges` (see below), and the
  schedule params `min_shot` 2.0 / `wide_overlap` 1.0 / `wide_min` 2.5 /
  `punch_after` 24 / `punch_dur` 9.
- **Attribution is by VOICE, enrolled from the roll call.** `gallery_diarize.py`
  takes `enroll.json` = {person: [[s,e],...]} — the intro "this is Jackson Cook" /
  "it's Tyler" / "it's Chris" lines plus one longer passage each you can attribute
  from context (the host who answers "Chris, what's the damage?"). ECAPA embeddings
  (speechbrain/spkrec-ecapa-voxceleb, cached in ~/.cache/huggingface) on 1.5 s
  windows, cosine to the enrolment centroids, two self-training rounds. Ep 17:
  6,666 windows, median margin 0.44, 16/45/33% Jackson/Tyler/Chris — Tyler led the
  23-min Spark block, so that split was right. **Verify with frame STRIPS, not
  whole-tile motion:** per-tile motion agreed with the voice only ~60% of spans
  because Jackson laughs/fidgets while others talk; 8 frames across a disputed span
  (mouth cycling on the attributed tile, others still) settled it in the voice's
  favour every time. Spans are mutually exclusive (one voice per 10 ms cell), so
  "overlap" is not observable from a mix.
- **The grid is not always on screen — detect it, don't assume it.** A 120 s contact
  sheet missed Ep 17's two Perp-of-Fortune dashboard shares (2 s and 3 s). Any tile
  crop over a share is a slice of someone's screen. `gallery_layout.py` keys on the
  client's blue name badges at fixed tile positions (`badges` patches; a frame is
  "grid" iff every patch is blue) at 2 fps and writes `other_spans`; the shot
  scheduler holds `wide` there (±0.25 s) so the share IS the shot. If `badges` is set
  and layout.json is missing the scheduler exits rather than silently assuming grid.
- **Every shot change is a HARD CUT.** Tiles are separated by black gutters, so an
  eased move crosses the seam exactly like the Ep 8 vertical boomerang. The schedule
  is lookahead + sticky (same rules as `remote_face_crops.py`): a new speaker takes
  the shot at their onset only if they then hold ≥ `min_shot` s of talk; a "yeah" on
  another tile never flips it. **Wide = churn, not overlap:** ≥3 voice changes among
  ≥2 people inside 4 s marks a group beat (laughs, crosstalk) → whole grid. Long
  solo runs alternate tile → `_tight` → tile every `punch_after`/`punch_dur` s so a
  40 s answer is not one frame. Ep 17: 285 shots, median 9 s, wide 4%, tight 13%.
- **Render as per-clip static crops, not zoompan.** `cut_render.py` splits every
  keep-interval at shot boundaries (slivers < 0.4 s absorbed), and each clip gets
  `crop=w:h:x:y,scale=1280:720:flags=lanczos` (wide: just the scale). It is free
  (the clip is re-encoded anyway), frame-exact, and avoids N chained zoompan passes
  over 1080p (a 285-window schedule would be 8 passes). Clip count jumps from ~30 to
  ~850; 4 workers, ~10 min. Clips carry `"shot"` in clips.json for clipify later.
- **Gallery Shorts need their own speaker schedule.** Run
  `gallery_clip_source.py <work> <plan.json> <name> <raw-start> <raw-end>` to make
  an unbranded 1280×720 tile source and print the clip entry. `--keys` accepts
  absolute `time:person` pairs; `--start` / `--end` set the actual in/out within
  the padded source. It refines `layout.json` share spans at 30 fps and switches
  to a centered screen-share crop there. For animated layout changes, inspect
  exact frame indices: `--lead-frames` covers movement before the badges vanish,
  and `--wide-hold` opts into a held dashboard insert. Moving shares remain the
  default. The clip gate checks switches, not whether the dashboard fits. Run clipify's
  before/after gates and let clipify add the audio chain, logo, caption, and ender.
- **Disk: budget ~15 GB free before cut_render.** 850 clips at 10 Mbps ≈ 4.7 GB,
  edited_raw ≈ 5.6 GB, final ≈ 3.5 GB, the diarization venv 0.7 GB. Ep 17 ran the
  volume to zero mid-render and every tool call died (the harness could not open its
  own output file) until Jackson freed space by hand. `df -h` first; `media/attic`
  and older `media/epN/work/clips` are the documented deletables.
- The name badges ("Swag Dog") ride inside the tile crops — keep them, they read as
  on-brand lower-left bugs. Lower thirds sit over them.
- Single mixed track → the standard single-cam audio chain; no per-track gains.
  Thumbnail faces take `"crop": [x,y,w,h]` so the Vision cutout sees one tile.
- Thumbnail face crops should stop ABOVE the badge row (tile height −76 px on Ep 17),
  or a blue sliver survives the cutout.
- Sync-check against `edited_raw.mov`, not the source: 291 clips means any per-clip
  bookkeeping error compounds, and the first check against the source showed a fake
  +4.3 s "drift" that was the clips.json timeline (fixed: frames/FPS, see Gotchas),
  while every clip's own audio matched the source at 0 ms.

## Fully-remote episodes (each host records their own camera — built for Ep 5)

When the hosts are on a call and each records LOCALLY (QuickTime per person, possibly
split into several files by crashes/restarts), the single-recording pipeline doesn't
apply. Use the `remote_*.py` scripts instead of `analyze.sh`/`cut_render.py`:

```
1. remote_sync.py <work> sources.json        # 16k wavs + metadata offsets -> offsets.json (HINT ONLY)
2. remote_sync_bench.py <work> [clapT ...]   # sync.html: a HOST drags waveforms + plays until
   #  group claps sound like ONE hit, hits Confirm, pastes the offsets JSON back to you ->
   #  overwrite offsets.json. NOT optional — do this EVERY remote episode (see below).
3. remote_transcribe.py <work>               # per-track whisper -> session.md (attributed!)
   remote_sync.py <work> --validate          # turn-gap medians; sanity-check the bench numbers
   remote_sync.py <work> --claps m0 m1       # optional: verify vs counted group claps
   >>> YOU: read session.md, design blocks -> write remote_plan.json + brand.json + render.json
3b. check_bounds.py <work> --plan remote_plan.json   # MANDATORY GATE — exit 1 blocks the edit
   #  every block m0/m1 must sit in a measured all-silent union gap (see the
   #  boundary rule below); fix any "ON SPEECH" boundary before proceeding
4. graphics.py <work> brand.json
4b. remote_motion.py <work>                  # OPTIONAL: per-host VISUAL reaction spans
   #  -> motion.json. Needed only if the plan sets params.react_thresh (see below).
5. remote_cutlist.py <work> remote_plan.json # multicam shot plan -> cutlist.json
6. remote_preview.py <work>                  # planned cut as a transcript — READ IT,
   fix boundaries/mics/mutes in the plan, re-run 5+6 until it reads coherently
7. remote_cut.py <work> remote_plan.json     # clips+concat+overlays.json/pip.json/sheet.md
   # remote_cut CONSUMES cutlist.json: re-run step 5 after ANY plan or sources.json edit
   # (Ep 20 v1 rendered the raw, non-dereverbed tracks because the cutlist predated the repoint)
8. final_render.py <work> render.json --test=75   # picks up pip.json automatically
9. remote_attribute.py <work> <final.srt> episodes/epN/transcript-attributed
   # person-attributed SRT+MD for the FINAL cut (deliverable, like the plain SRT)
9b. thumbnail.py <work> brand.json           # episode thumbnail — MANDATORY (see step 6
   # of the single-cam pipeline for the picking rules; "track" = sources.json track name)
10. remote_face_crops.py <work> <final_start> <final_end>   # per-clip, for clipify
   # prints the "face_crops" array for one vertical short; then GATE the clips.json
   # with clipify's scripts/verify_clips.py before rendering (see the crop rule below)
```

### THE BOUNDARY RULE (standing, from Jackson — never cut mid-word)

Every splice boundary — block m0/m1, content removals, cold-open clip edges —
must sit inside a **measured all-silent union gap across ALL tracks**, found with
the 10 ms RMS envelope (`scripts/check_bounds.py`), NEVER a whisper timestamp.
Whisper start/end times tile across real pauses and routinely sit ~1 s off; the
envelope is the only arbiter. This applies without being asked, every episode:

- `check_bounds.py <work> --plan remote_plan.json` is a mandatory gate (step 3b)
  before cutlist/preview; it exits 1 and names the offending boundary.
- Explore candidate seams with `check_bounds.py <work> --spans <m0> <m1>` — it
  prints per-track speech spans and the all-silent gaps with midpoints; put the
  boundary at a gap midpoint.
- When picking between gaps, **micro-whisper the edges** (extract 3–6 s at the
  candidate resume/exit point, whisper that chunk) to confirm which words air on
  each side — a gap can be real yet split a stuttered restart from its sentence.
- Surgical content removals (e.g. "cut the X discourse") get NO whoosh/wipe —
  omit that block pair from `sfx`/`anim` so the join stays invisible; whooshes
  are for topic transitions only. Both edges still gate through check_bounds.
- Contiguous chapter joins share one master point, so the gate checks it once
  and snap() moves both edges identically.
- A host-directed cut INSIDE a phrase (Ep 18: "cut right after 'information here'")
  needs `"hard_m1": true` / `"hard_m0": true` on the block edge, or snap() silently
  moves it back to the nearest silent gap and the ask ships un-done. Find the word
  boundary on the 10 ms envelope + micro-whisper first; check_bounds will report it
  ON SPEECH, which is expected for that edge only.

What's different from the one-camera flow (all learned the hard way on Ep 5):

- **Verticals off a remote episode are face-crop clips, and EVERY crop switch is a
  hard cut** (mode `"cut"`, which `remote_face_crops.py` is the only thing that should
  ever emit). The 406 px column is narrower than the gap between any two faces, so an
  eased move necessarily passes through the panel seam — wall plus two half-faces —
  and reads as the shot swinging off someone and *boomeranging* back. Ep 8 shipped 8
  clips like that. Both this and clip in/out truncation are now enforced by
  `clipify/scripts/verify_clips.py`; run it before every clip render.
- **Speaker switches inside a layout need a real shot behind them (Ep 14 flicker).**
  `remote_face_crops.py` builds the schedule with lookahead: a switch fires at the new
  speaker's onset only if they then talk for ≥ `params.face_min_shot` s (default 1.0;
  the VAD smear alone is ~0.4 s, so don't go below ~0.6), and the current speaker is
  sticky while talking. Layout keys are frame-exact and `clipify.py` fires them on the
  nearest frame — a key rounded past the source cut put one frame of the new layout
  under the old crop. `verify_clips.py --rendered` now measures that.

- **Sync ground truth is the HUMAN, not metadata (Ep 5's hardest lesson) — the
  bench is a STANDARD step now, not a fallback.** `com.apple.quicktime.creationdate`
  was wrong by 26 SECONDS to 3.5 MINUTES across files in the same session — treat
  it as a rough hint only. Turn-gap medians (±6s window) can't see errors that
  large, and clap-cluster searches will confirmation-fit wrong offsets among many
  transient candidates. `remote_sync_bench.py` builds the bench (per-track
  waveform strips + draggable offsets + synchronized browser playback +
  jump-to-clap buttons); a host aligns by ear/eye and pastes the exported offsets
  back — every downstream editorial judgment depends on these numbers, and with
  wrong offsets the merged transcript reads as scrambled crosstalk that no amount
  of beat surgery fixes. Ep 5 burned days of edit iteration before doing this;
  it takes the host ~10 minutes. Do it before ANY editorial work, every time.
- **Sync: there is NO shared audio.** With headphones, each track contains ONLY its
  owner's voice — envelope cross-correlation and VAD-complementarity searches both
  fail (weak z-scores, garbage offsets). What works: `com.apple.quicktime.creationdate`
  (capture START, 1 s resolution, NTP => ±0.6 s; the plain `creation_time` tag is the
  SAVE time — do not use it). Validate with merged-transcript turn-taking gap medians
  per incoming track (should agree within ~±0.5 s) and, if the hosts did a counted
  group clap, `--claps` (claps from separate rooms cluster to ±0.4 s — call latency +
  reaction skew, so claps CONFIRM alignment but can't refine below that).
- **±0.3–0.5 s cross-track error is fine** — each host's own A/V comes from one file
  (internally sample-exact); the residual only shifts *reaction* timing in the mix.
  Cut boundaries snap to all-silent gaps, so word onsets aren't at risk.
- **Speaker attribution is free**: one track = one person. Merged `session.md` is a
  diarized transcript with zero extra work. BUT whisper hallucinates repeated lines on
  long near-silent stretches of an own-voice track ("...like I said, like I said",
  "Thank you. Thank you.") — judge activity by VAD, never by transcript density.
- **Speaker-mic bleed:** if a host used speakers (bleed of others on their mic —
  low amplitude relative to their own voice), gate that track harder: raise its
  audio-span threshold (~0.010 RMS), tighten pads/merge (0.3s/0.8s), deepen its
  idle attenuation (~0.06). Aligned bleed doubles as slap-echo under the real voices.
- **Audio = per-clip mix of every covering track. `gain_target` ≈ 0.006, and CHECK
  the intermediate.** Per-track static gain equalizes speech to `gain_target`, then
  every covering track SUMS — so the headroom math is `Σ(gain × per-track raw peak)`,
  which must stay < 1.0. Ep 5 ruled out 0.055; **Ep 8 proved 0.028 also clips** (a
  ×2.88 gain on a 0.716-peak track hit 2.06 by itself, driving `edited_raw.mov` to
  0 dBFS: 192k flat-topped samples in 1,595 clusters). Because that intermediate is
  16-bit PCM, clipping there is **destructive and permanent** — and invisible
  downstream, since `loudnorm` happily normalizes a clipped waveform to a
  perfect-looking −16 LUFS. **Always astats the intermediate before the final
  render** (`Flat factor` must be 0.000, Peak < −0.3 dBFS); a hot true peak on the
  delivered file is usually this, not the final limiter.
  Prefer a conservative `gain_target` (0.006) plus a matching `volume=<N>dB` early in
  `render.json`'s chain — that restores the level the chain was tuned for while
  keeping the sum safe, costs nothing in final loudness, and is float-domain so it
  cannot clip. Watch the printed per-track gains: if two hosts land on the SAME
  value the clamp in `remote_cutlist.py` is binding and the equalization silently
  did nothing. Idle mics duck to `idle_gain` 0.12 between their VAD spans (kills
  keyboard clatter under monologues).
- **Split-screen composites replace punch-ins/pans.** Solo full-frame by default; when
  2–3 people are simultaneously active (laughing / crosstalk / rapid trading), cut to
  side-by-side column crops: duo 640+640, trio 426+428+426 — widths must be EVEN or
  yuv420p silently rounds an odd crop down and hstack yields 1278px (720p sources crop
  natively — no scaling, stays sharp). Fixed left-to-right panel order per episode; face-center
  x per host in `face_cx`. A churn-killer pass absorbs sub-3.5 s shots. (Shorts'
  face-crop switches have their own floor, `params.face_min_shot`, default 1.0 s.)
- **VAD alone can't see a reaction — run `remote_motion.py` for the good split-screens.**
  `group_thresh` only fires on people making NOISE, so a silent laugh, a hard nod, a
  hands-in-the-air face is invisible and the cut stays a lonely solo. `remote_motion.py`
  measures per-frame visual change in a box around each host's face and reports the
  spans where they're animated *while not talking*; set `params.react_thresh` and the
  cutlist puts those reactors on screen NEXT TO the speaker. The speaker is always
  retained, so a reaction can only ever WIDEN a shot — it can never cut away from
  whoever is talking. Two things matter: (1) threshold against **each host's own
  baseline** (85th percentile of their motion during their own silence) — webcams differ
  so wildly in noise and resting fidget that one absolute number fires constantly on
  one host and never on another; (2) **sweep the pair and look at the resulting
  percentage** — Ep 8's first try (`group_thresh` 0.18 / `react_thresh` 0.35) put 56.5%
  of the show in split-screen, which defeats the purpose. Ship ~1/3: Ep 8 landed
  0.25/0.60 → 34.0% multi-person (duo 26.4% + trio 7.6%), solo still the 66% majority.
  Both the script and the `react_thresh` param are opt-in, so older episodes re-cut
  identically; the cutlist hard-errors if `react_thresh` is set but `motion.json` is
  missing, rather than silently ignoring the request.
- **Dead-air tightness is a plan param, not a constant.** The cutter drops union-silent
  runs ≥ `params.dead_air_min` (default 2.0 s), leaves `dead_air_keep` (0.7 s) of breath,
  and only splices when the net removal ≥ `dead_air_net` (1.0 s). A two-host episode
  barely produces 2 s silences (Ep 13: 9 gaps, 0.3 min), so when the ask is "cut every
  long um" go 1.4 / 0.5 / 0.8 — Ep 13 got 28 pauses, ~0.7 min. Measure the gap
  histogram first; defaults are untouched so older episodes re-cut identically.
- **Recording-gap coverage:** restarts leave per-host holes (no cam AND no mic). The
  planner refuses shots without coverage; anything said in a hole is simply LOST —
  check session.md around gaps and plan blocks so a gap never lands mid-keeper.
- **Turn-based mode (the Ep 5 endgame — prefer this for chaotic remote sessions).**
  When the raw call has heavy parallel-thread crosstalk, timeline-mixing (blocks +
  mics/mutes) needs endless whack-a-mole. Instead rebuild discussions as SEQUENCED
  TURNS: `remote_turns.py` extracts per-speaker utterance runs (own-mic VAD merged
  across <1.2s gaps, whisper text attached for curation only); a beats generator
  (see Ep 5's `gen_beats.py`) serializes them by start time into solo cam+mic beats,
  with curation as (person, m0)-keyed DROPS (mumbles/fragments/backchannels),
  MOVES (questions before answers, threads untangled), TRIMS. Overlapping speech
  plays one turn after another — crosstalk becomes impossible, and residual
  cross-track offset error stops mattering (each beat is one file, internally
  exact; offsets only affect sort order). Costs: group shots become solo,
  same-speaker joins are jump cuts, runtime grows ~10-15% (decompressed overlap).
  Anchor overlays/chapters by master time with block=None matching (skip COLD*
  teaser blocks), and bridge sub-8s PiP gaps (reordering leaves slivers).
- **Review the planned transcript BEFORE rendering** (`remote_preview.py`): parallel
  conversation threads make raw-order edits read like nonsense. Watch for meta lines
  that break an insert's illusion ("pretend we just watched it"), dangling fragments
  at block starts, and deliberation chatter. Fix with block boundaries, `mics`
  (person whitelist per block) or `mute` (force-silence one person for a master-time
  span — right when someone talks over a keeper and their line must go but the
  timeline must stay). And DON'T trust whisper line timestamps for short excerpt
  blocks: starts tile backwards over silence by 10+ s (Ep 5's cold-open teaser cut a
  SILENT window because of this) — locate the utterance with an energy scan first.
- **Per-track leveling — give it `gain_spans`.** The default estimator (median of the
  frames a crude VAD calls speech, per track) is fooled by any track that hears the other
  hosts (speaker bleed, echo-cancel residue): the median "speech" frame is the bleed, so
  that host is equalized HOT (Ep 15: Jackson +9 dB over Chris/Tyler, sources identical).
  Author `"gain_spans": {"jackson": [[m0,m1],...], ...}` — 3–4 trusted SOLO passages per
  host in master seconds — and the cutlist measures RMS at 48 kHz on the files it actually
  mixes; `gain_target` is then a plain RMS (0.028 ≈ −31 dBFS). Then VERIFY on held-out
  solo passages in edited_raw (all hosts within ~2 dB) and run the per-second clip scan
  (numpy over a 48 kHz s16 dump: zero samples at ±32767) before rendering.
- **Screen-recording PiP** (`pips` in remote_plan.json): map dashboard/screen replays
  by wall-clock anchor (`video_t = master − anchor`); verify the anchor by matching an
  on-screen value to a spoken line ("we're up $1.92"). `mode: full` for a beat, then
  `corner` — final_render.py composites from `pip.json` under the lower thirds.
  **House preference (Jackson, Ep 8): once the Perp of Fortune dashboard appears, keep
  it up for the REST of the episode**, not just during the perp segment — it's a live
  P&L ticker and the running number is a retention device. This is only safe because
  master time is monotonic across the later blocks, so the wall-clock-synced dashboard
  never rewinds or spoils the finale; check that before extending a PiP across a
  reorder. Author it as one `corner` window per block covering the whole tail —
  `remote_cut.py` merges contiguous windows and punches the by-design ~6.6 s holes
  where a lower third is up (it hides the PiP ±0.3 s around any overlay).
  **`mode: side`** (Ep 15) is for a TALL share — a phone/vertical clip inside a 1080p
  screen recording — that a 430 px corner window renders illegible: hosts shrink to
  800×450 under the logo over a blurred/dimmed copy of themselves, the `crop` scales to
  672 px tall on the right. Side windows are not hole-punched (lower thirds sit over the
  backdrop), so keep stat callouts (top-right) out of the window; the renderer re-reads
  the hosts span from edited_raw.mov as its own finite input rather than splitting the
  main stream.
- **AI/insert segments** (`insert` blocks) are conformed to house format (30 fps,
  1280×720, mono PCM pinned to frames×1600 samples) and take the same audio chain as
  speech — no separate leveling needed.

## Gotchas

- **Forced `mute` spans are hard zero (Ep 20).** Before, a muted mic only lost its talk spans
  and sat at idle gain (−18 dB), so a cut-off word ("supposedly") still played under the pause and
  Jackson heard it. `remote_cutlist.py` now emits `mute` on the audio spec and `remote_cut.py`
  gates it to zero. Size mutes from the 10 ms envelope, not whisper word times (they ran ~1 s early
  on every Ep 20 edge).
- **Whisper line timestamps lie at content edges.** Ep 20 v1 cut Jackson mid-sentence at 12:30
  and Chris mid-word at 11:31 because the out-points trusted the session.md line start. Before
  `remote_cut`, micro-whisper (`-ml 1 -sow`) every content out/in on all three tracks and read the
  envelope; whisper across the splice in `edited_raw.mov` afterwards.

- **Timeline bookkeeping = cumulative frames/FPS, never ffprobe container durations.**
  The videotoolbox clips report a duration up to one frame longer than their frame
  count; `cut_render.py` used to sum those, so overlays, wipes and chapters landed late
  (4.7 s by the end of Ep 17's 291 clips) while A/V sync was fine. The concat restamps
  PTS by frame index, so frames/FPS is the only position that exists in the output.
- **`cut_render.py` resumes by clip filename = `<src_start>-<src_end>-<shot>.mov`.** Edit the
  plan and re-run: only clips whose source range changed are re-encoded (Ep 17's three
  late cuts re-rendered 4 of 288 clips). Index-named clips would have been reused with
  the WRONG content after any boundary moved, since the resume check only counts frames.
- **End card lines auto-shrink to the frame (`graphics.py`), four lines max.** Ep 17's
  first line was 1370 px wide and clipped at both edges on the first full render.
- **Progressive A/V drift (THE big one — bit Ep 1 TWICE).** There are two
  independent causes; you must fix BOTH or the picture drifts ahead of the sound,
  worsening through the episode. Always verify by checking sync at a LATE point —
  matching total durations does NOT prove internal sync.
  1. *Per-clip frame rounding.* `-t <dur> ... -vf fps=30` rounds each clip's video
     up to a whole frame (~+33 ms) while audio is cut exact. FIX: render an EXACT
     frame count + matching sample count — `-frames:v round(dur*30)` and
     `-af aresample=48000,apad,atrim=end_sample=round(dur*30)*1600`
     (1600 = 48000/30 samples/frame), so video_len == audio_len per clip.
  2. *Concat-demuxer PTS corruption (the subtle one).* Even with perfectly
     matched clips, `ffmpeg -f concat -c copy` MANGLES video PTS at every clip
     boundary — piles of frames land on a single timestamp, others get double
     gaps (`ffprobe -show_entries packet=pts_time` reveals 0 ms and 66 ms gaps).
     The PCM audio concatenates cleanly, so video drifts. The concat *filter*
     isn't a fix either — it pads audio ~1 frame per join. RELIABLE FIX, done in
     `cut_render.py`: assemble the two tracks separately —
       • VIDEO: concat-demuxer (keeps every frame) then **re-stamp PTS by frame
         index**: `-vf setpts=N/30/TB -fps_mode passthrough` → perfectly even CFR.
       • AUDIO: **byte-concatenate raw PCM** (`-f s16le` per clip), but FIRST
         conform each clip's PCM to exactly `(that clip's video frames)*SPF`
         samples via `apad,atrim=end_sample=…`. A long clip rendered with
         `-frames:v n` can stop muxing a few samples before its `apad/atrim`
         audio reaches `n*SPF` (the muxer ends at video EOF), so its audio is a
         hair short — and EVERY later clip then plays audio-ahead-of-video
         (progressive drift, invisible at the top, only shows late: bit Ep 3 —
         the 44-min MAIN clip lost 0.21s and desynced the whole back half).
         Per-clip conform makes the sample sum == total `frames*SPF` regardless.
       • mux the clean video + raw audio.
     Verify: `ffprobe -show_entries packet=pts_time` shows ZERO gaps off 1/30,
     and `nb_read_frames*1600 == audio duration_ts` to the sample (decompose
     per clip if it's off — the deficit is usually one long clip's tail).
  The final pass also forces `-fps_mode cfr` + `aresample=async=1:first_pts=0`,
  but those only hold if the concat feeding them is already clean (cfr will
  drop/dup frames trying to conform corrupt PTS, spreading the drift around).
- **Runaway encode:** `-loop 1` image inputs NEVER signal EOF. Without a finite
  input `-t` on every looped image, `eof_action=pass` on overlays, and an output
  `-t <timeline>` cap, the final render encodes static frames forever and the MP4
  never gets its moov atom (file unplayable, high CPU, slow growth). All three
  guards are baked into `scripts/final_render.py`.
- `loudnorm=linear=true` silently under-gains when input TP is hot (it protects
  the ceiling by reducing the gain). For speech with rare hot transients, apply
  plain `volume=<gain>dB` + `alimiter` instead.
- Homebrew ffmpeg may lack `drawtext` — render ALL text as PNG overlays instead.
- whisper word-level mode (`-ml 1 -sow`): words absorb silence; never infer pauses.
- `-ss` before `-i` + re-encode is frame-accurate; with `-c copy` it is not.
- Title/teaser quote boundaries: whisper word timings tile contiguously and DON'T mark
  real pauses, so cutting on a transcript ms lands mid-word and clips the speech. Use the
  CSV only to *locate* the line, then snap each boundary to a MEASURED silence —
  `scripts/check_bounds.py` (per-track wavs + offsets.json) or, single-file,
  `silencedetect=noise=-42dB:d=0.12` on a window around it (or check edge RMS with
  `astats`) — landing the cut INSIDE the pause with ~0.2–0.4 s of breathing room before
  the first sound / after the last. Cut in the gap between sounds, never through one.
  This is the standing BOUNDARY RULE (see the fully-remote section) — it applies to
  every splice in every episode without being asked.
- Check `input_tp` from a loudnorm measure early: far-mic recordings can hide +5 dB
  clipped transients (mic bumps) — the limiter at the end of the chain catches them.
- Verify the final A/V sync by spot-checking a LATE segment, not just the start —
  drift is invisible at the top and only obvious near the end.

## Publish to YouTube

Publishing is shared with the **`clipify`** skill — use its `scripts/yt_upload.py`
(YouTube Data API v3) rather than duplicating it. The finished episode is just one
upload entry (16:9, full description from the `segment-times` sheet, **no** `#Shorts`);
any clips go in the same manifest. Default flow is **scheduled-private**: each video
uploads private with a `publishAt` time and YouTube auto-publishes it at release —
**ask the user for the release date/time (Pacific), then convert to RFC3339 UTC.**

One-time OAuth setup + the manifest format live in the clipify skill (its
`youtube-setup.md` and the "Publish to YouTube" section of its `SKILL.md`):

```bash
~/.config/clipify-youtube/.venv/bin/python <clipify-skill>/scripts/yt_upload.py manifest.json --dry-run
~/.config/clipify-youtube/.venv/bin/python <clipify-skill>/scripts/yt_upload.py manifest.json
```
