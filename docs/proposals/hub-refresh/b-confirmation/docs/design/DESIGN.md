---
version: b-1.1-draft
tokens: {"atlas": {"canvasHeight": "350px", "narrowCanvasHeight": "300px", "ratio": "square-root"}, "report": {"summarySize": "16px", "summaryLineHeight": 1.65, "summaryColor": "#243b59"}, "prompt": {"maxWidth": "880px", "radius": "12px", "lineHeight": 1.8}, "breakpoints": {"stackHero": "850px", "wrapHeader": "600px"}}
---
# OpenSourceHub · B direction (draft)

## [overview] Scope and confirmed intent
Preserve the original homepage introduction, title, descriptive copy, search field, search action and Light Atlas styling. The B reading-oriented direction changes only the atlas, trending cards, and prompt view. Use fictional fixture data for design verification; current production and remote data are separate.

## [atlas] Homepage atlas
Preserve the whole original hero copy and search. Cancel the category share donut and its accompanying legend per the latest user instruction. The existing functional atlas remains to the right on desktop and uses available space; project counts remain available via atlas and category navigation. Keep original layout, search, drag, hover and reset; below 850px the hero stacks. Wrap the existing header at 600px to prevent overflow.

## [reports] Trending cards
Keep the left board/history navigation, search, filters, upstream ranks, tags, metadata, source links, and candidate action. The card shows the Chinese research overview directly (16px, 1.65 line height) and keeps the deeper research collapsed. Prefer verified research overview, then registered description, then upstream description; if Chinese research is missing, indicate that it needs completion. The same display path covers history. The board status describes on-demand updating through a GPT web conversation.

## [prompt] Single repository maintenance prompt
Open a plain document-like sheet, maximum width 880px, 12px radius, and 1.8 text line height. Use one title and one copy button; show the complete original prompt text immediately. Removed controls include search, categories, and multi-prompt selection. A successful copy announces completion. If automatic copying fails, select the text and show manual copy instructions. The sole prompt is the checked-in proposal text `update-github-trending.txt`, which uses the repository's existing data formats and authorized GitHub writing workflow.

## [verification] Acceptance and implementation boundaries
The prototype retains the original page shell and unrelated routes. Verify 1440, 1024, and 390px; check hero text and search, absence of donut and accompanying legend, atlas and counts, card summary and research expansion, missing Chinese overview, exact copy, failure feedback, and keyboard focus. Preserve source files while awaiting design approval. Implementation starts only after design and planning approval; use the four slices in plan.md and rebuild the offline page from source.
