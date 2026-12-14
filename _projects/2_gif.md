---
layout: page
title: GIF — Global ID Fusion
description: Identity-consistent multi-player tracking and zero-shot identification in multi-perspective sports broadcasts. WACV 2026 (oral).
img: assets/img/publication_preview/GIF_preview.png
importance: 2
category: published
github: https://github.com/Wojak27/GIF
venue: WACV 2026 · Oral
tags: [multi-object tracking, sports analytics, re-identification]
permalink: /projects/gif/
related_publications: false
---

<p class="lead">Broadcast sports video cuts between cameras every few seconds. How do you keep track of <em>who</em> each player is — across cuts, substitutions and even jersey changes?</p>

**Paper:** _Advancing Player Identification and Tracking with Global ID Fusion (GIF)_ — Karol Wojtulewicz\*, **Minxing Liu**\*, Niklas Carlsson. IEEE/CVF WACV 2026, pp. 7269–7280 (oral). \*Equal contribution.
[Paper](https://openaccess.thecvf.com/content/WACV2026/html/Wojtulewicz_Advancing_Player_Identification_and_Tracking_with_Global_ID_Fusion_GIF_WACV_2026_paper.html) · [Supplementary](https://openaccess.thecvf.com/content/WACV2026/supplemental/Wojtulewicz_Advancing_Player_Identification_WACV_2026_supplemental.pdf) · [Slides](https://wacv.thecvf.com/media/wacv-2026/Slides/304.pdf) · [Code](https://github.com/Wojak27/GIF)

<div class="row mt-3">
  <div class="col-sm">
    {% include figure.liquid loading="eager" path="assets/img/publication_preview/GIF_preview.png" title="GIF" class="img-fluid rounded z-depth-1" zoomable=true %}
  </div>
</div>

## The problem

Rapid motion, occlusions, substitutions and kit changes make identity-consistent tracking hard in sport. Standard multi-object trackers assume a mostly continuous view; in broadcast footage the camera perspective switches constantly, so tracklets fragment and identities get swapped.

## What we did

- **MuPNIT** — a multi-perspective benchmark for tracking and re-identification of basketball players, which explicitly captures appearance shifts across games, teams and jerseys, plus the derived **MuPNIT-ReID** sets.
- **Global ID Fusion (GIF)** — a modular tracking-with-identification framework with three parts: a frame-by-frame **tracking module**, an **ID module** that matches detections against a global identity gallery, and a **global linking module** that re-associates fragmented tracklets through those global IDs. Because identities come from a gallery, GIF can also recognize **unseen players zero-shot**.
- **Five Global-ID metrics** that expose trade-offs in identity stability that HOTA/IDF1 alone do not show.

## Results

GIF achieves state-of-the-art results on MuPNIT, improving **HOTA by 25.3%** and **IDF1 by 79.5%** over OC-SORT, and the paper was selected for an **oral presentation** at WACV 2026.

## What's next

The follow-up question — how to make the identity representation itself robust to appearance change — led directly to [UV-ReID]({{ '/projects/uv-reid/' | relative_url }}).
