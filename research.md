---
layout: default
title: Research
---
<link rel="stylesheet" href="{{ '/assets/research.css' | relative_url }}">
<h1>Our research</h1>
<p class="research-lead">We explore how the atmosphere shapes energy systems and how energy systems reshape the atmosphere.</p>
<div class="research-tiles">
{% for theme in site.data.research %}
{% assign figure = theme.figures | first %}
{% assign path = '/research/' | append: theme.id | append: '.html' %}
<a class="research-tile" href="{{ path | relative_url }}"><img src="{% if figure.external %}{{ figure.image | escape }}{% else %}{{ figure.image | relative_url }}{% endif %}" alt="{{ figure.alt | escape }}" loading="lazy"><div><h2>{{ theme.title | escape }}</h2><p>{{ theme.question | escape }}</p><span>Explore research →</span></div></a>
{% endfor %}
</div>
