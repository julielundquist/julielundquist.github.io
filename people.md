---
layout: default
title: People
---
# People

{% for person in site.data.people %}<article><h2>{{ person.name }}</h2><p>{{ person.position }}</p></article>{% endfor %}

For the existing team and alumni directory, visit the [current group website](https://lundquist.engineering.jhu.edu/).
