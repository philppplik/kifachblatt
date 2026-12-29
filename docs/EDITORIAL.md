# Editorial pipeline (kifachblatt.de)

The [German block reference](ARTIKEL.md) and [working example](beispiel.json) cover charts, columns, diagrams, multimedia, captions and manual ad slots. The optional `thumbnail` path points to a separate local image for editorial cards. See the [art direction guide](THUMBNAILS.md).

Articles are JSON files in `content/articles/<slug>.json`, hero images in `content/images/<slug>.jpg`
(1600x900 JPEG, max 350 KB). Illustrative AI covers carry no label; only photorealistic AI images get "KI-generiert" burned into the pixels and `"photoreal": true` in `hero`.

Build: `python3 tools/build.py` (stdlib only). It validates every article, then writes
`<slug>.html`, `thema/<section>.html`, `redaktion.html`, `assets/articles/*`, the magazine grid in
`index.html`, `sitemap.xml` (incl. image entries, namespace sitemap-image/1.1), `news-sitemap.xml`
(articles of the last 48 h, news and analysis only), `feed.xml`, `llms.txt` and `robots.txt`.
It also builds the site search: `suche.html` plus `search-index.json` (all articles incl. the hand-written
ones, glossary terms, main pages; `tools/search.js` is the client, umlaut- and typo-tolerant, fully local).
Articles with a future `published` date are skipped (scheduled).

Required fields: slug, title, dek, section, type (news|analysis|explainer), published, modified
(ISO 8601 with timezone), author, tags, key_takeaways, hero {alt, caption}, body, sources (>=3).
Optional: faq, method, limitations, related. Footnotes in body: `[^n]`.
Sections: grundlagen, architektur, verlaesslichkeit, praxis, datenschutz, methode, analyse, modelle,
agenten, forschung, evals, recht.

URLs are extensionless everywhere (canonical, sitemaps, feeds, JSON-LD, links). The `.html` form
still answers on GitHub Pages; pages carry the clean canonical and a script replaces the address bar.

Publish: add JSON + image, run the build, commit generated files together with the content, push.
