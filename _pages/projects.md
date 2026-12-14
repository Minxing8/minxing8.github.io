---
layout: page
title: Projects
permalink: /projects/
description: Code from our published papers, and research experiments I find interesting — including the ones that didn't work.
nav: true
nav_order: 2
display_categories: [published, experiments]
horizontal: false
---

{% assign category_titles = "published:Published work|experiments:Research experiments" | split: "|" %}
{% assign category_blurbs = "published:Papers with open-source code and models.|experiments:Pre-registered studies and tooling. Code and data stay private; findings, figures and future directions are shared here — negative results included." | split: "|" %}

<div class="projects">
{% for category in page.display_categories %}
  {% assign heading = category %}
  {% assign blurb = "" %}
  {% for t in category_titles %}{% assign kv = t | split: ":" %}{% if kv[0] == category %}{% assign heading = kv[1] %}{% endif %}{% endfor %}
  {% for t in category_blurbs %}{% assign kv = t | split: ":" %}{% if kv[0] == category %}{% assign blurb = kv[1] %}{% endif %}{% endfor %}
  <section class="project-section reveal" id="{{ category }}">
    <div class="section-head">
      <h2 class="section-title">{{ heading }}</h2>
      <p class="section-sub">{{ blurb }}</p>
    </div>
    {% assign categorized_projects = site.projects | where: "category", category | sort: "importance" %}
    <div class="project-grid">
      {% for project in categorized_projects %}
        {% include projects.liquid %}
      {% endfor %}
    </div>
  </section>
{% endfor %}
</div>
