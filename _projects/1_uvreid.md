---
layout: page
title: UV-ReID
description: Canonical human-texture pretraining that turns frozen DINOv2 features into robust person re-identification descriptors. WACV 2027.
img: assets/img/projects/uvreid/fig1_overview.png
importance: 1
category: published
github: https://github.com/Minxing8/UV-ReID
venue: WACV 2027
tags: [re-identification, self-supervised, 3D human]
permalink: /projects/uv-reid/
related_publications: false
---

<p class="lead">Can learning to <em>reconstruct</em> a person in a canonical body space teach a model to <em>recognize</em> them under clothing changes, partial views and new cameras?</p>

**Paper:** _UV-ReID: Canonical Texture Pretraining for Robust Person Re-Identification_ — Karol Wojtulewicz\*, **Minxing Liu**\*, Josef Bengtson, Niklas Carlsson. IEEE/CVF WACV 2027 (Algorithms Track). \*Equal contribution.
[Code](https://github.com/Minxing8/UV-ReID) · [Checkpoints](https://huggingface.co/Nikoaijoint/UV-ReID)

<div class="row mt-3">
  <div class="col-sm">
    {% include figure.liquid loading="eager" path="assets/img/projects/uvreid/fig1_overview.png" title="UV-ReID overview" class="img-fluid rounded z-depth-1" zoomable=true %}
  </div>
</div>
<div class="caption">Overview: a lightweight UV-aligned transformer maps frozen DINOv2 features onto a 32×32 canonical grid that follows the UV parameterization of the human body.</div>

## The idea

Large self-supervised models such as DINOv2 give excellent generic features, but person re-identification (ReID) breaks them in exactly the cases that matter: people change clothes, are seen partially, strike unusual poses, or are captured from drones instead of street cameras.

UV-ReID uses **human UV-texture reconstruction as label-free pretraining**. Trained on synthetic multi-view humans, a small (11M-parameter) UV-aligned transformer learns to organize DINOv2 features into **pose-normalized, body-surface-aligned descriptors**. At inference the texture decoder is thrown away — no SMPL fitting, no pose estimation, no body-part inputs, just the image.

<div class="row mt-3">
  <div class="col-sm">
    {% include figure.liquid loading="lazy" path="assets/img/projects/uvreid/fig2_uv_decoder.png" title="UV decoder" class="img-fluid rounded z-depth-1" zoomable=true %}
  </div>
</div>
<div class="caption">During training only, the UV decoder predicts a texture flow, an RGB map and a fusion mask that combine into the final UV texture.</div>

## How it is trained

1. **Canonical texture pretraining** on a large synthetic multi-view human dataset: every predicted UV texture is rendered and supervised from several viewpoints. A second stage feeds degraded inputs (blur, noise, JPEG, pixelation, close crops) while keeping clean targets, so the model learns to complete the body from partial evidence.
2. **ReID fine-tuning** with standard identity losses plus multi-view texture objectives that preserve the canonical structure. A text-conditioned **Multi-Space Multi-View loss** extends the formulation to multimodal and cross-domain settings.

<div class="row mt-3">
  <div class="col-sm">
    {% include figure.liquid loading="lazy" path="assets/img/projects/uvreid/fig4_msmv_loss.png" title="Multi-Space Multi-View loss" class="img-fluid rounded z-depth-1" zoomable=true %}
  </div>
</div>
<div class="caption">The Multi-Space Multi-View loss aligns a text-conditioned gallery embedding with the query embedding, with a second query view providing multi-view supervision.</div>

## Takeaways

- Across **cloth-changing, video, sports and UAV / cross-platform** benchmarks, UV-ReID is competitive with specialized methods and reaches state-of-the-art results in several settings, while training only an 11M-parameter module on top of frozen DINOv2.
- Ablations show that canonical texture pretraining, UV spatial structure and multi-view supervision **each** strengthen the representation.
- Cross-dataset transfer shows the descriptor is not tied to a single benchmark protocol — reconstruction in a canonical body space is a transferable pretraining signal for ReID.

## Where this could go next

- Scaling the synthetic pretraining data and the backbone, and testing whether the same canonical space helps tracking and retrieval beyond ReID.
- Using the decodable UV space for interpretability: visualizing _which_ body regions an identity match relies on.
- Combining canonical appearance with temporal cues (gait, motion) for long-horizon identity.
