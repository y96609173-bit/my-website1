# Graph Report - ملف شخصي  (2026-12-26)

## Corpus Check
- 18 files · ~71,665 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 5 file(s) not represented in the graph (top: (none) 2, .xml 2, .example 1)

## Summary
- 55 nodes · 86 edges · 12 communities (5 shown, 7 thin omitted)
- Extraction: 99% EXTRACTED · 1% INFERRED · 0% AMBIGUOUS · INFERRED: 1 edges (avg confidence: 0.85)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `e905af35`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- services/_build.py
- track.js
- _template.py
- blog/_build.py
- vercel.json
- esc
- CLAUDE.md
- .claude/CLAUDE.md
- visual

## God Nodes (most connected - your core abstractions)
1. `esc()` - 8 edges
2. `esc()` - 6 edges
3. `main()` - 6 edges
4. `page()` - 6 edges
5. `head()` - 5 edges
6. `build_article()` - 5 edges
7. `build_index()` - 5 edges
8. `main()` - 5 edges
9. `visual()` - 5 edges
10. `menu_gallery()` - 4 edges

## Surprising Connections (you probably didn't know these)
- `about_page()` --calls--> `esc()`  [INFERRED]
  services/_build.py → services/_template.py
- `page()` --calls--> `page()`  [EXTRACTED]
  services/_build.py → services/_template.py
- `main()` --calls--> `index_page()`  [EXTRACTED]
  services/_build.py → services/_template.py

## Import Cycles
- None detected.

## Communities (12 total, 7 thin omitted)

### Community 0 - "services/_build.py"
Cohesion: 0.38
Nodes (3): about_page(), main(), page()

### Community 4 - "blog/_build.py"
Cohesion: 0.42
Nodes (6): ar_date(), build_article(), build_index(), esc(), head(), main()

### Community 5 - "vercel.json"
Cohesion: 0.50
Nodes (3): headers, redirects, rewrites

### Community 6 - "esc"
Cohesion: 0.60
Nodes (5): esc(), index_page(), menu_gallery(), page(), tile()

### Community 11 - "visual"
Cohesion: 0.50
Nodes (3): menu_phone(), _qr(), visual()

## Knowledge Gaps
- **7 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `_qr()` connect `visual` to `_template.py`?**
  _High betweenness centrality (0.021) - this node is a cross-community bridge._
- **Why does `esc()` connect `esc` to `services/_build.py`, `_template.py`, `blog/_build.py`, `visual`?**
  _High betweenness centrality (0.019) - this node is a cross-community bridge._