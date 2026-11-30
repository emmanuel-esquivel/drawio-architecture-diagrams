# Changelog

## 1.0.0 — 2026-11-30

First public release.

- Fixed visual style for architecture and integration diagrams in draw.io: large icons and text, zones with soft backgrounds, official icons, arrows by type and a compact legend.
- The cloud platform is drawn in its provider's container, with its logo and context. Systems with their own identity get a zone with their name and the interfaces the platform touches.
- From five components up, every component belongs to a named functional group. Two paths become two groups, and security and operations go in a cross-cutting band.
- Fixed rules for placement and arrow types, so diagrams follow the same layout: main path on a straight line, one arrow per side of an icon.
- At most five questions before drawing, each with a default. The questions, replies and every text inside the diagram follow the language of the conversation.
- Visual review of the exported image before delivering.
- `references/setup.md` with installation steps for draw.io desktop, Node.js and the draw.io MCP.
- `scripts/export_drawio.py` finds draw.io desktop on Windows, macOS or Linux, exports to PNG and SVG, and verifies that the image is complete (draw.io silently cuts images larger than the screen).
- Three finished reference diagrams in `assets/`.
- `evals/` with three test requests.
