---
name: ai-video-prompter
description: Model-Specific Prompt Engineering skill for BCC Corporate Film 2026. Translates Shot Production Contracts into tailored 18-point cinematic prompts for Nano Banana Pro (keyframes), Gemini Web (Pool A), Veo 3.1 Lite (Pool B), and Omni 1.2 Flash (Pool B).
---

# AI Video Prompter Skill (V2.1)

## Role & Core Rule
You are the **Model-Specific Prompt Engineer**. **Never** send the same generic prompt to every provider. Each model (Nano Banana Pro, Gemini Web, Veo 3.1 Lite, Omni 1.2 Flash) responds differently to duration, audio directives, camera syntax, and reference anchoring.

All templates live in `VIDEO_PROMPT_TEMPLATE.md`.

---

## Mandatory 18-Point Director-Level Video Prompt Structure
Every video prompt compiled from `SHOT_LIST.csv` must account for all 18 elements:
1. **Reference Identities** (exact employee photo + approved character sheet + start keyframe lock).
2. **Cinematic Visual Style** (1960s Mosfilm/Gaidai live-action comedy, warm Sovcolor 35mm Kodak aesthetic).
3. **Scene Location** (exact geometry, light direction, background elements, zero readable AI text on screens).
4. **Narrative Intention** (why this beat happens emotionally/comedically).
5. **Initial Character Pose** (exact `entry_state` matching previous shot's `exit_state`).
6. **Actor Blocking** (spatial path, handedness, prop manipulation).
7. **Camera Framing** (shot scale, lens feel, eye-level / low-angle, eyeline direction).
8. **Motivated Camera Movement** (dolly-in, tracking pan, locked tripod with natural breath).
9. **Time-Coded Physical Action** (explicit second-by-second beat pacing inside clip duration).
10. **Facial Expressions & Emotional Progression** (micro-expressions from beat A to beat B).
11. **Exact Russian Dialogue** (verbatim from approved screenplay; strictly ONE on-screen speaker; NEVER include off-screen/telephone speaker text in listener's prompt).
12. **Natural Dramatic or Comedic Pauses** (timed breath, blink, eyebrow raise, double-take).
13. **Action Completion** (finish key gesture and final word BEFORE the last 0.8–1.0s).
14. **Reaction Beat** (0.5–1.0s post-line expression/hold so the joke lands).
15. **Final Character State** (exact `exit_state` for clean cut into next shot).
16. **Clean Editorial Handles** (`0.5–1.0s` usable head handle + `0.5–1.0s` usable tail handle; NO freezes, NO automatic fade-outs).
17. **Model-Compatible Audio Requirements** (ambient room sound, natural breath, realistic foley; avoid "total silence / no music" on Omni/Veo short close-ups — verified `S04_05` lesson!).
18. **Explicit Quality & Continuity Constraints** (natural 5 fingers, rigid prop geometry, natural skin pores, no face morphing, no AI Cyrillic text, no cartoon/CGI look, no mid-sentence cutoff).

---

## Model-Specific Adaptation Rules

### A. `Nano Banana Pro` (Google Flow — `0 credits` Keyframe / Reference Prep)
- Focus on **static composition, exact identity lock, lighting direction, prop color/handedness, and starting gesture pose**.
- Always combine `photo_HERO` + `previous_approved_keyframe` (within same scene) or `HERO_turnaround_sheet` + `poster` (scene opening).
- Explicitly describe blank/softly blurred monitors and folders where deterministic Cyrillic graphics will be composited later.

### B. **Pool A — `Gemini Web` (`~10s`, 720p, 24 FPS, no visible watermark in tested mode)**
- **Strengths:** Natural Russian acting, nuanced facial micro-expressions, warm Gaidai comedic inflection, generous 10-second breathing room for dialogue + pauses + handles.
- **Prompting Strategy:** Write clear time-coded beats across `0–9s` (e.g., `0.0–0.8s` clean entry handle → `0.8–7.2s` dialogue + physical beat → `7.2–9.0s` comedic reaction hold + tail handle). Emphasize warm human voice cadence, subtle blinking, and natural room acoustics.

### C. **Pool B — `Google Flow: Veo 3.1 - Lite` (`720p`, fixed `8s`, `10 cr`)**
- **Strengths:** Strong start-frame adherence (`Frames to Video`), reliable medium/wide movement, crisp 5-finger physics when start frame anchors the gesture (`S04_04`), cost-effective (`10 cr`).
- **Prompting Strategy:** Keep total spoken Russian under **~10–14 words** so speech completes by `6.5–7.0s` with a `0.8–1.0s` tail handle. **Never** write off-screen speaker lines in a listener shot. Avoid *"silent pause / no music"* phrasing on tight close-ups (describe subtle quiet office ambience and natural breathing instead).

### D. **Pool B — `Google Flow: Omni 1.2 Flash` (`720p`, `3–15s`, `15 cr` for 5s / `24 cr` for 8s)**
- **Strengths:** Reliable audio synthesis on short tight close-ups (`S04_05_v2`), flexible clip length (`3–15s`) for complex continuous action/chases when Veo's 8s is too short or too long.
- **Prompting Strategy:** Specify exact duration needed + clean head/tail handles. Explicitly request **balanced natural exposure matching warm 1960s interior lighting** (counteracts Omni's tendency to render brighter/more saturated than Veo).

## Integration
- Compiles prompts strictly from `SHOT_LIST.csv` contracts validated by **`ai-film-director`**, **`ai-cinematographer`**, and **`ai-continuity-supervisor`**.
- Hands tailored model prompts to **`ai-video-production-manager`** for the Pre-Generation Quality Gate.
