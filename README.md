<h1 align="center">drawio-architecture-diagrams</h1>

<p align="center">
  <b>Architecture diagrams from your coding agent that look like one person drew them all.</b>
</p>

<p align="center">
  <a href="README.md">English</a> |
  <a href="README.es.md">Español</a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/version-1.1.2-blue?style=for-the-badge" alt="Version 1.1.2">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-green?style=for-the-badge" alt="MIT license"></a>
  <img src="https://img.shields.io/badge/output-.drawio_+_PNG-F08705?style=for-the-badge" alt="Output: .drawio and PNG">
  <img src="https://img.shields.io/badge/diagram_language-yours-purple?style=for-the-badge" alt="Diagram language: yours">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Claude_Code-plugin-D97757?style=flat-square" alt="Claude Code plugin">
  <img src="https://img.shields.io/badge/Claude.ai-skill-D97757?style=flat-square" alt="Claude.ai skill">
  <img src="https://img.shields.io/badge/Codex-supported-000000?style=flat-square" alt="Codex">
  <img src="https://img.shields.io/badge/GitHub_Copilot-supported-000000?style=flat-square" alt="GitHub Copilot">
  <img src="https://img.shields.io/badge/OpenCode-supported-000000?style=flat-square" alt="OpenCode">
</p>

<p align="center">
  <img src="docs/example.png" alt="Order architecture of a fictional online store on AWS, drawn by an agent with this skill" width="900">
</p>

<p align="center">
  <sub>Drawn by an agent with this skill from a short request in Spanish, with no manual touch-ups. <a href="skills/drawio-architecture-diagrams/assets/example.drawio">Editable file</a>.</sub>
</p>

---

**Scope:** software architecture and system integration, at technical or executive level, on any cloud, platform or stack. Not business processes, sequences or data models.

An agent skill that fixes **how** an architecture or integration diagram looks, so you only have to say **what** is in it. You describe the systems and how they connect; the agent returns an editable `.drawio` and a PNG with official icons, clear zones, typed arrows and a legend, the same way every time.

## Contents

- [Why](#why)
- [How it works](#how-it-works)
- [What you get](#what-you-get)
- [Examples](#examples)
- [What it adds](#what-it-adds)
- [How it compares to other draw.io skills](#how-it-compares-to-other-drawio-skills)
- [Quick start](#quick-start)
- [Usage](#usage)
- [The style at a glance](#the-style-at-a-glance)
- [Requirements](#requirements)
- [What is inside](#what-is-inside)
- [FAQ](#faq)
- [Contributing](#contributing)
- [License](#license)

## Why

Ask an agent for an architecture diagram twice and you get two different drawings: different colors, icon sizes, arrow styles, sometimes a box where a logo should be. Each one needs cleanup before it can go into a document, and a set of them never looks like a set.

This skill gives the agent a small, strict design system and a review routine:

- **Consistent.** The same typography, spacing, colors and arrow meanings in every diagram, on any cloud.
- **Readable.** One reading direction, one level of detail, labels on every boundary crossing.
- **Verified.** The agent exports the image, looks at it and fixes overlaps and empty icons before you see it.
- **Editable.** You get the `.drawio` source, not just a picture.

## How it works

```
┌──────────────────────────────────────────────────────────────────┐
│ 1. YOU ASK                                                       │
│    "Diagram how our ERP sends invoices to the CRM through Azure" │
└──────────────────────────────────────────────────────────────────┘
                                 │
                                 ▼
┌──────────────────────────────────────────────────────────────────┐
│ 2. CHECK AND ASK                                                 │
│    Finds draw.io desktop and the draw.io MCP on your machine     │
│    Asks at most five questions, each with a default              │
└──────────────────────────────────────────────────────────────────┘
                                 │
                                 ▼
┌──────────────────────────────────────────────────────────────────┐
│ 3. DRAW                                                          │
│    Looks up the official icon of every service                   │
│    Writes the diagram with exact coordinates in the fixed style  │
└──────────────────────────────────────────────────────────────────┘
                                 │
                                 ▼
┌──────────────────────────────────────────────────────────────────┐
│ 4. EXPORT AND REVIEW                                             │
│    Exports to PNG, opens the image and checks it against a list  │
│    Fixes and re-exports until nothing overlaps or is missing     │
└──────────────────────────────────────────────────────────────────┘
                                 │
                                 ▼
┌──────────────────────────────────────────────────────────────────┐
│ 5. DELIVER                                                       │
│    PNG at double resolution + editable .drawio (+ SVG on request)│
└──────────────────────────────────────────────────────────────────┘
```

## What you get

| | |
|---|---|
| **Official icons** | AWS, Azure, Google Cloud, Kubernetes, Cisco and the rest of the draw.io library, at one size, in their official colors |
| **Zones** | The cloud in its provider's container with its logo and context (region, environment); systems you integrate with as their own box with the interfaces they expose; each with its own soft background |
| **Functional groups** | Every component sits in a group named for its stage: ingress, processing, data, messaging, plus one group per path when there are two, and a cross-cutting band for security and operations |
| **Typed arrows** | Synchronous, asynchronous, internal control and errors, told apart by color and stroke |
| **Numbered journey** | For technical audiences, when the diagram tells an ordered flow: step numbers on the diagram and a box that narrates them |
| **Support and sign-in** | How users authenticate is drawn as part of the flow; secrets, monitoring and deployment appear with one arrow each showing who uses them |
| **Notes panel** | Design decisions or constraints you gave, kept next to the picture |
| **Legend** | Added only when the diagram uses more than one arrow type |
| **Your language** | Questions, replies and every label follow the language you write in |
| **Your brand** | Swap the standard palette for your corporate colors by answering one question |
| **Later edits** | The agent edits the existing file, keeps your manual adjustments and regenerates the image |

## Examples

**A technical view.** Three zones of equal height, the AWS container with its groups, sign-in as part of the flow, support arrows to secrets and logs, a numbered journey and a legend. Requested in Spanish, so every label is in Spanish. This is the image at the top of the page.

**A dense integration with two paths.** Two systems with their interfaces, a direct path and a fallback path as separate groups, error routes, a cross-cutting band with its support arrows and a six-step journey.

<p align="center">
  <img src="docs/example_middleware_two_paths.png" alt="Middleware between a warehouse system and an ERP on AWS, with a direct path and a fallback path" width="900">
</p>

**A technical view on Azure.** Sign-in, deployment from CI/CD, configuration details under each component, support arrows, a journey and a panel with the design decisions given in the request.

<p align="center">
  <img src="docs/example_azure_serverless.png" alt="Serverless web app on Azure with sign-in, deployment, monitoring and design decisions" width="900">
</p>

**An executive view.** The same skill with the audience set to executive: the main flow only, no supporting components, no journey. The ERP and the CRM appear as their own boxes with the interface each one exposes. Requested in English.

<p align="center">
  <img src="docs/example_azure_integration.png" alt="Executive view of a nightly ERP to CRM integration through Azure" width="900">
</p>

The four source files are in [`skills/drawio-architecture-diagrams/assets/`](skills/drawio-architecture-diagrams/assets/). Open them in draw.io to see how they are built.

## What it adds

A capable agent already draws a correct diagram on its own. What the skill adds is what makes it ready for a document:

| | An agent on its own | With the skill |
|---|---|---|
| Zones | Only the cloud is a container; clients and third parties float outside | One zone per real boundary, all the same height, each with its own background |
| Functional groups | None | Every component in a group named for its stage, on an aligned grid |
| Arrows | One style for everything | Synchronous, asynchronous, support and error told apart by color and stroke, with a legend |
| Layout | Wherever things fit | Main path on one straight line, a second path in its own group, security and operations in a band |
| Supporting pieces | Often left out, or wired to everything | Sign-in in the flow; secrets, monitoring and deployment with one arrow each |
| Labels | Some sit on borders | Checked in the exported image and moved |
| Next diagram | A different style again | The same style and the same layout rules |

## How it compares to other draw.io skills

There are several good skills that generate draw.io files, including the [official one from the draw.io team](https://github.com/jgraph/drawio-mcp), which covers any diagram type. This skill is narrower on purpose: it only does architecture and integration diagrams, and it spends its rules on making them consistent and reviewed. It uses the official draw.io MCP for icon lookup, so the two work together. If you need flowcharts, ERDs or UML, use a general draw.io skill; if you need a set of architecture diagrams that look like one family, use this one.

## Quick start

### Claude Code

```
/plugin marketplace add emmanuel-esquivel/drawio-architecture-diagrams
/plugin install drawio-architecture-diagrams@drawio-architecture-diagrams
```

Then add the draw.io MCP so the agent can look up exact icon names (recommended):

```
claude mcp add drawio -- npx -y @drawio/mcp
```

<details>
<summary><b>Any agent, with the skills CLI</b></summary>

```
npx skills add emmanuel-esquivel/drawio-architecture-diagrams
```

</details>

<details>
<summary><b>Claude Code, without the plugin system</b></summary>

Copy the `skills/drawio-architecture-diagrams` folder to `~/.claude/skills/` (all your projects) or to `.claude/skills/` inside one project.

</details>

<details>
<summary><b>Claude.ai and Claude desktop</b></summary>

Zip the `skills/drawio-architecture-diagrams` folder and upload it in Settings > Capabilities > Skills.

</details>

<details>
<summary><b>Codex, GitHub Copilot in VS Code and OpenCode</b></summary>

Copy the `skills/drawio-architecture-diagrams` folder to your tool's skills or instructions folder, or ask the agent to read `SKILL.md` before drawing. `SKILL.md` alone is enough; the other files only save time.

How to register the draw.io MCP in each tool is in [`references/setup.md`](skills/drawio-architecture-diagrams/references/setup.md).

</details>

## Usage

Ask in plain language. The skill activates on its own when the request is about an architecture or integration diagram.

```
Draw the architecture diagram of this project.
```

```
Diagram how our ERP sends invoices to the CRM through Azure. Executive audience, 16:9.
```

```
Hazme el diagrama de integración entre la app móvil, el backend y la pasarela de pagos.
```

```
In the diagram you made, add a cache in front of the database and regenerate the PNG.
```

### The five questions

The agent asks them in a single message and skips any you already answered. Leave one blank and it takes the default.

| # | Question | Default |
|---|---|---|
| 1 | Canvas: fit to content, or a fixed page (16:9, 4:3, letter, A4, A3) | Fit to content |
| 2 | Audience: executive (main flow only) or technical (support components, journey, details) | Technical |
| 3 | Palette: standard or corporate | Standard |
| 4 | Numbered journey (not asked) | On for technical diagrams that tell an ordered flow |
| 5 | Icons from the internet, asked only when a component has no official icon | Generic draw.io icons |

## The style at a glance

**Arrows.** Color and stroke change together, so the meaning survives grayscale printing and color blindness.

| Type | Color | Stroke |
|---|---|---|
| Main or direct path (synchronous) | `#147EBA` blue | Solid, 2 |
| Alternate, fallback or asynchronous path | `#E07B00` orange | Dashed, 2 |
| Logging and internal control | `#545B64` gray | Solid, 1 to 1.5 |
| Errors and alerts | `#DD344C` red | Dotted, 1.5 |

**Zones.** `#F4F8FC` for applications and clients, `#F3FAF6` for the platform, `#FBF7F2` for third parties.

**Text.** Helvetica in four sizes: 26 for the title, 14 for subtitle and zone titles, 13 for groups and components, 12 for arrow labels and notes. Icons are 64 × 64. Sizes are large on purpose, because diagrams are usually read inside a slide or a document at half their real size.

**Layout.** All zones share top and bottom. Inside the platform, groups form an aligned grid: the main path on a straight line, one group per stage, a second path in its own group, and security and operations in a band at the bottom with one support arrow per component.

**Left out on purpose.** Footers, "draft" stamps, shadows, gradients and decoration.

The complete rules, with the exact draw.io style strings, are in [`SKILL.md`](skills/drawio-architecture-diagrams/SKILL.md).

## Requirements

| Piece | What for | Required? |
|---|---|---|
| [draw.io desktop](https://github.com/jgraph/drawio-desktop/releases) | Export to PNG and SVG | Needed for the agent to generate and review the image |
| draw.io MCP (`@drawio/mcp`) | Look up the exact name of about 10,000 icons | Recommended |
| Node.js | Run the MCP with `npx` | Only if you use the MCP |

Everything is free and needs no account. The agent checks what you have before drawing and never installs anything without asking. Without draw.io desktop you still get the `.drawio` file, plus the steps to export it yourself.

## What is inside

```
.claude-plugin/
  plugin.json                 Claude Code plugin manifest
  marketplace.json            Lets Claude Code install it from this repository
docs/                         Images used in this README
skills/
  drawio-architecture-diagrams/
    SKILL.md                  The skill: style rules, questions, review checklist
    references/providers.md   Icons, containers and logos per provider and platform
    references/setup.md       Installation steps, read only when something is missing
    scripts/export_drawio.py  Finds draw.io on Windows, macOS or Linux and exports
    assets/                   Finished example diagrams
    evals/                    Three test requests to check the skill after a change
CHANGELOG.md
LICENSE
```

## FAQ

**Why draw.io and not Mermaid or an image generator?**
Because the result has to be editable by people who do not write code, and it has to use the real vendor icons. draw.io gives exact placement, ships the official icon libraries and opens on any machine for free. Mermaid lays things out on its own and image generators return a picture you cannot correct.

**What if I do not have draw.io desktop installed?**
The agent tells you before drawing and offers to install it. If you decline, you still get the `.drawio` file and the steps to export the image yourself at app.diagrams.net. The only thing you lose is the agent reviewing the image.

**Do I need the draw.io MCP?**
No, but diagrams come out better with it. With the MCP the agent looks up the exact name of each icon. Without it the agent relies on the names it remembers and checks in the exported image that none came out empty.

**Which clouds and products does it cover?**
Any. The rules do not depend on the vendor; only the icon details change, and they live in [`references/providers.md`](skills/drawio-architecture-diagrams/references/providers.md), with AWS, Azure, Google Cloud, Kubernetes, on-premises and SaaS covered. The draw.io library already includes their icons. For a product without an icon, the agent uses a generic one or, if you allow it, downloads the official logo and embeds it in the file.

**Can I use my company's colors instead of the standard ones?**
Yes. Say so when the agent asks about the palette and give it the colors or the brand manual. It replaces the four arrow colors and the zone backgrounds and keeps the difference in stroke between arrow types.

**How do I change a diagram after it is delivered?**
Ask for the change in the same conversation or point the agent to the `.drawio` file. It edits that file, changes only what you asked for and regenerates the PNG. If you moved things by hand in draw.io, it works on your version.

**My system has dozens of components. Will it fit?**
Past about 25 components the agent splits the diagram into an overview and detail views and tells you, because a single crowded diagram cannot be read at screen size.

**What kinds of diagram does it not do?**
Business-process (BPMN), sequence, data-model, org charts or value streams. It does draw an executive view of which systems talk to which. For anything else, the agent says it is out of scope and asks how you want to proceed.

## Contributing

Issues and pull requests are welcome. If you change `SKILL.md`, run the requests in `evals/` again and attach the resulting images, since the style is judged by looking at it. With Claude Code, from the skill's folder:

```
claude plugin eval . --allow-tools Write,Edit,Bash
```

## License

[MIT](LICENSE). Icons the skill downloads keep the license of their source, and trademarks belong to their owners. The example diagrams describe fictional systems.
