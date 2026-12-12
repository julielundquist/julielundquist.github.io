---
layout: default
title: Publications
---
# Publications

<label for="search">Search publications</label><input id="search" type="search" placeholder="Title, author, year or topic">
<div id="papers">{% assign papers = site.data.publications | sort: 'year' | reverse %}{% for paper in papers %}<article class="paper"><strong>{{ paper.title }}</strong><p>{{ paper.authors }} ({{ paper.year }}). {{ paper.journal }}. <a href="{{ paper.doi }}">DOI</a></p><small>{{ paper.topic }}</small></article>{% else %}<p>The publication database has not yet been imported. See the <a href="https://lundquist.engineering.jhu.edu/">existing group website</a>.</p>{% endfor %}</div>
<script>document.getElementById('search').addEventListener('input',e=>{document.querySelectorAll('.paper').forEach(p=>p.hidden=!p.textContent.toLowerCase().includes(e.target.value.toLowerCase()))});</script>
