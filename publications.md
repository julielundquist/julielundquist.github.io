---
layout: default
title: Publications
---
<link rel="stylesheet" href="{{ '/assets/publications.css' | relative_url }}">
<h1>Publications</h1>
<p>Explore publications across Julie Lundquist's research career, including work with current and former group members.</p>
<div class="pub-filters" id="pub-filters" hidden>
<label>Search titles, authors or citations<input id="pub-search" type="search"></label>
<label>Research theme<select id="pub-theme"><option value="">All themes</option><option value="wind-energy">Wind energy meteorology</option><option value="boundary-layer">Boundary-layer physics</option><option value="multiscale-modeling">Multiscale modeling</option><option value="extreme-weather">Extreme weather and energy resilience</option><option value="urban-coastal">Urban and coastal meteorology</option><option value="scientific-ai">Scientific AI</option></select></label>
<label>Year<select id="pub-year"><option value="">All years</option></select></label>
<label>Publication type<select id="pub-type"><option value="">All types</option></select></label>
<label>Group member (preliminary matches)<select id="pub-member"><option value="">All members</option></select></label>
<label>Campaign<select id="pub-campaign"><option value="">All campaigns</option></select></label>
<button id="pub-reset" type="button">Clear filters</button>
</div>
<p id="pub-count" aria-live="polite">{{ site.data.publications.size }} publications</p>
<div id="pub-list">
{% for paper in site.data.publications %}
<article class="pub-record" data-year="{{ paper.year }}" data-type="{{ paper.type | escape }}" data-themes="{{ paper.themes | join: '|' | escape }}" data-members="{{ paper.members | join: '|' | escape }}" data-campaigns="{{ paper.campaigns | join: '|' | escape }}">
<p class="pub-meta">{{ paper.year }} · {{ paper.type | escape }}{% if paper.status != 'Published (CV)' %} · {{ paper.status | escape }}{% endif %}</p>
<p class="pub-citation">{{ paper.citation | escape }}</p>
{% if paper.url and paper.url != '' %}<a href="{{ paper.url | escape }}">Publication link</a>{% elsif paper.doi and paper.doi != '' %}<a href="{{ paper.doi | escape }}">Publication link</a>{% endif %}
</article>
{% endfor %}
</div>
<script src="{{ '/assets/publications.js' | relative_url }}" defer></script>
