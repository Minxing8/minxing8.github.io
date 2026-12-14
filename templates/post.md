---
title: "__TITLE__"
date: __DATE__
description: One-sentence summary. Shown on the card on the homepage and the Posts page.
cover: assets/img/posts/__STEM__/cover.jpg
tags: [conference]
permalink: /posts/__YEAR__/__SLUG__/
---

<!-- Photos: put them in assets/img/posts/__STEM__/ (scripts/add_images.py does the resizing).
     Delete the blocks you don't need. -->

<!-- One wide photo -->
<div class="row mb-2">
  <div class="col-12">
    {% include figure.liquid loading="eager" path="assets/img/posts/__STEM__/cover.jpg" title="__TITLE__" class="img-fluid rounded shadow-sm" %}
  </div>
</div>

<!-- Two photos side by side -->
<div class="row g-3 mb-2 mt-2">
  <div class="col-md-6">
    {% include figure.liquid loading="eager" path="assets/img/posts/__STEM__/photo1.jpg" class="img-fluid rounded shadow-sm" %}
  </div>
  <div class="col-md-6">
    {% include figure.liquid loading="eager" path="assets/img/posts/__STEM__/photo2.jpg" class="img-fluid rounded shadow-sm" %}
  </div>
</div>
<div class="caption">Caption for the photos above.</div>

Write the post here. Markdown works: **bold**, _italic_, [links](https://example.com), lists, etc.
