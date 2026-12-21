---
layout: page
title: Pardis Noorzad
permalink: /
description: Pardis Noorzad is an engineer and researcher. She is the founder of General Folders and creator of Cueport (by Cue Labs Inc.).
keywords: pardis noorzad, djpardis, cueport, cue labs, trail mix, general folders, data science, ceo founder, techstars, carbon health, twitter, data transfer, secure data sharing
tags: [data, data science, management, technology, software, product, cloud infrastructure]
canonical_url: https://djpardis.com/
---

<h1 style="position:absolute;width:1px;height:1px;padding:0;margin:-1px;overflow:hidden;clip:rect(0,0,0,0);white-space:nowrap;border:0;">Pardis Noorzad</h1>

{% capture hero_text %}
<p>🏠 I'm an engineer and a researcher. I created <a href="https://usecueport.com" target="_blank">Cueport</a> (by <a href="https://cuelabs.ca" target="_blank">Cue Labs Inc.</a>) and <a href="https://trailmix.tools" target="_blank">trail mix</a>. At <a href="https://generalfolders.com" target="_blank">General Folders</a>, I built an identity- and policy-aware transport layer for B2B data, replacing hacky SFTP, email, and ad-hoc pipelines. I led data at <a href="https://carbonhealth.com" target="_blank">Carbon Health</a> and <a href="https://twitter.com" target="_blank">Twitter</a> and shipped AI systems at <a href="https://paytm.com" target="_blank">Paytm</a>.</p>
<p>✉️ <strong><a href="{{ site.baseurl }}/contact/">Send me a message</a></strong>.</p>
{% endcapture %}
{% include hero-with-text.html image="/files/pics/pages/profile%20pic%203.jpg" alt="Pardis Noorzad" content=hero_text %}

<details class="collapsible-section" markdown="1" open>
<summary><h3>Currently building</h3></summary>

- **[Cueport](https://usecueport.com){:target="_blank"}** (by [Cue Labs Inc.](https://cuelabs.ca){:target="_blank"}): Local-first music prep and playback for Mac, [iPhone, and iPad](https://apps.apple.com/app/cueport/id6786568500){:target="_blank"}, with local audio analysis from [trail mix](https://trailmix.tools){:target="_blank"}

- **[Open source projects](https://github.com/djpardis){:target="_blank"}** — Tools I use and maintain

  <div class="link-cards card-carousel">
    {% comment %}
      The sync script writes GitHub's pinnedItems order to this data file.
      Do not sort this loop. Its order must match the GitHub profile.
    {% endcomment %}
    {% for repo in site.data.github_pinned_repos %}
    <a class="link-card link-card--github" href="{{ repo.url }}" target="_blank">
      <div class="link-card-image" style="background-image: url('{{ site.baseurl }}{{ repo.image }}')"></div>
      <div class="link-card-body">
        <span class="link-card-domain">{{ repo.language }}</span>
      </div>
    </a>
    {% endfor %}
  </div>

- <strong><a href="{{ '/blog' | relative_url }}">Data and AI blog</a></strong> — Essays on data, software, and AI systems

  <div class="link-cards card-carousel">
    {% assign homepage_posts = site.posts | where_exp: "p", "p.blog_index_exclude != true" %}
    {% for item in homepage_posts %}
    {% assign card_thumb = item.image %}
    {% if card_thumb contains '://' %}
    {% assign card_thumb_url = card_thumb %}
    {% else %}
    {% assign card_thumb_url = card_thumb | relative_url %}
    {% endif %}
    <a class="link-card" href="{{ item.url | relative_url }}">
      <div class="link-card-image"{% if card_thumb %} style="background-image: url('{{ card_thumb_url }}')"{% endif %}></div>
      <div class="link-card-body">
        <span class="link-card-title">{{ item.title }}</span>
        <span class="link-card-domain">djpardis.com</span>
      </div>
    </a>
    {% endfor %}
  </div>

- **[General Folders](https://generalfolders.com){:target="_blank"}** — [Techstars](https://www.techstars.com/newsroom/new-class-san-diego-sdsu){:target="_blank"}-backed company for [B2B data transfer](https://medium.com/@djpardis/the-state-of-data-exchange-31049fa229f0){:target="_blank"}

  <div class="link-cards card-carousel">
    <a class="link-card" href="https://www.youtube.com/watch?v=UEofjLSMKrQ" target="_blank">
      <div class="link-card-image" style="background-image: url('{{ site.baseurl }}/files/pics/pages/youtube/UEofjLSMKrQ.jpg')"></div>
      <div class="link-card-body">
        <span class="link-card-title">Pardis Noorzad of General Folders</span>
        <span class="link-card-domain">youtube.com</span>
      </div>
    </a>
    <a class="link-card" href="https://www.youtube.com/watch?v=Np0kTZlbRO4" target="_blank">
      <div class="link-card-image" style="background-image: url('{{ site.baseurl }}/files/pics/pages/youtube/Np0kTZlbRO4.jpg')"></div>
      <div class="link-card-body">
        <span class="link-card-title">The state of cross-company data exchange</span>
        <span class="link-card-domain">youtube.com</span>
      </div>
    </a>
    <a class="link-card" href="https://datastackshow.com/podcast/making-cross-company-data-exchange-easy-with-pardis-noorzad-of-general-folders/" target="_blank">
      <div class="link-card-image" style="background-image: url('{{ site.baseurl }}/files/pics/pages/datastackshow-banner.png')"></div>
      <div class="link-card-body">
        <span class="link-card-title">Making cross-company data exchange easy</span>
        <span class="link-card-domain">datastackshow.com</span>
      </div>
    </a>
  </div>

</details>

<details class="collapsible-section nested-bullets" markdown="1">
<summary id="career-highlights"><h3>Career highlights</h3></summary>

- **Chief Data Officer** at [Carbon Health](https://carbonhealth.com){:target="_blank"}
  - Built the [data team](https://www.linkedin.com/posts/carbon-health_meet-pardis-noorzad-head-of-data-science-activity-6649426702302871552-DnLa/){:target="_blank"} of data and AI experts
  - Architected the company-wide data platform from 0 to 2,500 employees
  - Shipped explainable clinical decision support in the doctor app, presented at [AI Summit](https://www.youtube.com/watch?v=CQHwLWMQFDk){:target="_blank"}

- **Data Science Manager** at [Twitter](https://twitter.com){:target="_blank"}
  - Built a [Product Data Science](https://medium.com/@djpardis/models-for-integrating-data-science-teams-within-organizations-7c5afa032ebd){:target="_blank"} team across SF and NYC
  - Shipped features and A/B tests across Search, Trends, Recommendations, and Notifications
  - Won company-wide [#Hackweek](https://x.com/jadeloyzaga/status/1142237141495189504){:target="_blank"} and [#TweetTank](https://x.com/djpardis/status/1089036783050842113){:target="_blank"}

- **ML Engineer** at [Paytm](https://paytm.com){:target="_blank"}
  - Shipped the first autonomous fraud detection system for 100M+ users
  - Built an automated feature factory with auto-tuned thresholds
  - Led Hive-to-Spark migration in Databricks on AWS

- **Data Scientist** at [Rubikloud](https://www.linkedin.com/company/rubikloud-technologies/){:target="_blank"}
  - Joined at pre-seed as the first data and engineering hire
  - Shipped promotion optimization for multi-channel retailers
  - Built anomaly detection, trend detection, and recommendation systems

</details>

<details class="collapsible-section nested-bullets" markdown="1">
<summary id="academic-background"><h3>Academic background</h3></summary>

- **MSc in Applied Mathematics** at [Ryerson University](https://www.torontomu.ca/graphs-group/join-us/){:target="_blank"}
  - Evaluated [random graph models of social networks](/files/slides/modeling_the_facebook_social_network.pdf){:target="_blank"} on Facebook100 using graphlet counts
  - Taught discrete math, automata theory, linear algebra, and calculus as a TA

- **MSc in Artificial Intelligence** at [Amirkabir University of Technology](http://aut.ac.ir/){:target="_blank"}
  - Developed [sparse regression methods for high-dimensional classification](/files/slides/defense_slides.pdf){:target="_blank"}
  - Co-developed [SPARROW](/files/papers/Noorzad2012a.pdf){:target="_blank"} for nonparametric local regression using sparse approximation
  - Evaluated sparse representation classifiers for [music genre recognition](/files/papers/SturmNoorzad2012.pdf){:target="_blank"} with Aalborg University
  - Researched large-scale image classification at Sharif and IPM

- **BSc in Software Engineering** at [University of Tehran](http://ece.ut.ac.ir/en){:target="_blank"}
  - Studied proof theory and automated theorem proving at a summer school at [CMU's Department of Philosophy](https://www.cmu.edu/dietrich/philosophy/){:target="_blank"}
  - Researched automatic verification of composed web services using constraint automata
  - Researched transfer learning in RL
  - Taught data structures and algorithms as a TA

</details>

<!-- {% include separator.html %}

Here is my bio for talks and conferences:

> Pardis is founder of General Folders, a Techstars-backed company pioneering secure data exchange solutions for enterprises. 
> Previously, she led data science at Twitter and Carbon Health. Her expertise spans data infrastructure, fintech, 
> healthcare, and social media, backed by degrees in software engineering, mathematics, and AI. -->
