---
layout: default
title: Awesome Online Tools — Curated Free Tools List
---

{% assign categories = site.data.tools | group_by: "category" %}
{% for group in categories %}
## {{ group.name }}

{% for tool in group.items %}
<div class="tool">
  <!-- Plain link, no rel attribute = dofollow on this GitHub Pages site.
       Do NOT add rel="nofollow" or rel="sponsored" here for free listings. -->
  <strong><a href="{{ tool.url }}">{{ tool.name }}</a></strong>
  {% if tool.featured %}<span class="badge">⭐ Featured</span>{% endif %}
  <span class="price">· {{ tool.pricing }}</span>
  <br>{{ tool.description }}
</div>
{% endfor %}
{% endfor %}

## Add your tool — free

Open a pull request on [GitHub](https://github.com/utilzyhubtools/awesome-online-tools) adding **one entry** to `_data/tools.json` (see CONTRIBUTING.md in the repo). Once merged, your tool appears:

1. In the GitHub README — great for discovery (GitHub sets those links to nofollow, that is GitHub's policy)
2. **On this website — with a standard dofollow link**

No fee, no badge required, no reciprocal link required.
