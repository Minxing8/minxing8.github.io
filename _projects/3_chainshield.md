---
layout: page
title: ChainShield
description: How vision-language models leak private information through "privacy chains" — and an adversarial image defense that breaks them. WPES @ ACM CCS 2025.
img: assets/img/publication_preview/ChainShield_preview.png
importance: 3
category: published
github: https://github.com/Minxing8/ChainShield
venue: WPES @ CCS 2025
tags: [privacy, vision-language models, adversarial ML]
permalink: /projects/chainshield/
related_publications: false
---

<p class="lead">One harmless-looking answer from a vision-language model rarely hurts. Hundreds of them, stitched together by an agent, can.</p>

**Paper:** _From Privacy Chains to ChainShield: Structured Privacy Risks and Defense in Vision-Language Models_ — **Minxing Liu**, Minh-Ha Le, Niklas Carlsson. 24th Workshop on Privacy in the Electronic Society (WPES @ ACM CCS 2025), pp. 116–133.
[Paper](https://dl.acm.org/doi/10.1145/3733802.3764048) · [PDF]({{ '/assets/pdf/Minxing_ChainShield_camera_ready.pdf' | relative_url }}) · [Code](https://github.com/Minxing8/ChainShield)

<div class="row mt-3">
  <div class="col-sm">
    {% include figure.liquid loading="eager" path="assets/img/publication_preview/ChainShield_preview.png" title="ChainShield" class="img-fluid rounded z-depth-1" zoomable=true %}
  </div>
</div>

## Privacy chains

We introduce **privacy chains**: structured narratives that emerge when an adversary aggregates VLM outputs across many images. Using an off-the-shelf orchestration framework (LangChain), identity-linked answers obtained with both benign and targeted prompts can be compiled into detailed timelines of a person's private behaviour — even when each individual answer looks innocuous.

## Measuring the leakage

We built a privacy-leakage pipeline in a visual question answering setting and evaluated **six open-source VLMs** on three purpose-built datasets — _Celebrity_ (identities and activities), _Car_ (vehicle information) and _Tattoo_ (unique identifying marks). Leakage is substantial and strongly model-dependent, and it appears even for general-purpose questions.

## ChainShield

**ChainShield** is a white-box adversarial defense: it adds targeted, imperceptible perturbations to an image so that the VLM's answers are redirected toward benign alternatives while the image still looks the same to people. It substantially lowers privacy leakage across models and datasets and disrupts the formation of privacy chains.

## Open directions

- Black-box and transferable protection that does not need access to the model's weights.
- Defending against agentic pipelines that combine VLMs with search and memory.
- Standardised benchmarks for compositional (multi-image, multi-turn) privacy leakage.
