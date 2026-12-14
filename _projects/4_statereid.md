---
layout: page
title: StateReID
description: Should re-identification treat identity as an accumulated memory? A pre-registered study of what to remember about a person — with an honest negative result.
img: assets/img/projects/statereid/headroom_vs_learned_choice.png
importance: 1
category: experiments
venue: Research notes · 2026
tags: [re-identification, memory, long-horizon]
permalink: /projects/statereid/
---

<p class="lead">What should a re-identification system remember about a person, and can it tell which memory to trust right now?</p>

<blockquote class="block-tip"><p><strong>Note.</strong> This is an internal research project; the code and data are not public. This page shares the questions, findings (including negative ones) and directions.</p></blockquote>

## Motivation

Person re-identification usually compares one embedding per image. Over long horizons, people change clothes, cameras and occlusion, so it may be better to treat identity as a **state** accumulated over many observations: deciding what to write, what to let decay, and what to read back for a given query.

Before building such a memory, we asked whether the phenomenon that would justify it exists in real data:

> The best thing to remember about a person depends on the situation the next observation arrives in.

If one memory wins everywhere, there is nothing to route. Every diagnostic was designed so that it could return that answer.

## Approach

- **Identity-state retrieval.** A query ranks identities, each represented by a memory built from its history. The query's own outfit can be isolated ("seen") or removed ("unseen") from that memory, so the appearance condition is controlled exactly.
- **Memories and evidence channels.** From naive (latest, mean, keep everything) through multi-prototype and per-outfit memories to ones that keep only what survives a person's outfit changes; later, individual evidence _channels_ (body regions, dense features, whole-body, gait and face experts).
- **Benchmarks.** LTCC, PRCC, CCVID and MEVID (clothes-changing), an occlusion benchmark, and CHIRLA for a months-long horizon. We recovered chronologies the releases do not expose: MEVID capture dates and a one-year re-capture inside CCVID.
- **Pre-registered go/no-go rules.** Learned components start at the best fixed baseline, are cross-fitted by identity, and carry bootstrap intervals over identities.

## Key findings

**1. The heterogeneity is real and large.** The winning memory changes with the situation on **5 of 5** benchmarks. Picking the best evidence channel per query would be worth **18–24 rank-1 points** under a change of clothes.

<div class="row mt-3">
  <div class="col-sm">
    {% include figure.liquid loading="lazy" path="assets/img/projects/statereid/memory_crossover_ltcc.png" class="img-fluid rounded z-depth-1" zoomable=true %}
  </div>
</div>
<div class="caption">On LTCC, which identity memory wins depends on the situation (clean or occluded query, outfit seen or unseen). Cells show rank-1 relative to the situation's average memory.</div>

**2. Hand-named situations explain almost none of it.** Routing on observable situation labels (camera shift, visibility, score margin) gained at most **1.42** rank-1 points, a median **5%** of the per-query headroom.

**3. No learned reader converted it into accuracy.** A router over summary statistics gained significantly on 0 of 12 settings; a gated reader over evidence channels on 2 of 12 (with 1 significant loss); an attention reader over the stored observations on 0 of 8.

**4. Adding new experts made utility _predictable_, but it still did not convert.** A follow-up stage added whole-body, dense, gait and face experts, some able to abstain. Whether a channel would help became predictable (AUROC **0.83–0.96** on 7 of 9 settings; significant increment over baseline observables in **6 of 9**). Yet the learned combination beat the best single channel in **0 of 9** settings and was significantly _worse_ in **5**. Mean headroom recovered was −0.39, against a pre-registered bar of +0.25.

<div class="row mt-3">
  <div class="col-sm">
    {% include figure.liquid loading="lazy" path="assets/img/projects/statereid/headroom_vs_learned_choice.png" class="img-fluid rounded z-depth-1" zoomable=true %}
  </div>
</div>
<div class="caption">Per benchmark and condition: the best single evidence channel, a learned utility-based choice, and the per-query oracle. The grey bar is headroom that no learned choice recovered.</div>

<div class="row mt-3">
  <div class="col-sm">
    {% include figure.liquid loading="lazy" path="assets/img/projects/statereid/utility_predictability_auroc.png" class="img-fluid rounded z-depth-1" zoomable=true %}
  </div>
</div>
<div class="caption">Whether a channel will help on a query becomes predictable (high AUROC) as observables are added — yet acting on those predictions never beat the best single channel.</div>

**5. Over long gaps, it is the clothes, not the calendar.** In CCVID, eight test identities were re-captured about a year later. Across that gap, a clothes-changing re-id model's rank-1 drops from **95.8%** within a session to **30.2%** (96 cross-year queries). For generic encoders, the same person a year later in new clothes looks about as similar as a _different_ person. Whole-body structural evidence held up best: across the year it still ranked the right person first **62.5%** of the time, against **25.0%** for appearance. On CHIRLA it stayed roughly flat (0.42–0.58) over gaps of about six weeks to four months, while appearance channels sat below 0.25.

<div class="row mt-3">
  <div class="col-sm">
    {% include figure.liquid loading="lazy" path="assets/img/projects/statereid/year_vs_outfit_similarity_ccvid.png" class="img-fluid rounded z-depth-1" zoomable=true %}
  </div>
</div>
<div class="caption">Mean same-person similarity on CCVID, split by same day vs. about a year apart and same vs. new outfit, across five encoders. For generic encoders, a year later in new clothes looks almost like a different person.</div>

**6. Smaller, solid results.**

- The best channel also depends on how many frames are pooled: on CCVID it switches to whole-body at the second frame, and eight frames are worth about 7.6 rank-1 points.
- A benchmark's nominal span is not its identities' span: MEVID covers 72 days, but no same-identity pair is more than 8 days apart.
- On detector-cropped surveillance video, silhouette shape and gait carry almost no identity signal even after pipeline fixes; on CCVID they clearly do.

## What we learned

- **Phenomenon yes, method no.** Situations really do prefer different identity evidence, and the ceiling is large; but nothing we built could tell, from deployable observations, which evidence to trust well enough to beat the best single channel.
- **Predictability is not usefulness.** A predictor that scores 0.9 AUROC on "will this channel help?" can still lose accuracy when it acts on those predictions. Much of the signal restates the observable score margin, which a fixed channel already exploits; we gate on retrieval gain, not prediction scores.
- **Making it safe is not making it useful.** A confidence gate on an accumulated identity belief removed about 99% of the harm. It did not turn the belief into a gain.
- **Audit the benchmark before the model.** A hidden one-year split in CCVID and the 8-day ceiling inside MEVID came from data forensics, not modelling.

## Future directions

- **Longer horizons on more people**, to measure decay rates rather than orderings; a dozen re-captured identities establish the effect but cannot characterise it.
- **Training structural channels in-domain**, for example gait on surveillance video, to separate "no signal in the data" from domain gap and segmentation quality.
- **New information, not new estimators.** The negative rules out a class of routers over these observables; progress likely needs new evidence (temporal context, multi-view geometry, explicit appearance-change cues), not a bigger model over the same inputs.

## Status

Research project, **concluded** (2026). Both stages are complete and archived; every number regenerates from a run registry. The routing method line is closed as a negative result. The findings on evidence survival, observability versus utility, and benchmark chronology are retained.
