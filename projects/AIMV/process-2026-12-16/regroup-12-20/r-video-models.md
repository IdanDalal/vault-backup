---
type: research
created: 2026-12-20
author: jep
---

# Can a model see motion? Video-understanding models vs our motion faults

Scope: web reading only, nothing installed or run. Confidence per line: H / M / L.

## Verdict
- Instrument the engine first: log per-frame word boxes, camera motion and line timing, then check them by rule. Most of our faults are motion faults, and the engine already holds the numbers. (unsourced, engineering judgement, H)
- Add pixel detectors second (frame-diff pop detector, PySceneDetect, audio onset/click). Cheap, frame-exact, deterministic.
- Video LLMs (Qwen3-VL-8B, MiniCPM-V 4.5) third, as triage only. Published evidence: they miss fine motion and fine temporal errors at roughly half human rates (M-H).

## 1. Local open-weight models (24 GB, quantized OK)
| Model | Fit 24 GB | Frames it ingests | Audio | Runtime | License / gate |
|---|---|---|---|---|---|
| Qwen3-VL-8B / 30B-A3B | 8B yes; 30B-A3B only at Q4 (unsourced estimate, M) | default 2 fps, `num_frames` override; "text-timestamp alignment" [card](https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct), [deepwiki](https://deepwiki.com/QwenLM/Qwen3-VL/5.4-video-understanding) (M) | no | transformers, vLLM, llama.cpp | Apache-2.0, no gate seen (H) |
| Qwen2.5-Omni-7B | tight: BF16 needs 31.1 GB for 15 s of video, real use "at least 1.2x" [card](https://huggingface.co/Qwen/Qwen2.5-Omni-7B) (H); 3B: 18.4 GB / 15 s | short clips only | yes, `use_audio_in_video` | transformers; llama.cpp images+audio only | Apache-2.0, no gate seen (H) |
| Qwen3-Omni-30B-A3B | no at BF16: 78.9 GB / 15 s, 144.8 GB / 120 s [card](https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Instruct) (H); 4-bit ~17 to 23 GB weights only [AMD](https://huggingface.co/AMD-PAVS-AI/qwen3_omni), [llmrun](https://llmrun.dev/model/qwen-qwen3-omni-30b-a3b-instruct) (L) | clips | yes | vLLM fork recommended | Apache-2.0, no gate seen (H) |
| MiniCPM-V 4.5 (8B) | yes | "high-FPS (up to 10FPS)", 6 frames packed into 64 tokens [card](https://huggingface.co/openbmb/MiniCPM-V-4_5) (M, self-reported) | no | transformers, llama.cpp images | Apache-2.0 on card (M) |
| Gemma 4 E4B | yes | max 60 s at 1 fps [card](https://huggingface.co/google/gemma-4-E4B-it) (H) | yes, 30 s max, speech tasks | llama.cpp (video tested in PR) | Apache-2.0, no gate seen (M; earlier Gemma repos were gated) |
| InternVL3-8B | yes | 8 to 32 frames in card helper [card](https://huggingface.co/OpenGVLab/InternVL3-8B) (H) | no | transformers | MIT/Apache, no gate seen (M) |
| VideoLLaMA3-7B | yes | example 1 fps, 128 max [card](https://huggingface.co/DAMO-NLP-SG/VideoLLaMA3-7B) (H) | no | transformers | Apache-2.0, no gate seen (M) |
| Nemotron-3-Nano-Omni-30B-A3B | unknown | A/V one pass in a llama.cpp fork, arm64 binaries [thread](https://discuss.huggingface.co/t/nemotron-3-omni-ggufs-with-working-audio-video-in-llama-cpp-9-tested-quants-one-pass-a-v/179220) (L) | yes | fork | NVIDIA Open Model Agreement, gate unknown: check before use |
| LLaVA-Video | not checked | | | | not verified |

- llama.cpp video: PR #24269 "mtmd : add video input support" merged 2026-06-08; frames via user-installed ffmpeg; "No audio for now"; `--video-fps` planned for a follow-up; tested on Qwen3-VL-2B and gemma-4-E4B [PR](https://github.com/ggml-org/llama.cpp/pull/24269) (H). Docs list image, audio, video [docs](https://raw.githubusercontent.com/ggml-org/llama.cpp/HEAD/docs/multimodal.md) (H). Our existing :8080 server could take video after a rebuild (M).
- "No gate seen" = model page shows no access-request notice; re-check at download time per the anonymous-download rule.

## 2. Hosted, flat plans only
- Claude Max: image input only; video needs frame extraction [vision docs](https://platform.claude.com/docs/en/build-with-claude/vision) (M; no explicit "no video" statement found). This equals today's checker.
- ChatGPT plan via Codex CLI: `--image` attaches still images; no video input documented [CLI reference](https://developers.openai.com/codex/cli/reference) (M).
- Gemini: native video + audio. API path is per-token or API-key, so out. Free consumer Gemini app: video up to 2 GB, 5 min total on free tier, 1 h on AI Pro [Google help](https://support.google.com/gemini/answer/14903178) (M). No billing, Google account needed, manual upload, unscriptable. API docs say frames are sampled at 1 FPS by default [docs](https://ai.google.dev/gemini-api/docs/video-understanding) (H); app sampling undocumented (L). Outside the owned-plan list: needs Idi's ruling.

## 3. Evidence on fine motion and temporal faults
- MotionBench (CVPR 2025): 8,052 motion questions; random 25%; best 58% (Qwen2-VL-72B at 1 fps, TE Fusion 16 frames); Gemini 1.5 Pro 50%; no human baseline [paper](https://arxiv.org/html/2501.02955v1) (H measured). Replication: single lab (M).
- TOMATO (ICLR 2025): 1,484 questions, 6 temporal tasks; "human-model performance gap of 57.3% with the best-performing model" [abstract](https://arxiv.org/abs/2410.23266) (H). Measured: count, direction, rotation, velocity. Finding: models read single frames and fail to link them into a sequence.
- TempCompass (ACL Findings 2024): video LLMs "failing to surpass their Image LLMs counterparts" on temporal perception; Video-LLaVA speed 35.6, direction 35.2 [paper](https://arxiv.org/html/2403.00476v3), [repo](https://github.com/llyx97/TempCompass) (H). Older models.
- FAVOR-Bench (NeurIPS 2025): 21 MLLMs "predominantly emphasize static content" [paper](https://arxiv.org/html/2503.14935v1) (M; no human baseline found).
- Spotlight (2025, closest to our task): localize errors in generated video, incl. appearance/disappearance and motion. Human 0.508 vs Gemini 2.5 Pro 0.250, Qwen3-VL-8B 0.148, 8B multi-agent 0.254, all at 2 fps; Qwen3 often marks the whole clip [paper](https://arxiv.org/html/2511.18102v1) (H measured, preprint, unreplicated).
- Physion-Eval: Gemini 3.0 Pro misses over 74.4% of clearly visible physical glitches (third-party summary, paper not opened, L).
- VideoPhy-2: open zero-shot VLM judges near chance on physics (AUC 0.53 to 0.58) [paper](https://arxiv.org/pdf/2503.06800) (M).
- F-16: 16 fps input beats 2 fps on fast sports, self-reported [paper](https://arxiv.org/abs/2503.13956) (M).
- Claim vs measurement: model cards claim "second-level indexing"; benchmarks measure whole-second QA. None measured detection of 1 to 3 frame events at 60 fps. (H, absence across sources read)
- Sampling arithmetic (H): a 2-frame pop at 60 fps lasts 33 ms. Chance one sampled frame lands in it: 1 fps 3.3%, 2 fps 6.7%, 10 fps 33%. A single hit shows one odd frame with no neighbours. MiniCPM's 6-into-64 token packing may average it away (L, inference). Verdict: 1 to 2 fps models cannot see our pops by construction.

## 4. Non-LLM detectors
| Tool | Catches | Misses |
|---|---|---|
| Engine instrumentation: per frame, word screen box, word world anchor, camera pose, lyric line window (unsourced, H) | stuck-to-screen text, words leaving before line end, text-object overlap, whip speed during a sung word | look and taste |
| Frame-diff / SSIM spike detector, flagging frame N far from both N-1 and N+1 (unsourced, H) | 1 to 3 frame pops and flashes | slow faults |
| PySceneDetect Adaptive/Content [docs](https://www.scenedetect.com/docs/head/api/detectors.html); ffmpeg `scdet` [filters](https://ffmpeg.org/ffmpeg-filters.html) | cut timestamps; set `min_scene_len` to 1 to expose flash frames | whether a cut is "naked" (needs a rule: cut not on a beat, no motivating move) |
| RAFT optical flow [torchvision](https://pytorch.org/vision/main/models/raft.html) | text-box flow vs background flow; whip magnitude; motion blur over words | needs text boxes (from instrumentation or OCR) |
| librosa onset / spectral flux [docs](https://librosa.org/doc/main/generated/librosa.onset.onset_detect.html) | clicks, pops, off-beat noises vs the master stem | taste |
| VBench temporal flickering (mean abs frame diff on static scenes), motion smoothness (frame-interpolation error) [paper](https://arxiv.org/pdf/2311.17982) | flicker, stutter scores per window | localisation; scores whole clips |

## 5. What to test first
- Test A (instrumentation + frame-diff + PySceneDetect + onset): run on the current render; score recall against the 39 census files' timestamped faults, by fault type, tolerance +/- 2 frames. Pass bar suggestion: recall >= 80% on motion faults, false alarms reviewable in under 10 minutes. Cost: about a day of scripts (unsourced estimate, M).
- Test B (one video LLM, triage only): Qwen3-VL-8B at its highest fps that fits, on 10 census faults plus 10 clean windows of 4 s each, blind. Pass bar: flags at least 7 of 10 faults with under 3 false flags. Prediction from section 3: fails on pops, may catch naked cuts and collisions (L).
- Run A first. Run B only on fault types A misses.
