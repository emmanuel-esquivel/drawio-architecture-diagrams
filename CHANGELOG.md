# Changelog

## 1.2.0 — 2026-12-01

From a blind review of the examples by a reader who had not seen the rules.

- Arrow labels have their own darker colors, so every label passes 4.5:1 contrast on white. The review checks it.
- Support arrows leave the component that uses the supporting service. When most components use it, a gray note in the band ("all functions") replaces the arrows.
- Sign-in reads as two steps: the user signs in with the identity provider on the main path, and the entry component validates the token with a gray arrow.
- Red is only for failure routing (dead-letter queues, quarantine). Alerts and notifications are gray control arrows.
- Journey numbers sit on their arrow's first straight segment, always on the same side.
- New footer: journey, notes and legend in one row under the zones, same top and height.
- A system with its own identity no longer repeats its name in large type inside its zone.
- When a crossing cannot be avoided, the line jumps the other with a small arc.
- The four examples were redrawn, with their content fixed: the ERP webhook passes through the firewall, the payment result has a source, and the executive view shows the nightly trigger.

## 1.1.2 — 2026-12-01

Provider-neutral rules, checked on AWS, Azure, Google Cloud, on-premises and a hybrid case.

- Provider details (preferred icon variants, containers, logos and known search gaps) moved to `references/providers.md`, with AWS, Azure, Google Cloud, Kubernetes, on-premises and SaaS covered at the same level. `SKILL.md` keeps only general rules.
- A single resource goes beside its component instead of adding a row for it; failure destinations such as a dead-letter queue stay below their sender in the same group.
- People who only consume the result sit after the platform, with the arrow pointing to them.
- Zones and groups are never narrower than their title.
- The README states the scope: software architecture and integration, not business processes, sequences or data models.
- The store and middleware examples were redrawn.

## 1.1.1 — 2026-12-01

Rules that hold for any architecture, tested on a data platform on Google Cloud as well as on the examples.

- Each group is as wide and tall as its content, on a shared column grid; groups are no longer stretched to fill a row.
- A component's own resources move to the row below when they would otherwise add a row that every other group leaves empty.
- A deployment service of the platform's own cloud goes in the cross-cutting group; an external CI/CD tool stays in the actors zone.
- Reading from or writing to storage is drawn as a synchronous call; only a message or file that triggers work is asynchronous.
- Sign-in is required in the review only when the architecture has it.
- Group names can follow the architecture when the base names do not fit. The examples show the style, never the content to copy.
- Three of the example diagrams were redrawn.

## 1.1.0 — 2026-11-30

Technical diagrams explain more, and layouts are balanced again.

- The audience now sets the level of detail. Technical (the default) shows supporting components, a configuration detail under each component when given, the numbered journey for ordered flows and a notes panel for decisions or constraints. Executive shows the main flow only.
- Sign-in is part of the flow: the identity provider sits in Ingress with a main-path arrow.
- Support arrows are back, one per supporting component, from the border of the group that uses it straight down into the cross-cutting band.
- Deployment is an actor with a single arrow to the platform.
- Balance: all zones share top and bottom, groups form a grid of aligned edges, and the cross-cutting band spans the full width with its icons spread evenly. This replaces the tight-wrap sizing of 1.0.5 and 1.0.6, which left diagrams lopsided.
- When only a goal is given, the proposed set includes the supporting pieces a real system needs, declared as assumptions.
- Examples redrawn; new technical example on Azure.

## 1.0.6 — 2026-11-30

Removes the empty space that remained, tested with four requests drawn from scratch.

- Side zones wrap their content: they start just above their first element and end just below the last, instead of sharing the platform's top.
- A group is only as wide as its own content and is never widened to line up with another.
- Zones end right below their last element, with exact figures for icon labels.
- A group title can be centered when arrows cross both corners of the group.
- Alert notifications use the red arrow type.
- The three example diagrams were redrawn with these rules.

## 1.0.5 — 2026-11-30

Tighter layouts, tested with four requests drawn from scratch.

- Zones are only as tall as their content: side zones no longer stretch to the height of the platform, and no zone keeps an empty band at the bottom.
- The data group sits right after the main-path stage that uses it, so the main path no longer has an empty column.
- A data store used by a single component stays in that component's group instead of a group of its own.
- The cross-cutting band is only as wide as its icons.
- Interface boxes inside a system's zone start at the row they connect to.
- The three example diagrams were redrawn with these rules.

## 1.0.4 — 2026-11-30

- The three example diagrams were redrawn from scratch with the current rules, each by an agent that read only the skill.

## 1.0.3 — 2026-11-30

- The middleware example now follows the rule for the cross-cutting band: its icons start at the left.

## 1.0.2 — 2026-11-30

From reviewing a diagram drawn with 1.0.1.

- Arrows no longer run through a group title: the rule now says how to detect the collision, and the review checklist looks for it.
- Group and zone borders are sized from the widest label, so long product names do not touch the border.
- A side zone with a single actor stays narrow.

## 1.0.1 — 2026-11-30

From a real run in a clean environment.

- SVG exports are now self-contained (embedded icons, fixed light theme). Before, icons showed as broken images outside draw.io and the background turned dark in dark viewers.
- New `--review` option in the export script: writes an overview and full-size tiles, so small text and cut edges can be checked even when the viewer shrinks large images.
- The export script reports the image size and states that the image is complete.
- Icon paths: results under `app.diagrams.net/img/lib` are the built-in library and are used as relative paths; only `icons.diagrams.net` counts as external.
- When the person asks for a draft, the questions are skipped and the defaults are listed on delivery. Files go to the working folder when no place is given.
- When only a goal is given, proposed components are declared as assumptions.
- Deployment, secrets lookups and telemetry use the gray arrow type.
- Text boxes are sized to their content; panels with prices or limits are marked as dated estimates.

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
