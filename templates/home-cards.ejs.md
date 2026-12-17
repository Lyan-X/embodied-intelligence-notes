```{=html}
<div class="home-bento list">
<% for (const [index, item] of items.entries()) { %>
  <% const featured = index === 0 && items.length >= 3; %>
  <% const category = item.category || (Array.isArray(item.categories) && item.categories[0]) || "文章"; %>
  <% const tags = Array.isArray(item.tags) ? item.tags.slice(0, 2) : []; %>
  <article class="bento-card<%= featured ? ' bento-card--featured' : '' %>" <%= metadataAttrs(item) %>>
    <% if (featured) { %>
    <div class="bento-art" aria-hidden="true">
      <svg viewBox="0 0 560 160" preserveAspectRatio="xMidYMid slice" focusable="false">
        <defs>
          <pattern id="bento-grid" width="22" height="22" patternUnits="userSpaceOnUse"><path d="M 22 0 L 0 0 0 22" fill="none" stroke="currentColor" stroke-width="0.65" opacity=".25"/></pattern>
        </defs>
        <rect width="560" height="160" fill="url(#bento-grid)"/>
        <g fill="none" stroke="currentColor" stroke-width="1" opacity=".38">
          <path d="M116 39L228 25 340 42 442 27M116 39L228 66 340 42 442 67M116 82L228 25 340 83 442 27M116 82L228 66 340 83 442 67M116 82L228 108 340 83 442 107M116 124L228 66 340 125 442 67M116 124L228 108 340 125 442 107M228 108L340 42 442 107M340 125L442 107"/>
        </g>
        <g fill="currentColor" opacity=".85">
          <circle cx="116" cy="39" r="3"/><circle cx="116" cy="82" r="4"/><circle cx="116" cy="124" r="3"/>
          <circle cx="228" cy="25" r="3"/><circle cx="228" cy="66" r="4"/><circle cx="228" cy="108" r="3"/>
          <circle cx="340" cy="42" r="3"/><circle cx="340" cy="83" r="4"/><circle cx="340" cy="125" r="3"/>
          <circle cx="442" cy="27" r="3"/><circle cx="442" cy="67" r="4"/><circle cx="442" cy="107" r="3"/>
        </g>
      </svg>
      <span class="bento-art__label">RESEARCH NOTE</span>
    </div>
    <% } %>
    <div class="bento-card__body">
      <div class="bento-card__meta">
        <span class="bento-card__category"><%- category %></span>
        <time class="listing-date" datetime="<%- String(item.date || '').slice(0, 10) %>"><%- String(item.date || '').slice(0, 10) %></time>
      </div>
      <h3 class="bento-card__title"><a class="listing-title" href="<%- item.path %>"><%- item.title %></a></h3>
      <% if (item.description) { %><p class="bento-card__description listing-description"><%- item.description %></p><% } %>
      <div class="bento-card__bottom">
        <div class="bento-card__tags"><% for (const tag of tags) { %><span><%- tag %></span><% } %></div>
        <span class="bento-card__arrow" aria-hidden="true">↗</span>
      </div>
    </div>
  </article>
<% } %>
</div>
```
