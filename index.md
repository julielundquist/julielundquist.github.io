---
layout: default
title: Home
---
<div class="research-panorama" aria-label="Research in modeling, observations and collaboration">
  <figure class="panorama-model"><img src="{{ '/assets/images/wind-fields.webp' | relative_url }}" alt="Comparison of high-resolution and coarse-resolution wind speed fields over offshore wind turbine locations"><figcaption>Modeling atmospheric flows</figcaption></figure>
  <figure><img src="{{ '/assets/images/baltimore-lidar.webp' | relative_url }}" alt="Scanning lidar on a rooftop overlooking Baltimore Harbor"><figcaption>Observing the atmosphere</figcaption></figure>
  <figure><img src="{{ '/assets/images/group.webp' | relative_url }}" alt="Research group members together outdoors"><figcaption>Working together</figcaption></figure>
</div>
<section class="hero"><p class="eyebrow">Atmospheric science · Energy systems</p><h1>We explore how the atmosphere shapes energy systems and how energy systems reshape the atmosphere.</h1><p>Observations, numerical modeling and scientific AI, from turbulent eddies to regional weather systems.</p><a class="cta" href="research.html">Explore our research →</a></section>
## Our research
<div class="cards">{% for theme in site.data.research %}<article><h3>{{ theme.title }}</h3><p>{{ theme.description }}</p></article>{% endfor %}</div>
## Julie K. Lundquist
Bloomberg Distinguished Professor of Atmospheric Science and Wind Energy at Johns Hopkins University, with appointments in Mechanical Engineering and Earth and Planetary Sciences and core faculty membership in ROSEI.

<div class="columns"><section><h2>Latest news</h2>{% for post in site.posts limit:3 %}<p><a href="{{ post.url | relative_url }}">{{ post.title }}</a></p>{% else %}<p>News archive: <a href="https://lundquist.engineering.jhu.edu/">existing group website</a>.</p>{% endfor %}</section><section><h2>Recent publications</h2>{% assign papers = site.data.publications %}{% for paper in papers limit:5 %}<p>{% assign pub_link = paper.url | default: paper.doi %}{% if pub_link and pub_link != '' %}<a href="{{ pub_link | escape }}">{{ paper.title | escape }}</a>{% else %}{{ paper.title | escape }}{% endif %} ({{ paper.year }})</p>{% else %}<p>Publication archive: <a href="https://lundquist.engineering.jhu.edu/">existing group website</a>.</p>{% endfor %}</section></div>
## Meet our team
An interdisciplinary community of atmospheric scientists and engineers. [Meet the group](people.html).
