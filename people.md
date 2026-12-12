---
layout: default
title: People
---
<link rel="stylesheet" href="{{ '/assets/people.css' | relative_url }}">
<h1>People</h1>
<p>Meet the researchers and alumni of the Lundquist Research Group.</p>
<figure class="team-photo"><img src="{{ '/assets/images/people/conference.webp' | relative_url }}" alt="Researchers gathered outside a university building"><figcaption>Members of our research community together at a conference.</figcaption></figure>
<p><a href="#current">Current research group</a> · <a href="#alumni">Alumni</a> · <a href="#visitors">Former visitors</a></p>
<h2 id="current">Current research group</h2>
{% assign groups = 'pi,scientist,postdoc,graduate,undergraduate' | split: ',' %}
{% assign labels = 'Principal investigator,Research scientists,Postdoctoral researchers,Graduate students,Undergraduate researchers' | split: ',' %}
{% for group in groups %}
{% assign members = site.data.people | where: 'group', group %}
{% if members.size > 0 %}
<h3>{{ labels[forloop.index0] }}</h3>
<div class="people-grid">
{% for person in members %}
<article class="person-card">
{% if person.photo %}<img src="{{ person.photo | relative_url }}" alt="{{ person.name | escape }}" loading="lazy">{% endif %}
<h4>{{ person.name | escape }}</h4><p class="person-role">{{ person.position | escape }}</p>
{% if person.education %}<p>{{ person.education | escape }}</p>{% endif %}
<p>{{ person.bio | escape }}</p>
{% if person.email %}<a href="mailto:{{ person.email }}">Email</a>{% endif %}
{% if person.website %} · <a href="{{ person.website }}">Research profile</a>{% endif %}
</article>
{% endfor %}
</div>
{% endif %}
{% endfor %}
<h2 id="alumni">Alumni</h2>
<p>Research contributions and career paths of former group members. Listed destinations reflect previously reported positions and may have changed.</p>
{% assign groups = 'phd,ms,reu,undergrad_alum,postdoc_alum' | split: ',' %}
{% assign labels = 'PhD alumni,MS alumni,REU alumni,Undergraduate alumni,Former postdoctoral researchers' | split: ',' %}
{% for group in groups %}
{% assign members = site.data.people | where: 'group', group %}
{% if members.size > 0 %}
<h3>{{ labels[forloop.index0] }}</h3>
<div class="alumni-grid">
{% for person in members %}
<article class="alum-card"><h4>{{ person.name | escape }}{% if person.year %} <span>({{ person.year }})</span>{% endif %}</h4><p>{{ person.bio | escape }}</p>{% if person.destination %}<p class="destination">Previously listed destination: {{ person.destination | escape }}</p>{% endif %}</article>
{% endfor %}
</div>
{% endif %}
{% endfor %}
<h2 id="visitors">Former visitors</h2>
{% assign visitors = site.data.people | where: 'group', 'visitor' %}
{% for person in visitors %}<p><strong>{{ person.name | escape }}</strong> — {{ person.bio | escape }}</p>{% endfor %}
<h2>Research community</h2>
<div class="community-grid"><figure><img src="{{ '/assets/images/people/torque.webp' | relative_url }}" alt="Conference attendees at TORQUE 2026" loading="lazy"><figcaption>TORQUE 2026, Bruges</figcaption></figure><figure><img src="{{ '/assets/images/people/oldenburg.webp' | relative_url }}" alt="Visit to the WindLab at Oldenburg" loading="lazy"><figcaption>Visiting WindLab, University of Oldenburg</figcaption></figure></div>
