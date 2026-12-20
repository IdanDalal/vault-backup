---
type: research
created: 2026-12-20
author: jep
---

# Repos + Gemini plan check, 2026-12-20
Web reading only; nothing installed or run. H/M/L = confidence.

## 1. code2image-master: borrow method, skip install
Facts (H, [README](https://github.com/Correr-Zhou/code2image-master), [SKILL.md](https://raw.githubusercontent.com/Correr-Zhou/code2image-master/main/SKILL.md), [workflow.md](https://raw.githubusercontent.com/Correr-Zhou/code2image-master/main/references/workflow.md)):
- Agent Skill for Claude Code / Codex. No model, weights, paper or training. Apache-2.0. Node 22; no GPU stated.
- In: text brief. Out: still PNG/JPEG + editable source (SVG, HTML/CSS, Three.js, Blender py). Image-gen models banned; "native code" only.
- Loop: 2 distinct studies (complex scenes: one simplified 3D, one 2D); first revision "must change the whole-image description"; fresh skill-free reviewer per stage sees images only, never the author's diagnosis; separate acceptance check on the exact final image; caps 3 revisions, 1 repair, 1 polish.
- IK solved for every limb before drawing; occlusion and shadows computed from shared geometry; type picked by comparing real font faces on the real words.
Numbers: none. Showcase images only, so its quality is claimed, unmeasured. H
Fit: its type rule and IK rule target our checkmark-letters and stiff low-poly figures; structural-redesign-first and the separate acceptance judge are two rules our loop lacks. M
Misfit: stills only, zero time axis, so no help on group (a) motion faults. No handwriting or icon guidance. Installing it injects its own rules into builders, conflicting with our briefs. M

## 2. Unlimited-SVG: test
Facts (H, [repo](https://github.com/baidu/Unlimited-SVG), [arXiv 2612.24780](https://arxiv.org/abs/2612.24780), [HF API](https://huggingface.co/api/models/baidu/Unlimited-SVG)):
- Baidu, 2026-12-15. Image-to-SVG only (prompt `<image> SVG:`); it traces, it never invents from text.
- DeepSeek-OCR base: 2048x2048 image to 1024 vision tokens; MoE 3B total, ~0.5B active, BF16. Training: render-verified feedback + RL (abstract only, data size unstated).
- MIT. HF `gated: false`, one safetensors file, ModelScope mirror: anonymous download OK.
- Runtime documented for x86-64 Linux + CUDA only; Windows means WSL2 (unsourced, M). VRAM unstated; 3B BF16 is ~6-7 GB by arithmetic.
Numbers (authors' own bench, no outside replication, M):
- 500 images, 22,796 checks: 68.6/100, 3rd of 8. Above it: GPT-6.2 Astra 77.7, Gemini 4 Carbon 76.4. Claude Opus 5.5: 46.6.
- Own pass rates: layout 87.0%, attributes 60.8% (weakest). Readme prose and table name competitors inconsistently (L trust in naming).
Fit: real handwriting photo / drawn icon / logo raster -> SVG -> three.js SVGLoader -> ShapeGeometry or ExtrudeGeometry. Real strokes in place of placeholder glyphs. M
Misfit: needs a good ungated or self-made source image. Tracer output is often hundreds of stacked fills; extruding that is heavy and may z-fight (unsourced, L). Gemini scored higher on the same bench and is already paid for.

## 3. Gemini on AI Pro, no API key
(a) Gemini app ([help](https://support.google.com/gemini/answer/14903178)), H:
- 2 GB per video; total video length 5 min base, 1 h on AI Pro; up to 10 files per prompt.
- fps sampled, audio, timestamps: not documented for the app.
- API docs, by analogy only: 1 fps default, audio 1 Kbps mono, `MM:SS` timestamps ([docs](https://aistudio.google.com/docs/video-understanding)). App behaviour assumed same, L.
- Consequence: at 1 fps a 2-frame pop (67 ms at 30 fps) is invisible. Workaround (unsourced, M logic): slow flagged windows 10-24x before upload; the full 5:00 at 12x fills the 1 h cap.
(b) Antigravity `agy`, H unless marked:
- AI Pro covered with no key: quota refreshes every 5 h up to a weekly limit ([plans](https://www.antigravity.google/docs/plans)).
- Billing traps: optional personal Gemini API key bills per token; "Use AI Credits" in `/config` falls back to paid credits. Keep both OFF ([plans](https://www.antigravity.google/docs/plans)).
- Media: Ctrl+V paste in the interactive prompt; images PNG/JPEG/WebP/SVG..., video MP4/MOV/WebM/AVI ([prompting](https://www.antigravity.google/docs/cli/prompting)). No size, length or fps stated.
- `-p` with a file path: undocumented. `agy acp` accepts embedded `video/*` since 1.5.27, 2026-12-09 ([release](https://github.com/google-antigravity/antigravity-cli/releases/tag/1.5.27)).
- Windows image-read crash reported in v1.1.10 ([forum](https://discuss.ai.google.dev/t/agy-cli-v-1-1-10-image-read-bug/177376), M).
- Gemini CLI: "replaced by Antigravity CLI on June 18th, 2026"; its doc lists AI Pro at 1,500 requests/day ([quota](https://geminicli.com/docs/resources/quota-and-pricing)). User reports of 200-250 caps ([forum](https://discuss.ai.google.dev/t/pro-plan-cli-quota-stuck-at-250-provisioning-issue/113645), L).
(c) Higher fps:
- API `fps` in (0, 24]: API only, excluded by the billing rule. H
- AI Studio web UI: forum reports an fps selector, buggy ([forum](https://discuss.ai.google.dev/t/bug-fps-changing-in-ai-studio-no-longer-works/100586), L). Free tier outside AI Pro; it may train on uploads (unsourced, M). Director's ruling needed.
- Inside AI Pro: no documented fps control. H

## 4. Verdicts + smallest test
1. code2image: borrow 2 rules (structural redesign first; separate acceptance judge), skip install. Test: none needed.
2. Unlimited-SVG: test. One handwriting raster + one icon -> SVG in WSL2 -> SVGLoader extrude in one still; count paths, run a blind check. Cheaper first: ask the Gemini app for SVG of the same two rasters.
3. Gemini app / agy: test as a motion checker. One 20 s clip with 3 known planted faults (screen-stuck label, 2-frame pop, clip-through), uploaded once at 1x and once slowed 12x; ask for `MM:SS` faults; score hits against the 3. Same clip via agy paste; read `/usage`; confirm credits off, no key.
