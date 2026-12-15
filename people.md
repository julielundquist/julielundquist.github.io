---
layout: default
title: People
---
<link rel="stylesheet" href="{{ '/assets/people.css' | relative_url }}">
<h1>People</h1>
<p>Meet the researchers and alumni of the Lundquist Research Group.</p>
<figure class="team-photo">
  <img src="{{ '/assets/images/people/group-april-2025.jpg' | relative_url }}"
       alt="Members of the Lundquist Research Group gathered outdoors">
  <figcaption>
    Lundquist Research Group, April 2025.
  </figcaption>
</figure>
<p><a href="#current">Current research group</a> · <a href="#alumni">Alumni</a> · <a href="#visitors">Former visitors</a></p>
<h2 id="current">Current research group</h2>
{% assign groups = 'pi,scientist,postdoc,graduate,undergraduate' | split: ',' %}
{% assign labels = 'Principal investigator,Research scientists,Postdoctoral researchers,Graduate students,Undergraduate researchers' | split: ',' %}
{% for group in groups %}
{% assign members = site.data.people | where: 'group', group %}
{% if members.size > 0 %}
<h3>{{ labels[forloop.index0] }}</h3>
{% assign featured = false %}
{% if group == 'pi' or group == 'scientist' or group == 'postdoc' %}{% assign featured = true %}{% endif %}
<div class="people-grid{% if featured %} featured-grid{% endif %}">
{% for person in members %}
{% assign profile = nil %}{% if person.profile_id %}{% assign profile = site.people | where: 'person_id', person.profile_id | first %}{% endif %}
<article class="person-card{% if featured %} featured-person{% endif %}" id="{{ person.name | slugify }}">
<div class="person-portrait">
{% if person.photo and person.photo != '' %}
{% if profile %}<a class="profile-photo-link" href="{{ profile.url | relative_url }}" aria-label="Profile of {{ person.name | escape }}">{% endif %}<img src="{{ person.photo | relative_url }}" alt="{{ person.name | escape }}" loading="lazy">{% if profile %}</a>{% endif %}
{% else %}
<div class="portrait-placeholder" role="img" aria-label="No portrait available"><svg viewBox="0 0 80 80" width="64" height="64" aria-hidden="true"><circle cx="40" cy="26" r="14" fill="currentColor"/><path d="M12 72c0-36 56-36 56 0z" fill="currentColor"/></svg></div>
{% endif %}
</div>
<div class="person-details">
<h4>{% if profile %}<a class="profile-name" href="{{ profile.url | relative_url }}">{% endif %}{{ person.name | escape }}{% if profile %}</a>{% endif %}</h4><p class="person-role">{{ person.position | escape }}</p>
{% if person.education %}<p class="person-education">{{ person.education | escape }}</p>{% endif %}
{% if person.period %}<p class="person-education">{{ person.period | escape }}</p>{% endif %}
{% if person.institution %}<p class="person-education"><strong>Home institution:</strong> {{ person.institution | escape }}</p>{% endif %}
{% if person.bio %}<p>{{ person.bio | escape }}</p>{% endif %}
{% if person.email or person.website %}<p class="person-links">{% if person.email %}<a href="mailto:{{ person.email | escape }}">Email</a>{% endif %}{% if person.email and person.website %} · {% endif %}{% if person.website %}<a href="{{ person.website | escape }}">External profile</a>{% endif %}</p>{% endif %}
{% if profile %}<p class="person-links"><a href="{{ profile.url | relative_url }}">Individual research profile →</a></p>{% endif %}
{% if person.research_images and person.research_images.size > 0 %}
<div class="person-research"><h5>Research highlights</h5><div class="research-gallery">
{% for figure in person.research_images %}
{% if figure.image and figure.image != '' %}
<figure><a href="{{ figure.image | relative_url }}" aria-label="View full-size image: {{ figure.caption | default: person.name | escape }}"><img src="{{ figure.image | relative_url }}" alt="{{ figure.alt | default: figure.caption | default: person.name | escape }}" loading="lazy"></a>
{% if figure.caption or figure.link %}<figcaption>{{ figure.caption | escape }}{% if figure.link %} <a href="{{ figure.link | escape }}">Related research</a>{% endif %}</figcaption>{% endif %}</figure>
{% endif %}
{% endfor %}
</div></div>
{% endif %}
</div>
</article>
{% endfor %}
</div>
{% endif %}
{% endfor %}
<h2 id="alumni">Alumni</h2>
<p>Our alumni contribute to atmospheric science, renewable energy, and related fields across academia, national laboratories, industry, and government.</p>
{% assign groups = 'phd,ms,reu,undergrad_alum,postdoc_alum' | split: ',' %}
{% assign labels = 'PhD alumni,MS alumni,REU alumni,Undergraduate alumni,Former postdoctoral researchers' | split: ',' %}
{% for group in groups %}
{% assign members = site.data.people | where: 'group', group %}
{% if members.size > 0 %}
<h3>{{ labels[forloop.index0] }}</h3>
<div class="alumni-grid">
{% for person in members %}
{% assign profile = nil %}{% if person.profile_id %}{% assign profile = site.people | where: 'person_id', person.profile_id | first %}{% endif %}
{% assign current_match = false %}
{% assign same_name = site.data.people | where: 'name', person.name %}
{% for member in same_name %}{% if member.group == 'pi' or member.group == 'scientist' or member.group == 'postdoc' or member.group == 'graduate' or member.group == 'undergraduate' %}{% assign current_match = member %}{% endif %}{% endfor %}
<article class="alum-card">
<div class="alum-portrait">
{% if person.photo and person.photo != '' %}
{% if profile %}<a class="profile-photo-link" href="{{ profile.url | relative_url }}" aria-label="Profile of {{ person.name | escape }}">{% endif %}<img src="{{ person.photo | relative_url }}" alt="{{ person.name | escape }}" loading="lazy">{% if profile %}</a>{% endif %}
{% else %}
<div class="portrait-placeholder" role="img" aria-label="No portrait available"><svg viewBox="0 0 80 80" width="64" height="64" aria-hidden="true"><circle cx="40" cy="26" r="14" fill="currentColor"/><path d="M12 72c0-36 56-36 56 0z" fill="currentColor"/></svg></div>
{% endif %}
</div>
<h4>{% if profile %}<a class="profile-name" href="{{ profile.url | relative_url }}">{% endif %}{{ person.name | escape }}{% if profile %}</a>{% endif %}{% if person.year %} <span>({{ person.year }})</span>{% endif %}</h4>{% if person.period %}<p class="person-education">{{ person.period | escape }}</p>{% endif %}
{% if person.institution %}<p class="person-education"><strong>Home institution:</strong> {{ person.institution | escape }}</p>{% endif %}
{% if person.bio %}<p>{{ person.bio | escape }}</p>{% endif %}{% if person.thesis %}<p><strong>Dissertation:</strong> {% if person.thesis_url %}<a href="{{ person.thesis_url | escape }}">{{ person.thesis | escape }}</a>{% else %}{{ person.thesis | escape }}{% endif %}</p>{% endif %}{% if person.destination %}<p class="destination">Career destination: {{ person.destination | escape }}</p>{% endif %}{% if profile %}<p><a href="{{ profile.url | relative_url }}">Individual research profile →</a></p>{% endif %}{% if current_match %}<p><a href="#{{ current_match.name | slugify }}">Current group profile</a></p>{% endif %}</article>
{% endfor %}
</div>
{% endif %}
{% endfor %}
<h2 id="visitors">Former visitors</h2>
{% assign visitors = site.data.people | where: 'group', 'visitor' %}
<div class="alumni-grid">
{% for person in visitors %}
{% assign profile = nil %}{% if person.profile_id %}{% assign profile = site.people | where: 'person_id', person.profile_id | first %}{% endif %}
<article class="alum-card">
<div class="alum-portrait">
{% if person.photo and person.photo != '' %}
{% if profile %}<a class="profile-photo-link" href="{{ profile.url | relative_url }}" aria-label="Profile of {{ person.name | escape }}">{% endif %}<img src="{{ person.photo | relative_url }}" alt="{{ person.name | escape }}" loading="lazy">{% if profile %}</a>{% endif %}
{% else %}
<div class="portrait-placeholder" role="img" aria-label="No portrait available"><svg viewBox="0 0 80 80" width="64" height="64" aria-hidden="true"><circle cx="40" cy="26" r="14" fill="currentColor"/><path d="M12 72c0-36 56-36 56 0z" fill="currentColor"/></svg></div>
{% endif %}
</div>
<h4>{% if profile %}<a class="profile-name" href="{{ profile.url | relative_url }}">{% endif %}{{ person.name | escape }}{% if profile %}</a>{% endif %}</h4>
{% if person.period %}<p class="person-education">{{ person.period | escape }}</p>{% endif %}
{% if person.institution %}<p class="person-education"><strong>Home institution:</strong> {{ person.institution | escape }}</p>{% endif %}
{% if person.education %}<p>{{ person.education | escape }}</p>{% endif %}
{% if person.bio %}<p>{{ person.bio | escape }}</p>{% endif %}
{% if person.destination %}<p class="destination">Career destination: {{ person.destination | escape }}</p>{% endif %}
{% if profile %}<p><a href="{{ profile.url | relative_url }}">Individual research profile →</a></p>{% endif %}
{% if person.website %}<p><a href="{{ person.website | escape }}">External profile</a></p>{% endif %}
</article>
{% endfor %}
</div>
<h2>Research community</h2>
<div class="community-grid"><figure><img src="{{ '/assets/images/people/torque.webp' | relative_url }}" alt="Conference attendees at TORQUE 2026" loading="lazy"><figcaption>TORQUE 2026, Bruges</figcaption></figure><figure><img src="{{ '/assets/images/people/oldenburg.webp' | relative_url }}" alt="Visit to the WindLab at Oldenburg" loading="lazy"><figcaption>Visiting WindLab, University of Oldenburg</figcaption></figure>
<figure>
  <img src="{{ '/assets/images/people/NOWRDC2024.jpg' | relative_url }}"
       alt="Group Members at the 2024 National Offshore Wind R&D Symposium"
       loading="lazy">
  <figcaption>
    National Offshore Wind R&D Symposium, 2024.
  </figcaption>
</figure>

<figure>
  <img src="{{ '/assets/images/people/WESC2025.jpg' | relative_url }}"
       alt="Kira, Julie, and William attending WESC 2025"
       loading="lazy">
  <figcaption>
    Wind Energy Science Conference, Nantes, France, 2025.
  </figcaption>
</figure>

<figure>
  <img src="{{ '/assets/images/people/ARROWSEAMay2025evening.jpg' | relative_url }}"
       alt="Group members at ARROW-SEA 2025"
       loading="lazy">
  <figcaption>
    Group outing, May 2025.
  </figcaption>
</figure>
</div>
