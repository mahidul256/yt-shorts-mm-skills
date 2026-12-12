---
name: meanwhile-mayank-style-mobile
description: >-
  Makes finished 9:16 (1080x1920, 30 fps) science / myth-buster explainer Reels and Shorts in the tactile
  3D-studio style of Meanwhile Mayank's new reels (the approved "Chai & Iron" look): layered sets of cut-out props,
  a beat every 2 s, a camera that never stops, props that drop and stack, split-flap counters, pinned source
  cards, big two-line Anton titles, the notebook crease and holes, tactile SFX and a dark-to-calm music switch.
  Runs 100% inside a cloud sandbox from a PHONE (Gemini app, Claude.ai, any code-execution chat): pure Python
  (Pillow + NumPy), no internet, no installs, no HyperFrames / Node / Chrome / rembg / whisper. Renders the final
  MP4 with synced voice-over, SFX and music right in the chat. Use it when the user says "Meanwhile Mayank style",
  "MM style", "like the chai video", "tactile 3D explainer reel", "science reel with props", wants a Hindi /
  Hinglish topic or voice-over turned into a reel like this, or says "start" / "continue" for this skill.
---

# Meanwhile Mayank style reels: mobile / cloud edition

Turn a topic or a voice-over into a reel that looks like a small physical science set filmed on a table: things
land, stack, light up and get pushed while the camera keeps moving and a two-line title names each phrase.
**Everything happens in this chat's code sandbox**, and the user downloads the finished MP4 on their phone.

## 0. Ground rules for this environment (read first)

- **Never install anything** (`pip`, `npm`, `apt`, downloads). The sandbox has no internet. Everything needed is in
  this skill: `scripts/` (Python), `assets/` (fonts, grain, SFX, the image library). If something is missing, say
  what and continue with what works.
- **Find the skill folder** once: the folder that holds this `SKILL.md` (if the user uploaded a zip, unzip it first,
  e.g. `python3 -c "import zipfile; zipfile.ZipFile('x.zip').extractall('.')"`). Run every command from there;
  `scripts/...` paths below are relative to it.
- **Time limits:** some sandboxes stop a command after ~30 s or a few minutes. Long renders use `--budget 25` and
  are **re-run with the same command** until they print `DONE` (finished parts are kept). Say this to the user
  in one line so they aren't surprised by several steps.
- **Python-only code tools** (no shell): run every script as
  `import subprocess, sys; subprocess.run([sys.executable, "reel.py", "--snap"], cwd=reel_dir)` (`sys.executable` is
  the Python that has NumPy). Read the printed output after each run.
- - **Beginner-friendly:** the user is on a phone. One short message at a time, plain words, tell them exactly what
  to upload or reply. Never ask them to run commands.
- **Files the user sends** (voice-over, images, music) arrive as uploads: copy them into the reel folder.
  **Files you send back:** the stills sheet (`out/snaps/_sheet.jpg`), the preview / final MP4.

## 1. `start` and `continue`

**`start`** (or any first request for a reel in this style):
1. **Cloud check:** `python3 scripts/check_cloud_env.py`. It prints what is available, which video writer will be
   used and how long a render takes. Say in one line: READY + the writer (and, if it says "WAV only", that a voice
   recording must be sent as WAV).
2. **Ask all the start questions in ONE message**: copy the message in `references/start_questions.md`. Wait.
   Use defaults for what they skip and say so.
3. **Restate the plan** in 3–4 lines, create the reel folder: `python3 scripts/new_reel.py mm_reels/<name>_v1 <seconds>`,
   and write the answers into its `PROGRESS.md`.
4. **Branch on what they have** (`references/start_questions.md`, "After the answers"): topic only → write the
   script (`references/script_writing.md`), get an OK, ask them to record it; a script → check it, ask them to
   record it; a voice-over → go to Workflow step 2.
5. Follow **§4 Workflow**. After every step, tick it in `PROGRESS.md` and write what you wait for.

**`continue`**: ask them to upload the reel folder (zip) if this is a new chat (and the skill zip again), unzip both,
read `PROGRESS.md`, re-run the cloud check silently (a `reel.py` finds the skill by itself when it is unzipped in
the same working folder; otherwise set the `MM_SKILL` environment variable to the skill folder), say in two lines where it stands, and carry on from the first unticked step.

**What is in this skill**

| Path | What it is | When to open it |
|---|---|---|
| `scripts/mm_engine.py` | The renderer: GSAP-style timeline, scenes, camera helpers (`breathe`, `smooth_push`, `frame_shift`, `glide_in/out`, `bg_shift`), props, counters, cards, Bangla-safe titles, overlap check, CLI | Read its top docstring once; the helpers are listed in §5 |
| `scripts/mm_audio.py` | Audio mixer: 18 tactile SFX (`lock`, `room_tone`, etc.), repeat SFX variation, voice-aware SFX ducking, dark → calm music bed, −14 LUFS mastering | Sound & mixing |
| `scripts/asset_variety.py` | Anti-repetition asset selector & `assets/usage_history.json` logger across `assets/library/` and `assets/{backgrounds,props}` | Before every beat sheet / build |
| `templates/bangla_starter/reel.py` | Clean 10 s Bangla starter with MagnatesMedia/Saqlin camera flow, `pick_bg`, and zero-overlap checks (copied by `new_reel.py`) | Start of every Bangla reel |
| `templates/starter/reel.py` | A clean 10 s English starter reel with every helper used once | English reel reference |
| `examples/chai_v4/reel.py` | The approved 39.5 s V4 chai demo, ported 1:1 (14 sets, 17 titles, 57 SFX) | Before building: copy moves from it |
| `templates/*_TEMPLATE.md` | Script, beat sheet, image prompts, progress checklist | Workflow steps 1–4 |
| `references/start_questions.md` | The one message of start questions | `start` |
| `references/script_writing.md` | Length → words, the 6 steps, the ★ Fix line | Topic only |
| `references/motion_vocabulary.md` | Every camera move, prop move and counter, with engine calls | Beat sheet + build |
| `references/camera_to_explain.md` | Which camera move explains which line; `look` `follow` `drift` `shake` `rack` `depth` | Beat sheet Camera column |
| `references/titles_overlay_worlds.md` | Title sizes / colours / entrance, notebook overlay, worlds | Titles |
| `references/sound_and_music.md` | SFX, levels, the dark → calm music switch | Sound |
| `references/mistakes_and_layout.md` | The user's 5 V4 review notes + every mistake already made once | **Before building and before showing** |
| `references/reference_reels.md`, `style_analysis.md`, `reference_gaps.md` | Why the style looks like it does | When you need an idea |
| `assets/library/` | 9 plates + 21 cut-out props already made, `CATALOG.md`, preview sheets | Before asking for any image |
| `assets/` | Anton + Noto Serif (OFL), grain, 8 code-made SFX (WAV) | Used automatically |

---

## 1b. The three rules (why the first attempt failed and V4 passed)

1. **A scene is layers, never one image.** A *plate* (empty background, nothing in the top 30%), *props* (each
   object alone, cut out) and *states* (the same prop with one thing changed: open / closed padlock, plain / red
   map). Moving separate layers is what makes it feel physical.
2. **Something in the picture changes every 2 seconds or less.** A prop lands, a state swaps, a hand acts, a
   fill spreads, a counter rolls, the camera reframes. A slow zoom alone is not a beat.
3. **Single Continuous Canvas & Living Camera (MagnatesMedia + Saqlin Khan style).** Do NOT jump-cut across
   unrelated rooms/backgrounds between every line! By default, build **one continuous wide/tall studio canvas**
   (`S = R.canvas(plate, width=3240, height=2400)` — seamless mirror-tiled or bespoke overscan plate) and physically
   pan/zoom the camera across zones on that same surface (`pan_right`, `pan_left`, `pan_up`, `pan_down`, `pan_to`,
   `smooth_push`, `pull_out`, `frame_shift` with `cubic.inOut`/`sine.inOut` easing). Only change worlds (`glide_in`,
   `whip_in`, `zoom_through_out`) when the story genuinely moves to a new physical location (e.g. inside the body).
   Always keep `breathe(S, 0, END)` or `parallax_drift()` running on `S.drift_cam` so the camera never freezes.
   As the camera pans to a new zone, pop in its relevant objects, counters (`roll`), and sourced cards (`pop_in`,
   `slide_in`, `reveal_seq`) one by one.
4. **ZERO-REUSE Backgrounds & Theme Match (STRICT) + Never ship placeholder text.**
   - **Never reuse any background or template** from an earlier reel or repeat a background within the same reel. Every scene's background MUST be 100% fresh, unique, and **thematically matched to what the narrator is speaking** in that moment (e.g., calm/uplifting plate for the fix/ending, tense/dark plate for the problem).
   - If more backgrounds are needed, **always ask the user** with exact 9:16 image prompts (the user generates unlimited fresh backgrounds). Do not fall back to old library plates without explicit permission.
   - **User-Supplied SFX & BGM Checklist:** Before rendering, always tell the user what kind of extra SFX and 2-part BGM (problem + fix) are needed (without prescribing specific website names). When the user supplies multiple downloaded audio files, automatically select only the best-fitting ones, **trim/cut ONLY the exact needed segment** (discarding the rest), and skip anything that doesn't fit.
   - Never leave placeholder strings (`"এখানে আসল..."`, `"SOURCE · YEAR"`, `"Journal / Report Name"`, `"TODO"`) in any title, card, pill, or label (`--check --strict` blocks them, and also checks **screen-edge clipping**).

**Motion gate:** the final render must PASS `scripts/qc_motion.py` (median picture motion per 2 s ≥ 6.0 with the
title zone ignored, ≤ 5% still windows; runs automatically after a full render). 11 of 12 reference reels pass
(9.2–12.8); the HyperFrames V4 scored 7.72, this engine's V4 port 8.34; the failed slideshow 1.73. The gate catches
a slideshow, it doesn't prove the style: rules 1–3 and the review still apply. Never add noise to pass it.

## 2. Pacing

| | Reference (per 40 s) | Rule |
|---|---|---|
| New set or camera framing | 12–13 | one every ~3 s |
| Title pairs | 9–15 | one pair per spoken phrase |
| Longest time with no picture change | ~1.5 s | ≤ 2 s (`reel.py --check` measures it) |
| Hook | 3 setups with an action in the first 4 s | 3 actions before the question title lands |

Clear the title (0.12 s fade) just before a transition; the next Line 1 comes 0.1–0.3 s after the new shot settles.

## 3. The look in one screen (details: `references/titles_overlay_worlds.md`)

- **Titles:** Anton, top-left at x = 97 px, cap top y ≈ 280 px. Line 1 = 92 px warm cream. Line 2 = 140 px,
  vertical gradient + same-hue glow: `pink` (danger / big number), `peach` (story / time / place), `gold`
  (question / fact), `cyan` (science), `violet` (brain / calm), `lime` (the fix). Line 2 rises from a mask,
  blurred → sharp, on the stressed word. 2–4 words per line, Hinglish fine, never subtitles. Each line fits in
  80% of the width (checked on every `title()`; only Line 2 shrinks).
- **Notebook overlay on every frame** (automatic): strong top vignette, soft fold crease at x = 62.5%, 7 punched
  holes at x = 4%, 7% grain.
- **Worlds:** mustard notebook paper (`ruled=True`), walnut desk, jewel-tone biology (emerald, burgundy, indigo,
  teal), story sets; real people only from behind, from above or hands only.
- **Numbers are objects:** a split-flap counter plate (`counter` + `roll`); a fact gets a pinned cream evidence
  card with real serif text and its real source (`source_card`).

---

## 4. Workflow

1. **Reel folder** (done by `start`): `python3 scripts/new_reel.py mm_reels/<name>_v1 <seconds>` → `reel.py`, the
   4 planning files, `assets/img`, `assets/audio`, `assets/images_in`, `out/`. Each attempt is a new `_vN`.
2. **Voice first.** Copy the user's upload to `<reel>/assets/audio/voiceover.<ext>`.
   - **Listen to it yourself** (you can hear uploaded audio): write the words, phrase by phrase, into the beat sheet.
   - **Exact times:** `python3 scripts/align_voice.py <reel>/assets/audio/voiceover.wav --phrases "phrase 1|phrase 2|…"`
     prints the pauses (= beat boundaries) and fits your phrases onto the speech (start / end each). `--snap
     2.8,4.9` moves rough beat times onto the nearest pause. Use these times, not guesses.
   - mp3 / m4a need ffmpeg or PyAV (the cloud check says). If neither exists, ask for a WAV ("Voice recorder app →
     share as WAV", or any converter on the phone).
3. **Beat sheet before any image** (`BEAT_SHEET.md`, one row per beat): time, spoken words, title L1 / L2 and
   colour, set, what moves (`references/motion_vocabulary.md`), camera (`move → target (on "word")`,
   `references/camera_to_explain.md`), SFX, and the rest box (x, y, width) of every object that comes to rest.
   Tick its checklist (≤ 2 s gaps, a framing every ~3 s, 3-action hook, titles fit, no rest boxes crossing, every
   number sourced) and **mark the music switch row** (the first "fix" line). **Show it and wait for an OK.**
4. **Images: variety & library first.** Run `python3 scripts/asset_variety.py suggest --plates 6` (and `--prop <concept>`)
   and look at `assets/library/_preview_props.jpg` / `_preview_plates.jpg`, `CATALOG.md`, plus any custom variants in
   `assets/backgrounds/` and `assets/props/`; prioritize least-used / non-recent variants so consecutive reels never
   look repetitive (`S.prop("...", …)` and `R.scene("...")` resolve both folders automatically). Write a prompt per
   missing plate / prop / state / hand in `IMAGES_NEEDED.md` (rules at its top;
   `examples/chai_v4/IMAGES_NEEDED.md` has 23 that worked). The user makes them in a free tool (Gemini / ChatGPT
   image) on the phone and uploads them with the exact file names into the chat → `<reel>/assets/images_in/`.
   If they can't make images, build from the library and code-drawn things only. Never spend credits. Then:
   - plates: `python3 scripts/prep_plate.py --all <reel>/assets/images_in <reel>/assets/img` (1080x1920, or an
     overscan size for travel: `prep_plate.py IN OUT 2160 1920`);
   - props (generated on flat grey): `python3 scripts/cutout.py IN <reel>/assets/img/P1_x.png --check`.
     **Look at every `_check.png`** (dark + yellow halves) for halos and holes. Enclosed background pockets (rings,
     loops, handles) → `--holes`; a soft cast shadow left on a colourful object → `--drop-shadow` (never on grey
     steel); pale object on pale grey → lower `--tol` (e.g. 16). If OpenCV exists, `--grabcut` refines edges.
   - states: check that A and B line up (stack them in a still); if not, shift one with `x`/`y` on the node.
5. **Build `reel.py`** from the beat sheet with the helpers in §5 and moves copied from `examples/chai_v4/reel.py`.
   Layer order inside a scene = the order you add them: plate → back props → contact shadows (`contact=True`) →
   front props → hands → particles. Above all scenes: the traveller layer (`R.traveller()`), then the vignette,
   titles and notebook overlay (automatic). Reread `references/mistakes_and_layout.md` first.
   Sound in the same file: `R.voice(...)`, one `R.sfx(...)` per physical event, `R.music(...)` with the switch.
6. **Check without a full render:**
   - `python3 reel.py --check --strict` → every title fits & has valid glyphs, longest gap without a new move ≤ 2 s,
     and **zero resting layer overlaps or title-zone collisions**.
   - `python3 reel.py --snap` → a still at the end of every beat + one contact sheet `out/snaps/_sheet.jpg`.
     **Look at it** (and the single stills when in doubt) for overlaps, peeking props, early dots, black plate
     edges, unreadable Bangla titles. Go through `references/mistakes_and_layout.md` item by item. Fix, snap again
     (`--at 12.4 13.1` for single moments: seconds, not minutes).
7. **Show the user:** send `_sheet.jpg` (and, if they want to see motion, `python3 reel.py --preview` → a 540x960
   MP4). Take notes as "at 0:12, …", fix them in code, re-snap. **Render full size only when they say so.**
8. **Final render:** `python3 reel.py` (add `--budget 25` on a sandbox with a short command limit and repeat the
   same command until `DONE`). It writes `out/<name>.mp4` (1080x1920, 30 fps, H.264 yuv420p, AAC, faststart,
   −14 LUFS), then runs the motion gate: it must PASS. Send the MP4 to the user to download and post. A second
   version: `--out out/<name>_v2.mp4`.

**Writers** (picked automatically, `check_cloud_env.py` says which): ffmpeg (PATH or the imageio-ffmpeg binary) →
PyAV → OpenCV (video only: the sound comes as a separate WAV; tell the user) → pure-Python Motion-JPEG AVI with
sound (big file; plays in VLC / most Android players, not iOS Photos: tell the user).

## 5. The engine API in one screen (`scripts/mm_engine.py`)

```python
R = Reel(39.5); tl = R.tl            # seconds; tl = the GSAP-style timeline
S = R.canvas("walnut_desk_top.jpg", width=3240, height=2400)  # Single continuous wide/tall studio canvas for panning
# Or: S = R.scene("mustard_paper.jpg", ruled=True)           # standard 1080x1920 set; S.cam = its camera
p = S.prop("thali_top.png", left, top, width, contact=True, shadow="pw"|"soft"|None)
S.bg(path) · S.image(path, l, t, w, clip=0, clip_at=(.42,.40)) · S.group(l, t, w, h, shadow="pw") (children inside)
S.stroke("M 285 1060 C 300 800, 560 640, 696 786", width=18, color="#E3243B", draw=0, filters=[("shadow",0,4,4,"#000",.35)])
S.shape("poly", pts, "#E3243B", transform=(x, y, angle)) · S.shape("ellipse", (cx, cy, rx, ry), fill)
S.blob(l, t, w, h, [(0, "rgba(255,170,60,.75)"), (1, "rgba(255,140,40,0)")]) · S.bubble · S.pill · S.dashed · S.label
c = S.counter(l, t, "##", "%")     ; roll(c, 57, t)    # split-flap plate, digits roll with blur
source_card(S, l, t, "NFHS-5 · 2019–21", "exact quote", "publisher", t)
S.pie(cx, cy, r, color) (time wedge: sweep 0→1) · S.line(x1, y1, x2, y2, w, color, pivot=…) (clock hands: rot)
tl.to(p, t, dur, "power3.out", x=0, rot=0) · tl.fromTo(p, t, dict(y=900), dur, ease, y=0) · tl.set(p, t, opacity=1)
tl.keyframes(p, t, [dict(x=…, y=…, dur=.3, ease="power2.in"), …]) · yoyo=True, repeat=1 · x="+=40"
show(S, t0, t1) · whip_in/whip_out(S, t) · tilt_in(S, t, -1920)/tilt_out(S, t, 1920) · drop(p, t, rot)
draw(stroke, t, dur) · title("L1", "L2", "gold", t_in, t_l2, t_out, size2=None, backdrop=False)
pop_in(node, t) · slide_in(node, t) · reveal_seq(nodes, t_start, stagger=0.18)
pan_to(S, t, x, y, s, dur) · pan_right/pan_left(S, t, dx) · pan_down/pan_up(S, t, dy)
use_bangla_fonts("Goutomi-Unicode.ttf", "Kalpana-Unicode.ttf") · pick_bg(n) · pick_prop("phone")
breathe(S, t0, t1) · parallax_drift(S, t0, t1) · smooth_push(S, t, x, y, s, dur) · pull_out(S, t, x, y, s, dur)
frame_shift(S, t, x, y, s, dur) · glide_in/glide_out(S, t) · zoom_in_cut/zoom_through_out(S, t) · bg_shift(old, new, t)
drift(S, t0, t1, x, y) · look(S, t, x, y, s, dur, ease) · follow(S, t, [(x,y),…], s, dur) · shake(S, t, px, dur)
rack(node_or_scene, t, px) · depth(S, t, dx, dy, dur) (node.depth = 0.6–1.3) · particles(S, t0, t1, n)
R.voice("assets/audio/voiceover.wav") · R.sfx("whoosh", t, vol, dur) · R.music(procedural=True, switch=29.0, room_tone=0.012)
R.run()      # CLI: --check --strict --snap --at T.. --preview --budget S --out FILE --hq --jobs N --log-usage
```
Eases: `none`, `power1-4.in/out/inOut`, `sine`, `expo`, `circ`, `back.out(3)`, `elastic`, `bounce`. Randomness:
`rnd()` (seeded). Props: `x y rot scale sx sy xp yp opacity blur gray bright`. Scene: `opacity x y blur mblur
vblur`; camera `S.cam`: `scale x y ox oy`. Coordinates are always the 1080x1920 design space.

## 6. Facts and honesty

- Put a source card only on a number you can source, and quote the source exactly (V4: NFHS-5, "57.0% of women
  aged 15–49 in India are anaemic"). A number from the user's script with no study gets no card. The sandbox has
  no internet: if you can't verify a number, say so and ask the user for the source.
- Some reference hook shots are real footage. Build them as layered cut-out actions and tell the user it is not 1:1.
- The style is studied from another creator. Build original sets and words; never use their footage, images,
  titles or voice, and never present a reel as theirs.
- The voice is the user's own recording. Never make it with AI or clone a voice.

## 7. Limits on a cloud sandbox (tell the user when they matter)

- No internet: no stock footage, web fonts, model downloads or fact look-ups; images come from the library or the
  user's uploads.
- mp3 / m4a voice and music need ffmpeg or PyAV in the sandbox; otherwise WAV only.
- Without ffmpeg and PyAV there is no H.264 MP4 with sound: OpenCV gives a silent MP4 + WAV, or the engine writes
  an AVI with sound.
- Speed: about 0.06–0.3 s per frame per CPU (a 40 s reel = 1200 frames: 1–6 min). Short command limits → `--budget`.
- Text in titles is Latin script (Anton) by default; Bangla titles use the bundled `NotoSansBengali` fonts in `assets/fonts/`.

## 8. Bangla, Contrast & Asset Variety Rules

- **Termux / Linux dependencies:** When cloning this skill to a new Termux/AntiGem environment, ensure `python`, `python-pillow`, `python-numpy`, and `ffmpeg` are installed (`pkg install python python-pillow python-numpy ffmpeg`) for 1080x1920 H.264/AAC rendering and `raqm` complex-script shaping.
- **Bangla title shaping & contrast:** Use `use_bangla_fonts(...)` (`NotoSansBengali-Bold.ttf` / `NotoSansBengali-Regular.ttf`, or `Goutomi-Unicode.ttf` / `Kalpana-Unicode.ttf` for pure-Bangla text). `mm_engine.py` shapes non-ASCII strings in one call via `raqm`, auto-expands Line 2 mask bounds so Bangla matras (`ি`, `ী`, `ু`, `ূ`, `ঁ`) never clip, falls back to `Anton`/`NotoSansBengali` on ASCII numbers in `Counter`/`Card`, and strengthens contrast under-shadows (pass `backdrop=True` in `title(...)` on ultra-bright backgrounds).
- **Audio sync & balance:** Always listen to uploaded voiceovers directly and map every spoken phrase to `scripts/align_voice.py` pause timestamps. `mm_audio.py` supports 18 SFX (`lock`, `room_tone`, etc.) + custom `assets/sfx/` files, applies voice-aware SFX ducking so voiceover always stays crystal clear, and varies repeated SFX naturally.
- **1-hour clock scenes:** Use `brass_clock_no_hands.png` inside a `group(x, y, 760, 760*944/903, scale=...)` with `CSVG=(0, 0, 760, 799, 0, 0, 760, 799)` and real `line()` hands (`hourH` 30->60, `minH` 0->360) instead of a pie wedge.
- **Usage tracking:** Full renders automatically record used backgrounds & props into `assets/usage_history.json` (or run `python3 scripts/asset_variety.py log <reel_dir>`).
