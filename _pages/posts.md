---
layout: page
title: Posts
permalink: /posts/
description: Conferences, talks, research visits and paper news.
nav: true
nav_order: 3
---

{% assign posts = site.updates | sort: "date" | reverse %}

<div class="post-grid">
  {% for item in posts %}
    {% include post_card.liquid item=item %}
  {% endfor %}
</div>
