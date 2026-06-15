# MMTB — Benchmark Improvement Notes (v2 planning)

**Date:** 2026-06-11
**Author:** session notes (Claude) from coauthor meeting + a comprehensive task-suite analysis
**Scope:** what to fix/add to raise the quality and representativeness of the 105-task suite for v1.1 / v2. v1.0 (arXiv, Harbor `mmtb/multimedia-terminalbench@v1.0`) stays frozen.

Data sources for the numbers below: `paper_results.json` (published cells; gives the T-id↔slug map), `mm-tbench-tasks.xlsx :: Task Intake Board` (fine category / meta / capability tags / self-rated shortcut risk), `media-stats-2026-05-07.json`, and `task.toml` per task.

---

## 1. Coauthor meeting feedback (2026-06-11)

### 1.1 Compare models *within the same harness* (Venn: Terminus-MM × Gemini-Pro vs Flash)

**Feedback.** The paper's headline Venn compares *different systems* (Terminus-MM vs Codex CLI). Coauthors want a Venn that holds the **harness fixed** and varies only the **backbone model**, isolating the model effect from the harness effect.

**Why it matters.** It separates "what the omni harness unlocks" from "what the stronger backbone unlocks." Both the Codex Venn (system effect) and a same-harness Venn (model effect) are needed to attribute results cleanly.

**This is already computable from the published data — preliminary numbers (Terminus-MM, binary success, seed=1):**

| | count | meaning |
|---|---|---|
| **Pro-MM only** | 24 | solved by Gemini-3.1-Pro·MM, not Flash·MM |
| **Flash-MM only** | 9 | solved by Gemini-2.5-Flash·MM, not Pro·MM |
| **both** | 15 | |
| **neither** | 57 | |
| totals | Pro-MM 39 / Flash-MM 24 | |

**Finding worth reporting:** the sets are **non-nested** — Flash-MM solves 9 tasks Pro-MM fails. So a bigger backbone is not strictly dominant under the omni harness; some tasks favor the smaller/faster model (likely cost/latency-budget or over-reasoning effects, cf. the GPT-5.2-vs-5.5 inverse-scaling note). Good material for a "model choice is task-dependent even at fixed harness" paragraph.

**Action:** add a same-harness Venn figure (Pro-MM vs Flash-MM) next to the existing Codex Venn; optionally a second one for a text-only harness (Pro-T2 vs Flash-T2) to show the effect is harness-conditioned. The explorer's `codexPrommPartition` machinery can be reused to compute and label this.

### 1.2 Qualitative examples of how the perception tools operate (`view_image` / `listen_audio` / `watch_video`)

**Feedback.** Reviewers/coauthors want to *see* the agent perceive — concrete trajectory snippets where a tool call directly produces the decisive evidence, contrasted against a shell-only proxy that fails.

**Why it matters.** It makes "native perception" tangible rather than a leaderboard delta, and pre-empts the "this is just multimodal QA" objection by showing the perception → terminal-action → artifact chain.

**Action.** Add an appendix (or main-text Figure) with 3 paired case studies, one per tool:
- `listen_audio` — e.g. `audience-ringtone-detection`: omni hears the ringtone; the shell/transcript path cannot.
- `watch_video` — e.g. `av-desync-detection` or `game-outcome-qa`: omni sees the temporal A/V relation; sparse-frame OCR misses it.
- `view_image` — an image-grounded task (the image pool is thin — see §3.2; may need a new exemplar task).
Each: show the tool call, the injected evidence, the resulting artifact, and the matched shell-only failure. Trace data exists; this is a writing/figure task, not new experiments.

### 1.3 A category has only one task → divide categories more coarsely

**Feedback.** A single-task category isn't representative; consider a coarser taxonomy.

**Confirmed in data.** Of the **16 fine categories**, two are singletons:
- **Automation & Smart Devices** (1 task)
- **Public Safety & City Ops** (1 task)

and several are thin (Creator Economy & Social Media 3; Dataset & ML Annotation 4; Document Processing & Bookkeeping 4; Personal/Everyday 5). See §2 for the full distribution.

**Action — two complementary moves (not mutually exclusive):**
1. **Coarsen the fine taxonomy** from 16 → ~10–12 by folding singletons/thin categories into their nearest neighbor (proposed map in §4.1). The 5 **meta** categories are already balanced enough (min 6) and can stay.
2. **Grow** the singleton categories with 2–3 new tasks each if we want to *keep* them as distinct (see §4.2). Prefer coarsening unless a category names a capability we specifically want to claim coverage of.

---

## 2. Current task suite — measured state (105 tasks)

### Meta categories (5) — reasonably balanced
| n | meta category |
|---|---|
| 40 | Media Production |
| 23 | Enterprise & Compliance |
| 23 | Performance & Coaching |
| 13 | Personal & Education |
| 6 | Operations & Research |

### Fine categories (16) — imbalanced, two singletons
| n | fine category |
|---|---|
| 17 | Broadcast & Film Production |
| 13 | Corporate Workflows & Meetings |
| 9 | Music Coaching & Performance Feedback |
| 8 | Education & Lecture Content |
| 8 | Subtitling & Localization |
| 8 | Acting & Casting |
| 6 | Compliance, Privacy & Public Release |
| 6 | Game QA & Esports |
| 6 | Audio Engineering & Podcast Production |
| 6 | Language Learning & Speech Coaching |
| 5 | Personal / Everyday |
| 4 | Dataset & ML Annotation |
| 4 | Document Processing & Bookkeeping |
| 3 | Creator Economy & Social Media |
| **1** | **Automation & Smart Devices** |
| **1** | **Public Safety & City Ops** |

### Capability tags (12) — long tail
| n | tag | | n | tag |
|---|---|---|---|---|
| 68 | Visual Perception | | 21 | Cross-File Comparison |
| 57 | Speech Understanding | | 13 | Speaker/Voice Identity |
| 55 | Audio-Visual Alignment | | 13 | Speech Prosody |
| 44 | Temporal Localization | | 12 | Spatial Reasoning |
| 42 | On-Screen Text | | 11 | Music Understanding |
| 26 | Non-Speech Audio | | 7 | Reference Resolution |

### Modality (overlapping; from `required_modalities`)
audio **98**, video **67**, image **17**, text 7, document 4.
Combos: audio+video **64**, audio-only 14, audio+image 11, audio+text 7, audio+image+video 2, document 2, image-only 2, document+image 2, **video-only 1**.

### Media characteristics
536 media files, **6.9 h** total. Per task: median **2** files (max 50), median duration **80 s** (max ~49 min, p95 12 min).

### Difficulty (across the 24 published baseline cells)
- **36 / 105** tasks solved by **none** of the 24 baselines; 69 solved by ≥1.
- 5 tasks at mean reward 0.00 across all baselines: `comping-chord-substitution`, `design-review-version-approval`, `dialogue-exchange-match`, `emotional-arc-match`, `game-outcome-qa`.
- Easiest: `broadcast-package-edit` (0.97), `near-duplicate-frame-dedup` (0.90), `lipsync-drift-correction` (0.83).

### Author self-rated shortcut risk
low 45 · medium 33 · **high 4**. High-risk tasks: `semantic-chaptering`, `b-roll-pool-assignment`, `constant-offset-srt`, `question-statement-intonation`.

---

## 3. Limitations of the current suite

**3.1 Taxonomy imbalance (the coauthor point).** 16 fine categories with two singletons and a 17:1 max:min ratio. Reads as ad-hoc rather than a designed coverage grid.

**3.2 Modality skew toward audio + AV; image and document are thin, pure-video is a single task.** 98/105 tasks use audio; only 17 use image and 4 use document, and exactly **one** task is video-only. So "native `view_image`" and document-understanding claims rest on a small base, and we can't strongly separate *video* perception from *audio* perception because they almost always co-occur (audio+video = 64 tasks). This also directly limits feedback 1.2 (hard to find a clean `view_image` exemplar).

**3.3 Capability long tail.** Reference Resolution (7), Music Understanding (11), Spatial Reasoning (12), Speech Prosody (13), Speaker/Voice Identity (13) are under-sampled — claims about these capabilities are weakly supported.

**3.4 Difficulty calibration.** 36/105 unsolved by *any* baseline is a lot of "frontier" headroom — good against saturation, but some may be **miscalibrated or effectively unsolvable** rather than just hard. Need an oracle/human spot-check of the all-zero tasks to confirm they're solvable-in-principle and the verifier isn't over-strict.

**3.5 Verifier/shortcut robustness.** Four tasks are author-flagged high shortcut risk; ~35% are medium. The benchmark's anti-cheat lives in distractor design + verifier, so these are the highest-value hardening targets.

**3.6 Scope boundaries (already in paper Limitations; restate for v2).** Predominantly English; no live/streaming media; no very-long-form (>1 h) content (max ~49 min); no systematic non-Latin/RTL coverage; no demographic balance audit of speakers/actors.

**3.7 Single-seed closed-weight.** Difficulty/Venn numbers are seed=1 for closed models. Multi-seed (already planned for rebuttal) will firm up the partitions, including the new same-harness Venn.

---

## 4. Proposed improvements

### 4.1 Taxonomy revision (16 → ~11 fine categories)
Proposed fold map (keeps the 5 metas):
- **Automation & Smart Devices** (1) + **Public Safety & City Ops** (1) → one coarse **"Operations, Safety & Devices"** category (Operations & Research meta).
- **Creator Economy & Social Media** (3) → fold into **Broadcast & Film Production** as **"Creator & Broadcast Production."**
- **Dataset & ML Annotation** (4) + **Document Processing & Bookkeeping** (4) → **"Data & Document Work"** if we want document/annotation visible, else distribute.
- Leave the ≥6 categories as-is.
Target: no category < 4 tasks; document the taxonomy as a deliberate coverage grid (workflow domain × modality-demand), not a flat list.

### 4.2 New tasks to add (fills the gaps in §3.2–§3.3)
Priority = rebalance modality (more image / document / pure-video) **and** lift thin capabilities, while growing or retiring singleton categories. Concrete candidates:

| # | proposed task | primary modality | capability filled | category it strengthens |
|---|---|---|---|---|
| 1 | Slide-deck figure/table extraction → CSV (charts in images) | image | Visual Perception, On-Screen Text | Document Processing |
| 2 | Multi-image visual diff: find the edited frame across N near-dup product photos | image | Visual Perception, Cross-File Comparison | Dataset & ML Annotation |
| 3 | Infographic QA: answer a quantitative question only readable from the chart | image | Spatial Reasoning, On-Screen Text | (image base) |
| 4 | Storyboard ordering: reorder shuffled scene stills by narrative cues | image | Reference Resolution, Spatial Reasoning | Broadcast & Film |
| 5 | Contract/form reconciliation across 3 scanned PDFs (mismatched fields) | document | Cross-File Comparison, On-Screen Text | Document Processing |
| 6 | Receipt/invoice batch → ledger with a planted OCR-trap distractor | document | On-Screen Text | Document Processing |
| 7 | Silent CCTV incident: describe the event from video only (no audio track) | **video-only** | Temporal Localization, Spatial Reasoning | Public Safety & City Ops |
| 8 | Sports tactic call from broadcast video, audio muted | **video-only** | Spatial Reasoning, Temporal Localization | Game QA & Esports |
| 9 | Sign-language / gesture cue detection in a clip | **video-only** | Visual Perception, Temporal Localization | (video base) |
| 10 | Instrument/section identification in an ensemble recording | audio | Music Understanding | Music Coaching |
| 11 | Key/chord-change localization for a cover song | audio | Music Understanding, Temporal Localization | Audio Engineering |
| 12 | Sarcasm / question-vs-statement prosody across speakers | audio | Speech Prosody | Language Learning |
| 13 | Speaker re-identification across two separate recordings | audio | Speaker/Voice Identity, Cross-File | Speaker attribution |
| 14 | "Who did the narrator point at?" deictic reference in a lecture video | audio+video | Reference Resolution | Education & Lecture |
| 15 | Smart-home log + doorbell-cam reconciliation (device event audit) | audio+video | Audio-Visual Alignment | Automation & Smart Devices |
| 16 | Emergency-dispatch audio → structured incident report | audio | Speech Understanding, Non-Speech Audio | Public Safety & City Ops |
| 17 | RTL/non-English subtitle QA (Arabic/Hebrew/CJK) | audio+text | Speech Understanding, On-Screen Text | Subtitling & Localization (+ language coverage, §3.6) |
| 18 | Long-form (>30 min) podcast chaptering with sparse topic shifts | audio | Temporal Localization | Audio Engineering (+ long-form, §3.6) |

Rough target for v2: +20–30 tasks weighted toward image (→ ~30 %+), document (→ ~10), and pure-video (→ ~8–10), plus ≥3 each for the five thinnest capability tags. This both answers 1.2 (clean `view_image` exemplars) and de-skews the modality base.

### 4.3 Verifier / shortcut hardening (do first — cheap, high credibility)
Re-audit the 4 high-risk and the highest-impact medium-risk tasks for: metadata/filename leakage, transcript-only or sparse-frame proxy solutions, and over-loose evaluator thresholds. Targets: `semantic-chaptering`, `b-roll-pool-assignment`, `constant-offset-srt`, `question-statement-intonation`. Add planted distractors / tighten gold tolerance where a proxy currently suffices.

### 4.4 Difficulty calibration audit
Oracle- and human-spot-check the **36 all-baseline-fail** tasks (especially the 5 mean-0.00 ones) to confirm solvability-in-principle and that the verifier isn't over-strict. Reclassify or fix any that are unsolvable as written. Report the headroom honestly (saturation vs. miscalibration).

### 4.5 Feedback → action checklist
- [ ] Same-harness Venn (Pro-MM vs Flash-MM) figure — data ready (§1.1).
- [ ] 3 tool-use case studies (`listen_audio`/`watch_video`/`view_image`) — needs a clean image exemplar (§1.2, §4.2 #1–4).
- [ ] Coarsen fine taxonomy 16→~11; document as a coverage grid (§4.1).
- [ ] +20–30 tasks rebalancing image/document/pure-video and thin capabilities (§4.2).
- [ ] Verifier hardening on the 4 high-risk tasks (§4.3).
- [ ] Calibration audit of the 36 unsolved tasks (§4.4).
- [ ] Adopt the §4.6 media-sourcing policy; build the v2 source-pool shortlist from public-domain archives.

### 4.6 Media sourcing policy for v2 (public-domain real-world archives)

**The v1.0 lesson — separate the two things "synthesis" conflated.** Most of the 105-task suite is *synthesized* in the sense that matters: tasks are authored **gold-by-construction** — the answer is planted at authoring time (a known A/V offset, a seeded edited frame, a controlled distractor set, a fixed gold transcript), so the verifier scores against ground truth we *constructed*, not ground truth we had to guess. That principle is the suite's reliability/scalability backbone and **stays unchanged in v2.**

What was weak in v1.0 was not the construction — it was the **media source pool**. Source clips were pulled from YouTube, which is not redistributable, so the bytes can't ship as benchmark inputs and the source pool was effectively capped by what we could (improperly) borrow. That throttled realism, complexity, and the range of scenarios we could author.

**Two clarifications that scope this section:**
- **We do not generate the media bytes.** Synthesizing the underlying signal (TTS-only audio, generative video/image) is *not* a sourcing strategy for v2: it degrades signal realism, strips the incidental real-world complexity that makes perception hard, and weakens — rather than strengthens — ground-truth reliability. Gold-by-construction operates *on top of* real recorded media, not in place of it.
- **Source by license, not by platform.** The v1.0 mistake generalizes to: we filtered by where the file lived (YouTube) instead of by what we're allowed to redistribute. v2 inverts this — an explicit license allowlist gates intake, and platform is irrelevant.

#### Policy

1. **License allowlist (intake gate).** Accept only: Public Domain / CC0, US-government works (PD by 17 USC §105), and permissive Creative Commons (CC-BY, CC-BY-SA). Reject NC/ND, "all rights reserved," and anything without a verifiable license at the file level. No platform is trusted as a proxy for license.
2. **Provenance is mandatory and gated.** Every ingested file gets a `media.toml` entry with source URL, license tag, license-verification note, and retrieval date *before* it can back a task — same convention as v1.0, but enforced as an intake gate rather than reconciled after the fact.
3. **Realism + complexity come from the source; correctness comes from construction.** Pick source media for authenticity and richness (overlapping speakers, real ambient audio, genuine on-screen text, real temporal structure). Layer the gold-by-construction authoring on top to plant the answerable signal. The media only needs to be realistic, complex, and license-clean — it does not need to *contain* the answer natively.

#### Primary source pool — high-quality public-domain real-world archives

Mapped to the §3.2–§3.3 modality/capability gaps and the §4.2 task candidates:

| Archive | License basis | Modality strengths | Feeds (§4.2) |
|---|---|---|---|
| **Internet Archive / Prelinger Archives** | PD / CC | broadcast, ephemeral film, dashcam, long-form video & audio | #7, #8, #9, #18 |
| **US-government releases** (NASA, NOAA, FOIA bodycam/dashcam, legislative & council recordings, court audio) | PD by 17 USC §105 | authentic incident/ops video & speech, real ambient | #7, #15, #16 |
| **Wikimedia Commons** | CC0 / CC-BY / PD | images, charts/infographics, real-world video | #1, #3, #4 |
| **Mozilla Common Voice** | CC0 | multi-speaker, multilingual speech | #12, #13, #17 |
| **LibriVox / LibriSpeech** | PD | clean long-form narrated speech | #18 |
| **Musopen** | PD | classical / instrument-rich audio | #10, #11 |
| **Freesound** (CC0/CC-BY subset) | CC0 / CC-BY | non-speech audio, ambient, SFX | #16 |
| **Government / institutional open-data document sets** (PD forms, filings, scanned records) | PD | scanned documents, forms | #5, #6 |

#### Secondary — permissive stock as raw components

CC0 stock (Pexels, Pixabay, Coverr) is acceptable **only as license-clean raw material** to be composed/edited (e.g. via `ffmpeg`) into a richer authored input — not shipped as a finished task input on its own, since clean stock is too simple to exercise joint AV/audio/visual reasoning. Prefer the archives above whenever a realistic real-world recording exists.

#### Open risks to track
- **CC-BY/CC-BY-SA attribution carry-through** — redistributed inputs must preserve attribution; budget an `ATTRIBUTIONS`-style ledger for v2 media.
- **Archive provenance depth** — "PD on the archive page" is not always reliable; spot-verify original source/copyright status, especially for older broadcast material.
- **Language/demographic skew (§3.6)** — Common Voice and government archives help non-English / RTL and speaker diversity; weight intake toward them to close that gap deliberately.

---

## Appendix — how to reproduce these numbers
- T-id↔slug map: `task_id`/`task_dir` fields in `paper_results.json`.
- Taxonomy + shortcut risk: `mm-tbench-tasks.xlsx :: Task Intake Board`, columns `Category`, `Meta Category`, `Capability Tags`, `Shortcut Risk`, joined via the T-id map.
- Modality/family: `datasets/mmtb-core/<task>/task.toml :: [metadata.mmtb]`.
- Media: `media-stats-2026-05-07.json`.
- Difficulty/Venn: per-task `reward`/`binary_pass` in `paper_results.json` (24 cells/task).
