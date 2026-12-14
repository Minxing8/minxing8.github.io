---
layout: page
title: FutureState
description: What should a streaming visual memory keep before it knows the question? Measuring future-task regret — and auditing the oracle that seemed to prove it.
img: assets/img/projects/futurestate/controlled_regret_vs_budget.png
importance: 2
category: experiments
venue: Research notes · 2026
tags: [video understanding, memory, VLMs]
permalink: /projects/futurestate/
---

<p class="lead">Measuring future-task regret in streaming visual memory. The premise held in a controlled world but did not survive a careful audit on a real benchmark.</p>

<blockquote class="block-tip"><p><strong>Note.</strong> This is an internal research project; the code and data are not public. This page shares the questions, findings (including negative ones) and directions.</p></blockquote>

## Motivation

A streaming agent must decide what to write into a bounded memory as observations arrive. Most video-memory work studies retrieval _after_ the question is known. FutureState studies the write step, made before any task is asked, and measures the cost of not knowing:

**future-task regret**, at equal budget B:

$$R_\tau(B) = U_\tau(\text{memory a task-aware writer would keep}) - U_\tau(\text{memory a task-blind writer kept})$$

We report the mean, worst-case and tail (CVaR) of this regret. Success criteria and stop conditions were fixed before any numbers existed: if a little more budget erases regret, or a task-agnostic baseline matches a task-aware writer, the problem does not need a method.

## Approach

- **Two substrates.** (1) A controlled walker environment where four tasks compete for one bottleneck of known size: joint dynamics, identity, appearance detail and control. (2) Real streaming video (StreamingBench, Real-Time Visual Understanding) read by a frozen multimodal model (Qwen3-VL-8B, with Qwen2.5-VL-7B as a second reader).
- **Strict matching.** Every writer gets the same budget (16 frames, 4,096 visual tokens). Task-blind memories are hashed before any question is read. Later stages also assert that no selection uses a frame from after the question.
- **Methods tried.** A learned future-utility scorer, a core-plus-reserve budget split, and a regret-robust writer with per-family utilities and a tail objective. Baselines were uniform, recency, event-based and a published hierarchical streaming memory.

## Key findings

**Tasks compete in the controlled world.** At an 8-dimension bottleneck, each task's own writer beats the others' writers in both directions on 5 of 6 task pairs. The exception is identity vs. appearance, which carry the same information by construction.

**Capacity shrinks regret but never removes it.** Over 4–128 dimensions, mean regret peaks at B=8 (0.076) and falls to 0.017 at B=128. Its bootstrap interval excludes zero at every budget.

<div class="row mt-3">
  <div class="col-sm">
    {% include figure.liquid loading="lazy" path="assets/img/projects/futurestate/controlled_cross_task_utility_matrix.png" class="img-fluid rounded z-depth-1" zoomable=true %}
  </div>
</div>
<div class="caption">Controlled walker world, 8-dimension bottleneck: each task (row) scores best from the memory of its own writer (column). Identity and appearance detail share information by construction.</div>

<div class="row mt-3">
  <div class="col-sm">
    {% include figure.liquid loading="lazy" path="assets/img/projects/futurestate/controlled_regret_vs_budget.png" class="img-fluid rounded z-depth-1" zoomable=true %}
  </div>
</div>
<div class="caption">Future-task regret (mean, max and CVaR, with bootstrap bands) against bottleneck size: it peaks at 8 dimensions and shrinks with capacity, but never reaches zero.</div>

**A reserve for "unexplained" information is a trade, not a rule.** Held-out joint dynamics, the task the others starve, gains steadily as the reserve grows (+0.041 at a 30% core). At that same split, identity loses 0.24 and appearance loses 0.45. Across all 16 held-out conditions the mean effect is −0.070.

**On real video, the regret-robust writer did not beat uniform sampling.** On 100 videos and 500 questions it scored 61.6% vs. 63.1% at 16 frames. It also trailed at 8 frames (58.7 vs 59.7), at 32 frames (61.8 vs 64.5) and with the second reader (47.8 vs 48.2). Its tail regret was worse (CVaR 0.168 vs 0.138). The fitted per-family utility directions were highly aligned (mean cosine 0.84), so a vector utility had little to separate.

**The "oracle" gap was a recency effect.** A 10-video pilot showed a 20–30 point gap between task-known and task-blind writers. An audit found the reference writer read only the question's _timestamp_, which every streaming writer legitimately has. Under a strictly causal protocol:

- plain recency scored 88.2%;
- the best writer that actually reads the question scored 70.2%;
- uniform scored 66.7%.

Even a writer that knows the question from the first frame loses to recency by 18.0 points [−22.6, −13.3]. Its bounded online selection matched hindsight selection on all 500 questions. The pre-registered equivalence gate therefore **closed**: the one-sided 95% upper bound on the value of the question is −13.9 points, against a 3-point margin.

<div class="row mt-3">
  <div class="col-sm">
    {% include figure.liquid loading="lazy" path="assets/img/projects/futurestate/realvideo_causal_gate.png" class="img-fluid rounded z-depth-1" zoomable=true %}
  </div>
</div>
<div class="caption">Strict causal prefix, matched 16-frame budget on StreamingBench: plain recency beats every question-aware writer. Redrawn from the project's gate analysis.</div>

**This benchmark rarely needs long-range memory.** We held the budget at 16 frames and widened only the window they are drawn from. Accuracy falls at every step: 87.6% (8 s), 87.6% (16 s), 85.4% (32 s), 79.6% (64 s), 76.4% (128 s) and 72.4% over the whole prefix. An 8-second window answers 438 of 500 questions; only 4 need evidence older than about a minute.

<div class="row mt-3">
  <div class="col-sm">
    {% include figure.liquid loading="lazy" path="assets/img/projects/futurestate/realvideo_evidence_horizon.png" class="img-fluid rounded z-depth-1" zoomable=true %}
  </div>
</div>
<div class="caption">Fixing the budget at 16 frames and widening the window they are drawn from lowers accuracy at every step; 438 of 500 questions are answerable from the last 8 seconds.</div>

## What we learned

- **The premise holds in principle but was not shown in practice.** Not knowing the task has a real cost that capacity does not remove in a controlled setting. On this benchmark it is not the bottleneck.
- **Our methods did not work at scale.** The reserve helps only when the unseen task needs exactly what the seen tasks discard.
- **Measure the evidence horizon first.** A benchmark where 88% of questions are answerable from the last eight seconds cannot tell long-horizon memory apart from recency.
- **The question adds little on top of recency.** A per-question hindsight best-of over strategies reaches 94.1%, under 6 points above recency. Question-aware strategies add only +2.1 points to that best-of, from 7 of 339 questions.
- **Audit your oracles.** The biggest correction came from checking what the privileged writer actually read.

## Future directions

- Revisit the question on data with _measured_ long-range evidence, using the horizon sweep to select or build it.
- Treat strategy selection (recency vs. coverage) as a cheap alternative to question-conditioned writing.
- On real video, protect information that likely future tasks tend to discard, rather than relying on generic diversity.
- Reuse the strict causal protocol, the margin-based equivalence test and the offline selection audit.

## Status

Concluded in its current form after three stages, sealed in September 2026. The pre-registered gate closed on this benchmark, and the long-range question remains open. Code is private.
