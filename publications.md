---
layout: default
title: Publications
---
<link rel="stylesheet" href="{{ '/assets/publications.css' | relative_url }}">
<h1>Publications</h1>
<p>Explore publications across Julie Lundquist's research career, including work with current and former group members.</p>
<div class="pub-filters" id="pub-filters" hidden>
<label>Search titles, authors or citations<input id="pub-search" type="search"></label>
<label>Research theme<select id="pub-theme"><option value="">All themes</option><option value="wind-energy">Wind energy meteorology</option><option value="boundary-layer">Boundary-layer physics</option><option value="multiscale-modeling">Multiscale modeling</option><option value="extreme-weather">Extreme weather and energy resilience</option><option value="urban-coastal">Urban and coastal meteorology</option></select></label>
<label>Year<select id="pub-year"><option value="">All years</option></select></label>
<label>Publication type<select id="pub-type"><option value="">All types</option></select></label>
<label>Group member (author matches)<select id="pub-member"><option value="">All members</option></select></label>
<label>Campaign<select id="pub-campaign"><option value="">All campaigns</option></select></label>
<label>First-author role<select id="pub-role"><option value="">All roles</option><option value="supervised">Any recorded supervised role</option></select></label>
<button id="pub-reset" type="button">Clear filters</button>
</div>
<p id="pub-count" aria-live="polite">{{ site.data.publications.size }} publications</p>
<div id="pub-list">
{% for paper in site.data.publications %}{% include publication-card.html paper=paper %}{% endfor %}
</div>
<script src="{{ '/assets/publications.js' | relative_url }}" defer></script>
