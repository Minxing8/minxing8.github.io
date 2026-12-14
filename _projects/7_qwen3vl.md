---
layout: page
title: Qwen3-VL as a Research Instrument
description: Scalable batch-VQA tooling for Qwen3-VL, plus a zero-shot test of whether a vision-language model can tell two athletes apart.
img: assets/img/projects/qwen3vl/id_verifier_answers.png
importance: 4
category: experiments
github: https://github.com/Minxing8/qwen3vl-vqa/tree/local
venue: Open-source tooling · 2026
tags: [VLMs, VQA, identity association]
permalink: /projects/qwen3vl/
---

<p class="lead">Open vision-language models are increasingly used as annotators and zero-shot judges. What does it take to run them at scale, and where do their judgments break?</p>

Open VLMs such as Qwen3-VL-8B-Instruct are now used to code images for social-science studies, to write descriptions of people for re-identification benchmarks, and as zero-shot verifiers. At tens of thousands of images this needs reproducible prompts, parseable output, multi-GPU throughput and a clear view of failure modes. My fork of the official Qwen3-VL repository adds that tooling and a set of probing experiments.

## What I built

- **Batch image and video VQA runners.** A single-GPU and a multi-GPU (`torchrun`/NCCL) image runner that shards images across ranks, writes per-rank results, merges them at a barrier and logs empty answers; a video runner with frame-rate and pixel-budget control. Optionally, each answer gets a confidence score (geometric-mean token probability).
- **Structured-output prompting.** Versioned prompt codebooks that ask for **strict JSON** (label, confidence, reason), plus a reformatting step that produces flat tables with empty review columns so human coders can audit the model side by side. On a 100-image pilot, **1,099 of 1,100** answers parsed as valid JSON without repair.
- **Clothing-free person descriptions for ReID.** A generator that describes only stable physical traits (build, proportions, hair, posture) and deliberately leaves out clothing — run at scale on standard ReID benchmarks (≈61k Market-1501 and ≈126k MSMT17 images).
- **An identity-association study** on sports-player crops, below.

## Can a VLM tell two players apart?

On the MuPNIT-ReID test split (51 players, ~95k crops), Qwen3-VL-8B was asked zero-shot whether two crops show the same player, answering _Yes_, _No_ or _Uncertain_.

| Probe                       | "Same" answers       | Notes                             |
| --------------------------- | -------------------- | --------------------------------- |
| Same player, same game      | 89.1%                | 1,000 pairs                       |
| Same player, different game | 67.1%                | 1,000 pairs; 11.5% Uncertain      |
| Different players           | 17.9% (false accept) | 1,000 pairs; 14.1% Uncertain      |
| Pairwise overall            | 82.7% accuracy       | Uncertain answers (9.7%) excluded |

<div class="row mt-3">
  <div class="col-sm">
    {% include figure.liquid loading="eager" path="assets/img/projects/qwen3vl/id_verifier_answers.png" class="img-fluid rounded z-depth-1" zoomable=true %}
  </div>
</div>
<div class="caption">Answer distribution of the zero-shot verifier. Accuracy is high within a game, falls when the outfit/game changes, and roughly 18% of different-player pairs are still accepted.</div>

Two alternatives did worse or covered little:

- **Text identity profiles.** Having the model first write a text "profile" of each player and then match crops against it led to many abstentions (47% Uncertain with single-game profiles; 72% when told to ignore clothing) and weak specificity.
- **Jersey OCR** is a **high-precision, low-coverage** cue: different players produced identical readings in only 2.2% of pairs, but the same player matched in under 20% of pairs because numbers are often not visible.

<div class="row mt-3">
  <div class="col-sm">
    {% include figure.liquid loading="lazy" path="assets/img/projects/qwen3vl/ocr_match_rate.png" class="img-fluid rounded z-depth-1" zoomable=true %}
  </div>
</div>
<div class="caption">Exact-match rate of jersey text read by Qwen3-VL, by pair type (1,000 pairs per condition).</div>

## Lessons

- **The model judges identity largely by outfit.** The same player in a different game gets 22 points fewer "same" answers, and about one in six different-player pairs is still accepted.
- **Free-text profiles are a lossy bottleneck.** Without clothing, the model has few appearance cues it trusts and falls back to "Uncertain".
- **Letting the model abstain helps** — it turns silent errors into countable deferrals, which is useful for triage.
- **Engineering matters as much as prompting.** Strict JSON made output nearly fully machine-readable; pixel budgets change answers; slow ranks trip NCCL timeouts; real image dumps contain mislabeled and empty files.

## Future directions

- Calibrate the confidence scores against human labels, and report per-dimension human–model agreement before full-scale annotation.
- Combine cues for identity association: visual pairwise verification, OCR as a high-precision anchor, and abstention as a deferral signal.
- Light supervised fine-tuning to test whether a small amount of labelled data removes the reliance on outfit.

**Code:** [github.com/Minxing8/qwen3vl-vqa](https://github.com/Minxing8/qwen3vl-vqa/tree/local) (branch `local`) · built on [QwenLM/Qwen3-VL](https://github.com/QwenLM/Qwen3-VL)
