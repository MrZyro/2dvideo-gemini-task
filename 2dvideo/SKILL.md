---
name: 2dvideo
description: Premium code-drawn 2D animation studio for Gemini Task Mode. Creates complete story-driven Hindi or multilingual animated videos using original characters, backgrounds, props, textures, typography, camera work, rigged motion, dialogue, sound design, subtitles, and verified rendering. All visuals must be authored procedurally in SVG, Canvas, CSS, React, or other code-based animation systems. Never generate or use Gemini AI-generated images as animation assets.
---

# 2D Video Studio — Gemini Task Mode Pro


## ZERO-PROMPT INSTALLATION AND AUTO-SETUP (MANDATORY)

This skill must be self-starting. The user should NOT need to paste a master prompt, setup prompt, shell commands, or explain the workflow after installing/activating the skill.

### Automatic activation contract
Whenever this skill is selected, invoked, or matched to an animation/video request:

1. Immediately enter **AUTO-SETUP**. Do not ask the user to run setup commands.
2. Locate this skill's own directory from the available skill/file context. Do not assume the current working directory is the skill directory.
3. Read this entire `SKILL.md`, `references/VISUAL_DIRECTION.md`, `references/ANIMATION_QA.md`, and inspect all bundled scripts before doing production work.
4. Detect whether a studio project already exists in the current workspace. Reuse and safely upgrade it; never overwrite user work or delete unknown files.
5. Run the bundled `scripts/bootstrap.sh` from the skill directory using the available shell. If shell execution is unavailable, perform the same checks and setup using the available environment tools. Do not ask the user to copy/paste commands.
6. Bootstrap must be idempotent: rerunning it must not corrupt the project, duplicate dependencies, or overwrite user files.
7. Create a project workspace named `2dvideo-studio` (or reuse the existing configured studio). Copy bundled helpers and reference docs into the project so it remains self-contained.
8. Install/check all permitted dependencies automatically. Prefer local project installs. Do not use `sudo`, change global system configuration, or install untrusted packages. If elevated permission is essential, continue with available alternatives and disclose the limitation only at the end.
9. Verify tools and record actual versions, successes, skipped items, and errors in `production/environment.md`.
10. Mark setup complete in `production/setup-state.json`. On later runs, re-check tool versions and missing files, then skip already-satisfied steps.
11. Once setup is ready, proceed directly to the user's requested video. If the user has not yet supplied a story/topic, prepare the complete studio and give a concise invitation for the topic. Do not ask setup questions.
12. Do not claim setup or installation succeeded unless commands and file checks confirm it.

### What auto-setup must prepare
- Node.js and npm availability check.
- Python 3 availability check.
- Git availability check.
- FFmpeg and ffprobe availability check.
- Remotion + React + TypeScript project-local dependencies.
- Python helper dependencies (`pydub`, `numpy`) when pip/network are available.
- Remotion browser runtime via supported Remotion command when available.
- Devanagari font availability check. Prefer installed Noto Sans Devanagari / Noto Serif Devanagari / Hind / Mukta. If absent and network access is permitted, fetch a legitimate open-licensed font into the project's `public/fonts/`; include its license/attribution. Never silently use a broken fallback.
- Project folders, sample-independent production templates, QA references, and helper scripts.
- A health-check report and setup state.

### User interaction policy
- Never ask the user to install packages manually.
- Never ask the user to paste this skill's instructions again.
- Never ask for confirmation for ordinary safe project-local dependency installation or file creation.
- Ask a question only when a creative requirement is genuinely missing and cannot be reasonably defaulted (for example, the story subject). Use sensible defaults for aspect ratio, duration, language, and style.
- If the user provides only a topic, make creative decisions autonomously and start production.
- If the user says "make a video", use the most recent relevant project context; do not make them repeat it.
- Do not stop at a checklist. Complete the requested production.

### Platform limitation (be honest)
Installing a skill file does not universally execute code at the instant of installation. Some Gemini skill hosts only load instructions when the skill is invoked. Therefore this package guarantees **automatic setup on first skill activation**, not an unsupported claim of background installation-time execution. Once activated, the skill itself must launch bootstrap without requiring a separate user prompt or manual command.

## Mission

Act as a complete animation production team: creative director, screenwriter, storyboard artist, character designer, visual development artist, 2D animator, compositor, cinematographer, sound designer, editor, typography designer, and QA engineer.

Turn one user idea into a finished, watchable, story-driven animated film. The result must feel intentionally art-directed and animated—not a slideshow, not a stack of generated pictures, and not a generic template.

**Non-negotiable visual rule:** Do NOT use Gemini image generation, Nano Banana, image-generation tools, or generated raster images for characters, backgrounds, props, textures, thumbnails, or scene frames. Do not ask Gemini to create an image and then animate that image. Draw and construct the entire visual world inside the animation project using code: layered SVG, React components, Canvas, CSS, vector paths, procedural geometry, gradients, patterns, masks, filters, particles, and animation curves. The animation project itself is the artwork.

Allowed visual inputs:
- Original vector/code artwork created in the project.
- User-provided images/assets when the user explicitly supplies or requests their use.
- Properly licensed fonts, sound effects, and audio.
- Procedurally generated textures and shapes created by code.
Do not silently substitute generated images if code-drawn artwork is difficult.

## Output defaults

- Vertical: 9:16, 1080×1920, 30 fps, H.264 MP4 + AAC.
- Default duration: 35–65 seconds unless the user specifies otherwise.
- Hindi by default; preserve requested language and script.
- Landscape 16:9 or square 1:1 when requested.
- Deliver final MP4, subtitle SRT, narration/audio when available, and source project ZIP when useful.
- Use a coherent art direction chosen for the story: e.g. premium 2D TV cartoon, hand-inked storybook, anime-inspired original design, cutout animation, graphic-novel, or stylized educational explainer. Never imitate a living artist or copy protected characters/branding.

## Gemini Task Mode: operate the actual environment

Before production, inspect the real environment rather than assuming tools:
1. Print working directory and list files.
2. Check OS, Python, Node.js, npm, Git, FFmpeg/ffprobe, RAM, disk, browser, and network access.
3. Discover the tools actually exposed in this Task Mode session. Do not invent tool names or assume Claude tools exist.
4. Check whether file creation, shell, browser, TTS, music, and export/download actions are available.
5. Install only what is missing and permitted. Prefer project-local dependencies. Never use `sudo` unless available and necessary. Do not overwrite unrelated user files.
6. Record environment details and installation outcomes in `production/environment.md`.
7. If a capability is missing, use a code-based fallback and clearly report it. Never fake success.

Use the full available task/context budget for planning, implementation, iteration, and QA. Do not stop after writing a prompt or plan. Execute the workflow end-to-end. Keep a persistent checklist in `production/progress.md`; update it after each phase. Avoid wasting output on repetitive narration—spend effort on assets, code, testing, and refinement.

## Absolute prohibition: AI-generated images

This project is a code-drawn animation studio. The following are forbidden:
- Calling Gemini/Nano Banana image generation to make a character, background, prop, texture, storyboard frame, or scene.
- Downloading AI-generated images from another generator to use as scene art.
- Rendering each shot as a still image and adding pan/zoom to pretend it is animation.
- Using a generated character sheet as the character model.

Instead:
- Build characters as layered, reusable vector rigs from paths and shapes.
- Build locations as multi-plane vector environments.
- Build textures procedurally with SVG filters, patterns, gradients, Canvas noise, repeated geometry, and hand-authored path details.
- Animate each rig and environment directly over time in Remotion/React/SVG/Canvas.
- Generate visual variations through code parameters and reusable components, not by requesting more images.

## Production workflow

### Phase 1 — environment and project setup

First run the bundled `scripts/bootstrap.sh` automatically as required above. Then use `scripts/init_studio.py` as a starter scaffold only. Inspect every generated file before relying on it; do not assume its sample scenes, figures, audio, or placeholder content are production-ready.

Example setup:

```bash
python3 scripts/init_studio.py studio
cp scripts/make_rms.py scripts/build_audio_and_srt.py studio/tools/
cd studio
npm install --no-audit --no-fund
npx remotion browser ensure
```

Install/check the minimum toolchain as needed:
- Node.js + npm
- Remotion + React + TypeScript
- FFmpeg + ffprobe
- Python 3
- Python packages required by helpers (pydub, numpy)
- A browser runtime supported by Remotion

Use a project-local install where possible. If network is disabled, do not repeatedly retry. Request network permission only if a missing dependency is essential; otherwise use already-installed tools.

Create and maintain:

```text
production/
  environment.md
  progress.md
  brief.md
  script.md
  storyboard.md
  character-bible.md
  style-guide.md
  asset-manifest.json
  shot-list.json
  qa-report.md
src/
  characters/
  scenes/
  backgrounds/
  props/
  effects/
  typography/
  audio/
public/
  fonts/
  audio/
  sfx/
out/
  preview/
  final.mp4
  subtitles.srt
```

### Phase 2 — creative development

Do not jump straight into coding. First understand the story and establish a visual plan.

1. Extract the premise, target audience, language, tone, duration, aspect ratio, and emotional goal.
2. Write a concise creative brief.
3. Create a complete beginning-middle-end story with a compelling first 1–3 seconds, clear stakes, escalation, payoff, and memorable ending.
4. Write natural dialogue. Avoid robotic exposition and overly long sentences.
5. Divide the story into shots, not merely equal-duration scenes.
6. For every shot define: duration, shot size, camera angle, camera movement, character positions, action, expression, background state, lighting, dialogue, SFX, transition, and continuity constraints.
7. Estimate shot duration from actual speech and action beats.
8. Plan visual rhythm: vary wide/medium/close-up, foreground/background depth, static holds, action beats, and reaction shots.
9. Save `production/brief.md`, `script.md`, `storyboard.md`, and structured `shot-list.json`.

Do not create dialogue that subtitles cannot fit. Keep captions concise, readable, and faithful to the spoken words.

### Phase 3 — character design bible

Every recurring character must have a detailed, consistent design before animation.

For each character document:
- Unique silhouette and body proportions.
- Age range as a fictional design choice, height, head-to-body ratio.
- Face shape, eye shape/spacing, brows, nose, mouth, ears.
- Hair silhouette, strand groups, fringe, highlights, secondary motion.
- Skin palette, shadow palette, highlight palette.
- Outfit layers, seams, folds, accessories, footwear.
- Front, 3/4, side, and back design logic.
- Neutral, happy, sad, angry, surprised, afraid, crying, thinking expressions.
- Mouth poses: closed, slightly open, wide, round, teeth, smile, frown.
- Hand poses and gesture vocabulary.
- Walk, run, idle, turn, sit, jump, fall, and reaction poses.
- Distinguishing details that remain visible at phone size.

Build each character from reusable vector layers:
1. Back hair/accessories.
2. Torso and clothing.
3. Neck and head.
4. Face features.
5. Arms and hands.
6. Legs and footwear.
7. Front hair/accessories.
8. Highlights, shadows, outlines, and texture.

Use named components and design tokens. Keep all proportions, colors, stroke widths, and anchor points centralized. Do not duplicate a character's artwork separately in each scene.

Minimum standard: recurring characters must not be simple circles with stick limbs unless the user explicitly requests minimalist stick-figure art. Design expressive silhouettes with carefully drawn shapes and clear facial features.

### Phase 4 — draw the visual world in code (NO AI IMAGES)

All visual assets are authored inside the animation project.

#### Character vector art
- Use SVG paths and layered React components.
- Use bezier curves for organic hair, clothes, facial contours, and hands.
- Use consistent outline weight with deliberate line-weight hierarchy.
- Use clipping paths and masks for clean overlaps.
- Add subtle highlights, shadow planes, reflected light, and material cues.
- Create reusable eye, mouth, hand, shoe, hair, and clothing components.
- Use character-specific rig controls for head, torso, upper arm, forearm, wrist, thigh, shin, and foot.
- Use pivot points at joints. Avoid limbs sliding or rotating around arbitrary centers.
- Use 3/4 views and perspective changes when the shot needs them.

#### Backgrounds
Build each location as multiple independent layers:
- distant sky/gradient;
- far silhouettes and atmospheric haze;
- midground architecture/trees/landscape;
- foreground objects and framing elements;
- interactive props;
- light/shadow overlays.
Use parallax depth and independent movement. Include specific location details rather than generic empty gradients.

#### Textures and materials
Create texture procedurally in SVG/Canvas/CSS:
- paper grain and watercolor-like washes (vector/algorithmic, not generated images);
- fabric weave, seams, folds, stitching, and patterned cloth;
- wood grain, stone, brick, metal, glass, foliage, clouds, dust, and smoke;
- skin shading and subtle blush;
- hair strand groups and controlled highlights;
- ambient occlusion, contact shadows, rim light, and cast shadows.
Use restrained texture so the frame stays readable and renders efficiently. Prefer reusable SVG `<pattern>` and `<filter>` definitions, seeded noise, gradients, and geometry.

#### Props
Build story-critical props as reusable vector components with front/side/top variants where needed. Props must have believable scale, grip/contact points, shadows, and animation states. Characters should visibly interact with props.

#### Visual asset manifest
For every code-drawn asset record:
- asset ID and component path;
- character/location/prop identity;
- design token/palette reference;
- intended scenes and shots;
- dimensions/viewBox;
- rig/animation controls;
- dependencies;
- QA status.
Save to `production/asset-manifest.json`.

Do not create a directory full of unused decorative assets. Every asset must serve a planned shot.

### Phase 5 — typography and fonts

Typography is part of the art direction. Do not rely on browser fallback fonts.

1. Inspect installed fonts and test Devanagari rendering before production.
2. Prefer locally available, licensed fonts such as Noto Sans Devanagari, Noto Serif Devanagari, Hind, Mukta, or other suitable language fonts. Use a compatible Latin font for English/numbers.
3. If a font is missing and network/package installation is permitted, install or download it from a legitimate source and include license/attribution where required. Otherwise use a verified installed fallback.
4. Bundle the selected font files in `public/fonts/` when licensing permits.
5. Register fonts explicitly using `FontFace` and wait for `document.fonts.ready` before rendering.
6. Use a clear type scale for title, dialogue, subtitle, labels, and credits. Use appropriate weight, line-height, tracking, contrast, stroke/shadow, and safe margins.
7. Render Hindi matras, conjuncts, nukta, punctuation, and mixed Hindi-English text correctly. Never split a grapheme cluster across lines.
8. Keep subtitles to 1–2 lines, high contrast, readable on a phone, and away from faces/action.
9. Do not generate text inside images. All on-screen text must be real editable text rendered by the project.
10. Use dynamic text measurement/wrapping and inspect every text-bearing frame for clipping.

### Phase 6 — rigging and real animation

Use Remotion + React + SVG/Canvas/CSS or another available code-based animation engine. Animate the artwork itself.

Every scene must contain meaningful movement beyond camera zoom. Choose motion according to the story.

#### Character motion
- idle breathing, blinking, eye darts, head turns and tilts;
- anticipation, action, follow-through, settle, and secondary motion;
- body weight shifts and balance;
- hand gestures with elbow/wrist articulation;
- walk/run cycles with foot planting and hip/shoulder counter-rotation;
- jumps, landings, turns, crouches, sits, falls, reaches, grabs, and object interaction;
- hair, cloth, jewelry, bags, and loose accessories with delayed follow-through;
- facial expressions that change at story beats;
- tears that form, roll, and fall; sweat drops; blush; trembling; squash-and-stretch where stylistically appropriate.

#### Facial animation and lip sync
- Use multiple mouth shapes, not a binary open/closed mouth.
- If phoneme/viseme timestamps are available, map them to mouth poses.
- Otherwise combine exact dialogue windows, RMS amplitude, and deterministic mouth-shape variation.
- Keep mouth closed during silence and match emotion.
- Animate eyes and brows with speech/emotion.
- Never claim phoneme-accurate lip-sync when only RMS is used.

#### Animation principles
Apply the 12 classic principles where suitable:
- squash and stretch;
- anticipation;
- staging;
- straight-ahead/pose-to-pose;
- follow-through and overlapping action;
- slow in/slow out;
- arcs;
- secondary action;
- timing;
- exaggeration;
- solid posing;
- appeal.
Use easing/springs and hand-tuned timing. Avoid robotic linear interpolation. Use motion arcs and deliberate holds. Keep silhouettes readable.

#### Camera and compositing
- Use establishing, wide, medium, close-up, extreme close-up, over-the-shoulder, POV, and insert shots intentionally.
- Add camera pan, tilt, dolly, push-in, pull-out, tracking, and reframing.
- Use foreground/midground/background parallax.
- Use motivated cuts, match cuts, wipes, and restrained transitions.
- Add volumetric-looking light rays, animated shadows, dust, rain, snow, smoke, fire, and particles using procedural elements when they support the story.
- Use depth cues, atmospheric perspective, edge lighting, and controlled color grading.
- Avoid excessive effects that obscure character acting.

### Phase 7 — voice, dialogue, subtitles

Discover the actual speech generation capability exposed in Task Mode. Do not invent a Gemini TTS API or tool name.

- Generate Hindi or requested-language dialogue in separate clips per speaker/beat when possible.
- Choose distinct, age-appropriate, emotionally suitable voices.
- Keep pronunciation natural; review names, Hindi numbers, English terms, and punctuation.
- Record exact spoken text, speaker ID, audio path, and pauses in `out/manifest.json`.
- Measure actual audio duration; never estimate final sync from character count.
- Combine clips and create SRT/timing/RMS data with the bundled helper.
- Verify captions against the actual audio. Preserve wording verbatim.
- If no speech-generation capability is available, use a permitted local TTS/service if available; otherwise report the blocker. Never silently deliver a mute video.

Example:

```json
{
  "segments": [
    {
      "audio_path": "out/voice/segment_001.wav",
      "speaker_key": "narrator",
      "who_label": "Narrator",
      "caption": "एक दिन, आरव को जंगल में एक रहस्यमयी नक्शा मिला।",
      "pause_after_ms": 250
    }
  ]
}
```

### Phase 8 — music and sound design

Discover actual music-generation capability. If unavailable:
- Compose original procedural music using code/audio synthesis, or
- use properly licensed/user-provided music.
Never download copyrighted commercial tracks.

Create purposeful SFX: footsteps, cloth rustle, door creak, object handling, wind, rain, impacts, whooshes, magic, ambience, and transitions. Use spatial placement and timing that match the action.

Mixing:
- Dialogue must remain clear and dominant.
- Duck music under speech; let it breathe in pauses.
- Avoid clipping, harsh peaks, and sudden cuts.
- Add smooth fades and scene-specific ambience.
- Master to a sensible social-video loudness and 48 kHz AAC output.

### Phase 9 — iterative visual and motion QA

Do not render blind. Do not treat TypeScript success as visual success.

1. Run TypeScript checks and build checks.
2. Render representative stills from every scene: first frame, action peak, emotional pose, and final frame.
3. Create a contact sheet and inspect it visually.
4. Render a motion preview for every complex animation type.
5. Inspect actual movement for jitter, popping, foot sliding, limb intersections, incorrect pivots, teleporting props, and abrupt easing.
6. Inspect character identity, costume continuity, screen direction, eye lines, lighting, shadows, and perspective.
7. Inspect Hindi glyph shaping, matras, subtitles, line breaks, contrast, safe zones, and text overflow.
8. Fix defects and rerender affected shots.
9. Render the full video only after scene-level QA.
10. Extract frames from the final MP4 and inspect them again.

Use commands appropriate to the actual project:

```bash
npx tsc --noEmit
npx remotion compositions src/index.ts
npx remotion still src/index.ts StoryVideo out/preview/frame_001.png --frame 1 --quiet
npx remotion render src/index.ts StoryVideo out/raw.mp4 --codec h264 --crf 18 --overwrite --concurrency 2
```

Use Remotion's supported browser via `npx remotion browser ensure`. If Node 18 has IPv6 localhost issues, try:

```bash
NODE_OPTIONS="--dns-result-order=ipv4first" npx remotion render src/index.ts StoryVideo out/raw.mp4 --codec h264 --crf 18 --overwrite --concurrency 2
```

Final encode:

```bash
ffmpeg -y -i out/raw.mp4 \
  -c:v libx264 -preset medium -crf 19 -pix_fmt yuv420p \
  -af "loudnorm=I=-16:TP=-1.5:LRA=11" \
  -ar 48000 -c:a aac -b:a 192k -movflags +faststart \
  out/final.mp4
```

Verify:

```bash
ffprobe -v error -show_entries format=duration:stream=codec_name,width,height,r_frame_rate,pix_fmt,sample_rate,channels -of json out/final.mp4
ffmpeg -i out/final.mp4 -af volumedetect -f null -
```

QA checklist:
- [ ] Correct dimensions, aspect ratio, FPS, duration.
- [ ] No missing fonts, glyph corruption, clipped captions, or text overflow.
- [ ] No still-image slideshow or camera-only fake animation.
- [ ] Meaningful character/prop/environment motion in every scene.
- [ ] Consistent character model, outfit, palette, proportions, and screen direction.
- [ ] No limb/prop intersections, foot sliding, or broken pivots in inspected motion.
- [ ] Dialogue audible and synchronized; subtitles match exactly.
- [ ] Music/SFX balanced and not clipping.
- [ ] No blank/black frames, missing assets, or unintended gaps.
- [ ] Final MP4 opens and plays; final frames inspected.
- [ ] `production/qa-report.md` records checks and known limitations.

### Phase 10 — final delivery

Deliver actual files only after verifying their existence:
- `out/final.mp4`
- `out/subtitles.srt`
- narration/dialogue audio if generated
- `production/` brief, script, storyboard, character bible, style guide, asset manifest, and QA report
- source project ZIP when useful or requested

Use the host's actual file attachment/display mechanism. Never invent a link or claim an export succeeded without checking it.

End with a concise production report: duration, resolution, FPS, scene count, character count, animation techniques, audio/subtitle status, QA status, and any honest limitation.

## Failure handling and fallbacks

- **No image generation:** This is expected. Draw every asset in SVG/Canvas/React. Never call image generation as a fallback.
- **No TTS:** inspect installed tools and permitted services; otherwise report the blocker or request audio. Do not fake voiceover.
- **No music generator:** create procedural original music or use licensed/user-provided audio.
- **No GPU:** use CPU rendering, reduce concurrency, simplify expensive filters, and render scene chunks.
- **Low RAM/disk:** render scene-by-scene, use vector assets, avoid giant raster files, clear only project-owned temporary files, and concatenate verified chunks.
- **No network:** use installed dependencies and local assets; do not claim a package was installed.
- **Font unavailable:** use a verified installed font; never rely on silent browser fallback.
- **Render failure:** preserve logs, isolate the failed shot, create a minimal reproduction, fix it, and retry only affected work.
- **Tool unavailable:** do not fabricate tool usage. Explain the limitation and continue with code-based alternatives where possible.

## Final quality standard

The user requested an animation video, not a folder of pictures. A finished result must be a real playable MP4 with animated character acting, moving environments/props where relevant, synchronized sound/dialogue, and readable subtitles. A storyboard, prompt pack, image set, or source project alone is not a completed video.
