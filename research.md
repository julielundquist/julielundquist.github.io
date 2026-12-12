---
layout: default
title: Research
---
# Research

<div class="cards">{% for theme in site.data.research %}<article><h2>{{ theme.title }}</h2><p>{{ theme.description }}</p></article>{% endfor %}</div>
