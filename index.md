---
layout: default
title: Home
---
<section class="hero"><p class="eyebrow">Atmospheric science · Energy systems</p><h1>We explore how the atmosphere shapes energy systems and how energy systems reshape the atmosphere.</h1><p>Observations, numerical modeling and scientific AI, from turbulent eddies to regional weather systems.</p><a class="cta" href="research.html">Explore our research →</a></section>
## Our research
<div class="cards">{% for theme in site.data.research %}<article><h3>{{ theme.title }}</h3><p>{{ theme.description }}</p></article>{% endfor %}</div>
## Julie K. Lundquist
Bloomberg Distinguished Professor of Atmospheric Science and Wind Energy at Johns Hopkins University, with appointments in Mechanical Engineering and Earth and Planetary Sciences and core faculty membership in ROSEI.

<div class="columns"><section><h2>Latest news</h2>{% for post in site.posts limit:3 %}<p><a href="{{ post.url | relative_url }}">{{ post.title }}</a></p>{% else %}<p>News archive: <a href="https://lundquist.engineering.jhu.edu/">existing group website</a>.</p>{% endfor %}</section><section><h2>Recent publications</h2>{% assign papers = site.data.publications | sort: 'year' | reverse %}{% for paper in papers limit:5 %}<p><a href="{{ paper.doi }}">{{ paper.title }}</a></p>{% else %}<p>Publication archive: <a href="https://lundquist.engineering.jhu.edu/">existing group website</a>.</p>{% endfor %}</section></div>
## Meet our team
An interdisciplinary community of atmospheric scientists and engineers. [Meet the group](people.html).
