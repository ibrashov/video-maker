# AI Video Production Pipeline — BCC Corporate Film 2026

> **Project:** Short AI-generated corporate film **"Kavkazskaya Plennitsa — Operation: Year-End Closing"** (and accompanying **"Avengers: Year-End Finale"** materials)  
> **Format:** 1920×1080 (Full HD), Rec.709, 24/30 fps, audio mastered to `-14.0 LUFS`  
> **Approach:** Multi-provider AI pipeline + 8 specialized agent skills + deterministic Python/FFmpeg post-production

---

## 1. Core Idea & Methodology

Instead of generating video with a single prompt-to-video tool, this project implements a **full virtual film studio** combining multiple AI models, specialized agent roles, and programmatic post-production.

The biggest challenge in generative AI video is **inconsistency in faces, lighting, color grading, and high generation costs**. To solve this, the workflow was structured into strict stages:
1. **Pre-production & Project Bibles** (screenplay, cast manifest, character bible, director bible).
2. **Multi-Agent Studio System** (8 specialized skills in `.agents/skills/`).
3. **Dual-Pool Model Routing** (splitting tasks across providers based on their strengths and quota budgets).
4. **Deterministic Graphics & Editing via Python + FFmpeg** (titles, posters, overlays, color matching, and audio mastering at `0` AI credits).
5. **Multi-Stage Quality Control (QC)** and transition auditing.

---

## 2. Tools & Models Combined

| Pipeline Layer | Tool / Model | Role in the Project |
| :--- | :--- | :--- |
| **Pool A (Dialogue & Acting)** | **Gemini Web** | Close-ups, emotional reactions, and dialogue-driven scenes |
| **Pool B (Keyframes & Sheets)** | **Nano Banana Pro** (Google Flow) | Free Character Sheets (turnaround + 5 emotions) and chained keyframes (`0` credits) |
| **Pool B (Action & Environments)** | **Veo 3.1 Lite** & **Omni 1.2 Flash** | Dynamic action shots, chases, landscapes, and wide establishing shots |
| **Agent Orchestration** | **8 AI Skills** (`.agents/skills/`) | Role separation: Director, Cinematographer, Continuity Supervisor, Prompter, Sound Designer, Editor, QC, Production Manager |
| **Graphics & Overlays** | **Python + Pillow** | 1080p titles, posters, UI cards, and alerts (`0` credits, 100% legible Cyrillic typography) |
| **Editing & Mastering** | **Python + FFmpeg** | Scene assembly, J/L-cuts, brightness/color normalization (Rec.709), and `-14 LUFS` audio mastering |

---

## 3. Key Techniques Used

### 3.1. Dual-Pool Quota & Budget Management
- Generations are split between **Pool A** (`gemini.google.com` quotas) and **Pool B** (`flow.google.com` credits).
- Model selection rules are documented in `MODEL_ROUTING_RULES.md` and `GENERATION_PROVIDER_COMPARISON.md`.
- Credit tracking is managed in `CREDIT_BUDGET.md` to preserve a reserve for final scenes.

### 3.2. Cross-Provider Continuity
- Because different models (`Veo`, `Omni`, `Gemini`) produce different luminance, saturation, and color profiles, `CROSS_PROVIDER_CONTINUITY.md` defines a unified normalization standard.
- During FFmpeg assembly, programmatic color/luma matching reduced the `Veo → Omni` brightness jump from `+28.9` to `+4.2` (**6.9× smoother**), saturation variance from `8.5` to `1.1`, and standardized color tags to `bt709`.

### 3.3. 18-Point Prompting & 38-Column Shot List
- Every shot is tracked in `SHOT_LIST.csv` (54 shots × 38 columns: timecodes, dialogue, camera movement, lighting, provider, and approval status).
- Prompts follow the structured 18-point template in `VIDEO_PROMPT_TEMPLATE.md` to prevent style drift.

### 3.4. Deterministic Graphics & Audio Mastering
- Generative video models struggle with rendering crisp text. All titles, posters, and UI overlays are rendered deterministically using **Python + Pillow** (`graphics/render_all_film_graphics.py`, `v3_render_poster_and_queue.py`).
- The audio pipeline (`v3_build_manifest_audio_gfx.py`) layers dialogue, continuous room tone, SFX, and music, eliminating dead-silence gaps and mastering to `-14 LUFS`.

---

## 4. Repository Structure

- `.agents/skills/` — 8 specialized AI filmmaking skills (Director to QC).
- `01_SCRIPT_RU.md`, `02_CAST.md`, `03_VISUAL_PROMPTS_RU.md`, `04_PRODUCTION_PLAN.md` — base script, cast, and production plan.
- `DIRECTOR_BIBLE.md`, `CHARACTER_BIBLE.md`, `STORYBOARD.md` — creative and visual bibles.
- `MODEL_ROUTING_RULES.md`, `CREDIT_BUDGET.md`, `CROSS_PROVIDER_CONTINUITY.md`, `VIDEO_PROMPT_TEMPLATE.md` — multi-provider generation methodology.
- `QUALITY_CONTROL.md`, `TRANSITION_AUDIT.md`, `DIRECTOR_REVIEW.md`, `PROGRESS.md` — QC gates, audits, and production log.
- `v3_save_nina/` and root `v3_*.py` — automated assembly, audit, and rendering pipeline scripts.
- `editing/`, `graphics/`, `audio/`, `prompts/`, `storyboard/`, `screenplay/`, `production/`, `reports/` — modular production assets and scripts.
