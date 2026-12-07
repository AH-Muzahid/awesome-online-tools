---
layout: default
title: Awesome Online Tools — Curated Free Tools List
---

<div class="toolbar">
  <input id="toolSearch" class="search" type="search" placeholder="🔍 Search 124+ tools… try 'pdf', 'ai', 'speed test'" aria-label="Search tools">
  <div class="chips">
  {% assign categories = site.data.tools | group_by: "category" %}
  {% for group in categories %}<a class="chip" href="#{{ group.name | slugify }}">{{ group.name }}</a> {% endfor %}
  </div>
</div>

{% for group in categories %}
<section class="cat" id="{{ group.name | slugify }}">
  <h2>{{ group.name }} <span class="count">· {{ group.items | size }} tools</span></h2>
  <div class="grid">
  {% for tool in group.items %}
    {% assign domain = tool.url | remove: "https://" | remove: "http://" | split: "/" | first %}
    <div class="tool{% if tool.featured %} featured{% endif %}">
      <!-- Plain link, no rel attribute = dofollow on this GitHub Pages site.
           Do NOT add rel="nofollow" or rel="sponsored" here for free listings. -->
      <div class="tool-head">
        <img src="https://www.google.com/s2/favicons?domain={{ domain }}&sz=64" alt="" width="22" height="22" loading="lazy">
        <a class="tool-name" href="{{ tool.url }}">{{ tool.name }}</a>
      </div>
      <p>{{ tool.description }}</p>
      <div class="meta">
        {% if tool.featured %}<span class="badge">⭐ Featured</span>{% endif %}
        <span class="price">{{ tool.pricing }}</span>
        <a class="visit" href="{{ tool.url }}">Visit →</a>
      </div>
    </div>
  {% endfor %}
  </div>
</section>
{% endfor %}

<div id="noResults" class="noresults">No tools match your search. Try another keyword — or <a href="https://github.com/utilzyhubtools/awesome-online-tools/issues/new/choose">submit it</a> if it should be here.</div>

<div class="cta">
  <h2>Add your tool — free 🚀</h2>
  <p>Open a pull request on GitHub adding <strong>one entry</strong> to the data file (see CONTRIBUTING.md in the repo), or use the "Submit a tool" form. Once merged, your tool appears:</p>
  <ul>
    <li>In the GitHub README — great for discovery (GitHub sets those links to nofollow, that is GitHub's policy)</li>
    <li><strong>On this website — with a standard dofollow link</strong></li>
  </ul>
  <a class="btn ghost" href="https://github.com/utilzyhubtools/awesome-online-tools">Submit on GitHub</a>
  <p style="margin-top:14px;font-size:13.5px">No fee · No badge required · No reciprocal link required</p>
</div>
