---
name: "drawio-architecture-diagrams"
description: "Draws architecture and system-integration diagrams in draw.io (.drawio plus PNG) with a consistent, professional visual style: official cloud icons, zones, functional groups, typed arrows, legend and a visual review before delivery. Use this skill whenever the user asks to create, redraw, restyle or update an architecture diagram, integration diagram, system or deployment overview, cloud diagram (AWS, Azure, Google Cloud, Kubernetes, on-premises, SaaS) or anything in draw.io / diagrams.net, even if they only say \"diagram this project\" or \"show how these systems connect\". Also triggers in Spanish: diagrama de arquitectura, diagrama de integración, diagramar el sistema, dibujar la arquitectura."
---

# Architecture and integration diagrams

This skill fixes the visual style of architecture and integration diagrams. It applies to any cloud, platform, source or target system and client. It does not cover business-process, sequence or data-model diagrams: for those, say they are out of scope and ask how to proceed.

The technical content (which components exist and how they connect) comes from the person or their documents. The skill decides how it looks, not what is drawn.

When the person gives only a goal ("a cheap but robust web app on Azure") and not the components, propose a reasonable set, draw it, and when you deliver list which components were your assumptions so they can correct them. Do not present your choices as if the person had specified them. A reasonable set for a technical audience includes what a real system needs around its main flow: how users sign in, where secrets live, how it is monitored and alerted, and how it is deployed. Leave these out only for an executive audience. Never drop a component the person named.

The skill works the same in Claude, Codex, GitHub Copilot in VS Code and OpenCode. `SKILL.md` alone is enough to produce a diagram; the bundled files only save time:

- `references/setup.md`: how to install draw.io desktop, Node.js and the draw.io MCP in each tool. Read it only when the initial check finds something missing.
- `scripts/export_drawio.py`: finds draw.io desktop on Windows, macOS or Linux and exports to PNG or SVG.
- `assets/`: finished diagrams that show the style. `example.drawio` is a technical view with sign-in, support arrows and a journey; `example_middleware_two_paths.drawio` a dense integration with two systems, two paths and a cross-cutting band; `example_azure_serverless.drawio` a technical view on Azure with deployment and a notes panel; and `example_azure_integration.drawio` an executive view without groups. Open one when you want to see the styles working together. They show the style, never the content: do not copy their components, groups, layout or counts into another diagram. The rules apply to any architecture, and what is drawn always comes from the person.

## Language

Write everything the person will read in the language of the conversation, or in the language they ask for: the questions, your replies, and every text inside the diagram (title, labels, roles, arrow labels, the journey box and the legend). This skill is written in English, but a person who writes in Spanish gets a diagram fully in Spanish, and so on. A diagram that mixes languages looks unfinished.

Two things stay as they are in any language: official product names ("Amazon S3", "Azure Service Bus") and protocol names ("HTTPS", "SFTP").

## 1. Requirements and preparation

### The three pieces

| Piece | What it is for | Required? |
|---|---|---|
| **draw.io MCP** (official package `@drawio/mcp`) | Look up the exact name of official icons among about 10,000 shapes, read and rewrite pages of a `.drawio`, consult the syntax reference | Recommended. Without it you can still work, but icon names come from memory and must be verified in the image |
| **draw.io desktop** | Export the diagram to PNG and SVG. The MCP does not export | Needed to generate the image automatically |
| **Node.js** | Run the MCP with `npx` | Only if the MCP is used |

Everything is free and needs no account. The AWS, Azure, Google Cloud and other icons already ship inside draw.io.

The full flow is: look up icons with the MCP, write the XML with exact coordinates, export with draw.io desktop, review the image and fix.

### Initial check

Do it once, before drawing, and tell the person in one line what you found.

1. **MCP:** check whether the draw.io tools are available: `search_shapes`, `list_pages`, `get_page`, `set_page`, `get_drawio_reference`, `open_drawio_xml`, `open_drawio_mermaid` and `open_drawio_csv`. Depending on the tool you can also list servers with `claude mcp list`, `codex mcp list` or `opencode mcp list`.
2. **draw.io desktop:** run `python scripts/export_drawio.py --check` (paths are relative to this skill's folder), or look for it yourself: `where drawio` or `C:\Program Files\draw.io\draw.io.exe` on Windows, `/Applications/draw.io.app/Contents/MacOS/draw.io` on macOS, `which drawio` on Linux.
3. **Node.js:** `node --version`.

### If something is missing

Do not install anything or change configuration without the person's approval: it is their machine. Tell them what is missing and what it is for, offer to install it, and follow `references/setup.md` if they accept.

### Working modes

- **Full (MCP and desktop):** the normal flow.
- **No MCP, with desktop:** write the `.drawio` directly as text. Use only icons whose name you are sure of and verify in the image that none came out as an empty box.
- **No desktop:** deliver the `.drawio` and give these steps for the image: open app.diagrams.net, choose "Open existing diagram", select the file and use File > Export as > PNG at 200 % zoom. Ask the person to share the PNG so you can review it.

If the image could not be generated, say so clearly: the `.drawio` is delivered but the visual review in section 5 is pending. Do not claim the diagram is reviewed without having seen the image.

### Using the MCP

- **Icons:** look up every service with `search_shapes`. From the style it returns take only what identifies the icon (`shape`, `resIcon` or `image`, and the official `fillColor`); size, font and label position come from the base style in section 4, because the library's own defaults (78 × 78, its own font size) differ from this style. Do not write icon names from memory when the MCP is available, because a wrong name renders as an empty box. If the search does not return an official icon you know exists, try the product's short and long names; as a last resort write the name you expect and confirm in the image that it rendered.
- **Results that point to a URL:** there are two kinds. A result under `https://app.diagrams.net/img/lib/...` is draw.io's built-in library: remove the `https://app.diagrams.net/` prefix and use the rest (`img/lib/...`) as the image path. A result under `icons.diagrams.net` is hosted on the internet and makes the file depend on the network, so treat only those like icons from the internet (question 5 in section 2).
- **Layout:** the MCP can lay out boxes and arrows automatically, but the result is generic. For the final result always write XML with exact coordinates. Automatic layout is only good as a draft.
- **Editing an existing diagram:** read the page with `get_page`, change what is needed and write it back with `set_page`.
- **Heads-up:** `open_drawio_xml`, `open_drawio_mermaid` and `open_drawio_csv` open an app.diagrams.net tab in the person's browser. Tell them before using these tools.
- **Logos the MCP does not have:** some products (for example a newer SaaS product, a development framework or an in-house system) are not in the library. If the person allowed searching the internet (question 5 in section 2), download the official logo and embed it as an image. Otherwise use a generic draw.io icon (section 4).

### Exporting

With the bundled script, which finds the executable on any system:

```
python scripts/export_drawio.py input.drawio            # PNG at double resolution next to the input
python scripts/export_drawio.py input.drawio --svg      # SVG as well, self-contained
python scripts/export_drawio.py input.drawio --review   # plus an overview and full-size tiles for the visual review
```

Or directly with draw.io desktop:

```
drawio --force-device-scale-factor=0.25 -x -f png -s 2 -b 10 -o output.png input.drawio
drawio -x -f svg --embed-svg-images --theme light -o output.svg input.drawio
```

On Windows the executable is `"C:\Program Files\draw.io\draw.io.exe"` and on macOS `/Applications/draw.io.app/Contents/MacOS/draw.io`, with the same arguments. `-s 2` gives double resolution and `-b 10` a margin of 10. The export crops to the content, so the image does not need to fill the canvas. On a Linux machine without a display, prefix with `xvfb-run -a` and add `--no-sandbox`.

draw.io exports malformed XML without complaining and simply drops what it could not read. The script checks that the file is well-formed first; if you export by hand, check it yourself.

draw.io desktop also cuts, without warning, any image larger than the screen it runs on: the PNG has the right size but the drawing inside is enlarged and its right and bottom parts are missing. `--force-device-scale-factor=0.25` avoids it, and the script adds it and then verifies that the image ends in a blank margin. If the script reports a cut image, do not deliver it: export at a lower scale.

An SVG exported without `--embed-svg-images` points to draw.io's own icon files and shows broken images anywhere else, and without a fixed theme it turns dark in a dark viewer (`--svg-theme light` on older versions of draw.io). The script handles both.

### Minimal structure of a .drawio file

```xml
<mxfile host="app.diagrams.net">
  <diagram name="Architecture" id="arch">
    <mxGraphModel dx="1920" dy="1080" grid="1" gridSize="10" guides="1" tooltips="1" connect="1" arrows="1" fold="1" page="1" pageScale="1" pageWidth="1920" pageHeight="1080" background="#FFFFFF" math="0" shadow="0">
      <root>
        <mxCell id="0"/>
        <mxCell id="1" parent="0"/>
        <!-- Shape: box, icon or text -->
        <mxCell id="n1" value="&lt;b&gt;Name&lt;/b&gt;&lt;br&gt;&lt;i&gt;Role&lt;/i&gt;" style="..." vertex="1" parent="1">
          <mxGeometry x="100" y="200" width="64" height="64" as="geometry"/>
        </mxCell>
        <!-- Arrow between two shapes -->
        <mxCell id="e1" value="HTTPS" style="..." edge="1" parent="1" source="n1" target="n2">
          <mxGeometry relative="1" as="geometry"/>
        </mxCell>
      </root>
    </mxGraphModel>
  </diagram>
</mxfile>
```

Format rules:

- Every `id` is unique. Shapes carry `vertex="1"` and arrows `edge="1"` with `source` and `target`.
- HTML inside `value` is escaped: `&lt;b&gt;` instead of `<b>`.
- Write containers first and their content afterwards, so the content sits on top.
- Coordinates in multiples of 10. `pageWidth` and `pageHeight` are the chosen canvas.
- To fix where an arrow leaves and enters, add `exitX`, `exitY`, `entryX` and `entryY` to the style with values from 0 to 1. To force its route, add waypoints: `<Array as="points"><mxPoint x="..." y="..."/></Array>` inside the arrow's `mxGeometry`.
- To slide an arrow's label along the line (away from a border or another label), set `x` on the arrow's `mxGeometry` from -1 (start) to 1 (end): `<mxGeometry x="-0.3" relative="1" as="geometry"/>`.
- An arrow that is only a sample (in the legend) has no `source` or `target`; give it `<mxPoint x=".." y=".." as="sourcePoint"/>` and `as="targetPoint"` inside its `mxGeometry`.
- A custom logo is embedded as a base64 image with `shape=image;html=1;aspect=fixed;image=data:image/png,<base64>;`, so the file does not depend on external paths.

## 2. Questions before drawing

Ask at most five questions, in a single message, each with its default marked. People usually want the diagram more than the interview, so do not ask what they already told you, and when they leave one unanswered use the default and say so. If nobody is available to answer, or the person asked for a draft, a quick version or "just draw it", skip the questions, use all the defaults and list them when you deliver.

1. **Canvas.** Fit to content (default: the diagram takes the size its components need and the image is cropped to it), or a fixed page when it must fill one: 16:9 at 1920 × 1080, 4:3 at 1600 × 1200, letter landscape at 1100 × 850, A4 landscape at 1169 × 827 or A3 landscape at 1654 × 1169.
2. **Audience.** Executive or technical (default). This sets the level of detail for the whole diagram:
   - *Executive:* the main flow only. Few components, a three-word role under each, no supporting components, no journey, no notes.
   - *Technical:* everything an engineer needs to understand the system. Supporting components (identity, secrets, monitoring, deployment) with the arrows that show who uses them; a second detail line under a component when the person gave its configuration (tier, mode, limits); the numbered journey when the diagram tells an ordered flow; and a notes panel when the person gave decisions or constraints worth keeping next to the picture.
3. **Palette.** The standard one in this skill (default) or a corporate one. If corporate, ask for the colors or the brand manual.
4. **Numbered journey.** Do not ask. For a technical audience, add it when the diagram tells an ordered flow with four or more steps (a request, an event, a transaction). Leave it out of static views, of executive diagrams, and whenever the person says so.
5. **Icons from the internet.** Ask only if some component has no official icon in draw.io (for example a SaaS vendor, a development framework or an in-house system). Name those components and offer two options: generic draw.io icons (default), or searching the internet for suitable icons and logos (the product's official logo from its site or brand kit, or an open library such as Simple Icons). If they accept, download only from those sources, embed each image in base64 and tell them where each one came from when you deliver.

SVG is not generated by default: when delivering, ask whether they want it.

## 3. Layout

What is being integrated decides the layout. There is no fixed zone template.

- **One zone:** a single platform with its components and icons. Use it when there are no relevant external systems.
- **Two zones:** an external system and the platform, or a source and a target.
- **Three zones or more:** sources on one side, the platform in the center and targets on the other side.

Rules that are fixed:

- **A single reading direction** per diagram: left to right (default) or top to bottom. A reader should never have to guess where to start.
- **A single level of detail.** Do not mix an overview with configuration detail.
- **Real boundaries.** Draw as a container only what exists: cloud, region, network, on-premises site, third party. Do not invent containers to fill space.
- **Density limit.** Past about 25 components nobody can read the diagram at screen size, so split it into an overview and detail views, and say so.

### Decisions that are always made the same way

Two people asking for the same system should get the same diagram. These rules remove the choices that otherwise change from one run to the next.

**Zones.** Along the reading direction, in this order:

1. *Who starts the flow:* people, client apps, source systems.
2. *The platform being described.*
3. *What the platform calls outside itself:* third parties and target systems.

A side with nothing in it gets no zone. All zones share the same top (y=100) and the same bottom, set by the platform: a row of zones with one outline is what makes the diagram look balanced. Inside a side zone, each item sits in the row of the component it connects to; do not move it off that row to center it. When one side holds things of different kinds (a system with its own identity and a group of people), stack them as separate zones on that side, 40 apart, together spanning the same top and bottom as the platform, split where their rows fall. Inside a system's zone, the interface boxes sit in the rows of the components they connect to. The system's name sits 20 above the box when there is one, and centered in the space between them when there are several. How each zone is drawn depends on what it holds:

- **A cloud platform** is drawn as the provider's own container, with its logo in the corner, because that is how readers recognize whose boundary it is. Its title is the provider's name in bold followed, in regular weight, by the context the person gave: region, account, environment, resource group (`<b>AWS Cloud</b> · region us-east-1`). Without context, the name alone. For AWS use the cloud group shape below; for a provider whose library has no container shape, use the zone style and add the provider's logo icon (28 × 28) in the top-left corner, with the title indented 40 (`spacingLeft=52;spacingTop=10;`). For Azure the logo is `img/lib/azure2/other/Azure_A.svg` and the title is "Microsoft Azure". For other providers, use a logo only if the library has one; write its path relative, as for any image icon.
- **A system with its own identity** (a named product or an in-house system that the diagram integrates with: an ERP, a legacy application, a partner platform) gets a zone of its own, titled `<name> · <what it is>`. Inside it: the system's name centered at size 20 in bold (above it, its logo, only if the person allowed logos from the internet), and one interface box for each interface the platform touches (an API, a database, a file drop, a webhook), named as the person named it. With a single interface box, the name goes above it. Place the boxes in the rows of the components they connect to, and give the arrow `exitY`/`entryY` values that keep it straight when the box and the icon centers differ by a few pixels. Arrows connect to the interface boxes, not to the zone. This shows what is being integrated instead of hiding it behind a generic icon.
- **Anything else** (people, browsers, apps, generic services such as "payment gateway") goes as icons in a shared zone titled by what it holds ("Clients", "Users", "Third parties", translated).

**Groups.** When the platform holds five or more components, every one of them belongs to a group; none floats alone. With four or fewer, use no groups.

- A group is a stage of the flow or a function, never a technology ("Lambdas" is not a group). A stage with a single component is still a group.
- Title each group with a base name, optionally followed by ` · ` and up to four words that say what is particular about it in this system: "Ingress · single entry point", "Direct path · responds 200", "Data". The base names, translated, are:

| Base name | What goes in it | In Spanish |
|---|---|---|
| Ingress | CDNs, API gateways, load balancers, firewalls: whatever receives traffic from outside | Entrada |
| Processing | Functions, containers, servers and workflows that run the logic. When there are several stages, name each by what it does ("Ingestion", "Transformation") | Procesamiento |
| Data | Databases, object and file storage, caches, search indexes | Datos |
| Messaging | Queues, topics, event buses and schedulers, together with a consumer that exists only to process them | Mensajería |
| Egress | Components whose job is to deliver to an outside system: outbound adapters, NAT, mail senders | Salida |
| Scheduled | Jobs that start on a timer, with their scheduler | Programado |
| Security and operations · cross-cutting | Secrets, keys, logs, metrics, alarms, and the platform's own deployment services: what serves the whole platform and is not a step of any path. Sign-in is not cross-cutting: the identity provider that users authenticate with belongs in Ingress, next to the component that sends them there | Seguridad y operación · transversal |

- **Other architectures.** These base names cover most systems. When none fits a stage (a data pipeline, a machine learning system, a network, an on-premises platform), name the group after its stage or function in the same form ("Training", "Analytics", "Perimeter"). Never force a component into a group that misdescribes it.
- **Two paths.** When the flow has alternative or parallel paths (direct and fallback, online and batch, read and write), each path is its own group, named for the path.
- **Real boundaries inside the platform** (region, network, subnet, cluster, resource group) are drawn as a container with the group style and their real name, and the functional groups go inside them. Use this nesting only for boundaries the person mentioned.

**Placement.**

- *Groups are columns,* left to right in the order the main path reaches them. The main path is the chain that carries the request or the data from the first actor mentioned, through the platform's logic, to the last system it reaches directly, whatever the arrow types along the way. When static content and requests take different paths, the request path is the main one.
- *The main path is a straight horizontal line* passing through each group it visits. It sits on the middle row when something sits above it, and on the first row when nothing does. A simple pipeline is just this row.
- *Inside a group,* what a component reads or writes sits directly above it (or below, if above is taken), and a second step of the same stage sits to its right.
- *A second path* goes in its own group directly below the group it branches from, and continues to the right. Put it above instead when the group it branches from needs its bottom border free for a support arrow.
- *A component's own resources* (anything only that component reads or writes, such as a database, a bucket, a cache or a model) normally stay inside its group, directly above or below it, so the arrow is straight.
- *No row for one group.* When placing those resources would add a row of icons that every other group leaves empty, which usually happens with two or more of them, move them together into a group in the row below (named for what they are, usually Data). That group takes the columns where its icons sit. With two resources, both arrows leave the bottom of the component (`exitX=0.25` and `exitX=0.75`), one straight and one turning in the gap between the rows, and the component's label goes above it. With three or more, draw a single arrow to the border of that group, labeled with what travels. Never split the resources of one component between two groups.
- *A data group* (stores shared by several components) sits in the column right after the main-path stage that reads or writes it. When a later path (a second path, a worker) also uses it, that path reaches it with a bend; do not move the data group further right, because that leaves an empty column on the main path.
- *The cross-cutting group* is a single row across the bottom of the platform, spanning from the left edge of the first group to the right edge of the last, with its icons spread evenly across the whole width (equal gaps, first and last icon the same distance from the band's ends). Order them left to right by the column of the group that uses each one, so support arrows do not cross; a component that notifies someone outside goes last, next to that zone.
- *Support arrows.* For a technical audience, show how the platform uses its supporting components, with one gray arrow per supporting component, labeled with what travels ("secrets", "logs and traces"). A support arrow starts at the bottom border of a group that uses the component, not at an icon (set the group as the arrow's source, with `exitY=1` and an `exitX` that puts it straight above the target), and drops vertically into the band. When no group that uses it is above the target, the arrow takes one step: down from that group into the gap above the band, across, and down into the target. This keeps icon sides free for the flow and avoids long detours. When several groups use the same component, draw the arrow from one and say so in the label ("logs · all functions"). Never fan out an arrow from every component. An executive diagram has no support arrows.
- *Authentication* is part of the flow, not support: draw the identity provider under the entry component in Ingress with a main-path arrow between them labeled with the protocol ("OIDC sign-in").
- *Deployment* depends on where the tool lives. A deployment service of the platform's own cloud (AWS CodePipeline, Azure DevOps, Cloud Build) goes in the cross-cutting group, first on the left, with one gray arrow from its top to the border of the group it deploys to, labeled "deploys". An external tool (GitHub Actions, GitLab CI, Jenkins) is an actor: it goes in the actors zone, below the users, with one gray arrow that ends at the left border of the platform zone (the zone is the arrow's target), labeled "deploys". In both cases draw one arrow, not one per component.
- *Balance.* Place the platform's groups on a column grid. A group is as wide and as tall as its content needs, and its left and right edges fall on column edges. It spans into a neighboring column only when it has an icon in that column; never stretch a group just to fill a row. An empty cell is better than a hollow group. Groups that start in the same row share the same top, and the same height when each of them has icons in those rows; stacked groups of the same width share their left and right edges. The first and last columns end at the same distance from the platform's borders. Not allowed: an empty column on the main path, or a group whose box is more than half empty.
- *A second actor* goes directly below the first one and reaches the shared entry component from below. If the bottom of the entry component is taken (by the identity provider), both actors enter its left side, at `entryY=0.3` and `entryY=0.7`; this is the one case where two arrows share a side. *A third party or interface box* sits in the row of the component that calls it.
- *When two components want the same cell,* the later one along the main path moves one column to the right, together with whatever sits above and below it and everything after it.

**Arrows.**

- *Direction* follows the data or the request, from who starts to who receives, even when the receiver technically polls.
- *Type* is decided by one question: does the sender wait for the answer? If yes, it is a main-path arrow (blue), including an HTTPS call made from inside an asynchronous flow. Reading from or writing to a database or storage is a main-path arrow (blue), even when the data is files. An arrow is asynchronous (orange) when a message or file hands work to another component, which continues on its own: into or out of a queue, topic or event bus, a schedule that starts a job, or a file drop that triggers processing. Logs, metrics, configuration, secrets lookups and deployment (CI/CD) are gray: they support the system and are not part of the flow. A user signing in through an identity provider is a main-path arrow. Failure paths, dead-letter queues and alert notifications (an alarm that sends an email or message) are red.
- *Labels:* every arrow that crosses a zone border gets its protocol, plus one word for the action when the same pair of zones has more than one crossing ("HTTPS · charge") or for the schedule when the person gave one ("SFTP · nightly"). Keep these labels to 14 characters or fewer so they fit in the gap between zones with air on both sides. Inside a zone, label only the arrow that goes into a messaging component, with the event's name in one or two words.

**Names.** The component name is the official product name; a component that is not a product (a browser, "payment gateway") gets a plain descriptive name. The role under it says what it does in this system in at most three words, starting with a verb, so labels of neighboring icons never touch. For a technical audience, when the person gave a component's configuration, replace the role with `<role> · <detail>` kept under 26 characters ("Queues jobs · FIFO", "Serves API · Flex plan"); do not invent configuration. Title: `<system> · <what the view shows>`. Subtitle: one sentence.

### Size and spacing

The diagram should be as small as its content allows, because every unused pixel shrinks the text when the image is placed in a slide.

- Icons are 64 × 64, with origins on multiples of 10. Inside a group (or inside a zone without groups), icon origins step by 200 horizontally and 200 vertically. Between icons in different groups or zones, the distance comes from the margins below, keeping rows and columns aligned across groups.
- A group's border is at least 50 from the edge of its icons on the left and right and 60 below them (labels are wider than icons), and 50 above them for its title. Long names need more: a label is about 8 wide per character at size 13, and the border must be at least 20 beyond the widest label in the group ("Microsoft Entra External ID" is about 220 wide, so its group needs 100 on each side of the icon, not 50). When an icon in the top row of a group has its label above, give that group 90 above its icons instead. Groups that start in the same row share the same top: use the highest one. These margins are minimums: after placing everything, grow groups to line up as the Balance rule says.
- Neighboring groups are 40 apart horizontally. Rows of groups, and the cross-cutting band, are 60 apart vertically, which leaves room for arrows that turn there and for their labels.
- A zone's border is at least 40 beyond its groups (60 above them, for its title), or, for icons that are not in a group, 20 beyond their widest label and never less than 50 from the icon. The platform zone ends 40 below the lowest thing inside it, and the side zones end where it ends. An icon's two-line label ends about 40 below the icon. A side zone with a single actor stays narrow: balance comes from shared tops and bottoms, not from equal widths.
- An interface box is 180 × 50. Inside a system's zone, boxes are 40 from the border and stacked 30 apart; the system's name sits between them, centered.
- These margins are minimums. Round every container outward so that its x, y, width and height are multiples of 10.
- The gap between two zones is 100. The label of a crossing arrow sits in the middle of that gap. For a straight arrow, the label's `x` is `2 × (gap center − arrow start) / arrow length − 1`; for a bent arrow use the same formula along the path and check the result in the image.
- Start at x=40, y=20 with the title; the subtitle goes at y=60 and zones start at y=100. Do not stretch the layout to fill the page: the export crops to the content. With the fit-to-content canvas, set `pageWidth` and `pageHeight` to the right and bottom edges of the content plus 40.
- If a fixed page was requested, center the content on it instead of spreading it.
- Arrow waypoints fall on icon centers, so they end in 2 (origin + 32).

## 4. Standard style

Grid of 10, white background `#FFFFFF`, no shadows. A single typeface: Helvetica; add `fontFamily=Helvetica;` to every style below so the file looks the same on any machine. Main text color: `#232F3E`.

### Text

| Element | Size | Style |
|---|---|---|
| Diagram title | 26 | Main part in bold, complement in regular, top left |
| Subtitle | 14 | One line that says what the diagram shows, color `#5A6B7B` |
| Name of a system with its own identity, inside its zone | 20 | Bold, centered |
| Container title | 14 | Bold |
| Group title | 13 | Bold, color `#4A5A68` |
| Component name and role | 13 | Name in bold, role in italics on the line below |
| Arrow labels, notes and legend | 12 | Regular |

Use only those sizes; a small fixed scale is what makes diagrams from different days look like one family. They are large on purpose: most diagrams are read inside a slide, a document page or a chat preview, at half their real size or less. Keep text short: a component's role fits in three or four words.

Style of a free text:
`text;html=1;whiteSpace=wrap;strokeColor=none;fillColor=none;align=left;verticalAlign=middle;fontSize=<size>;fontColor=#232F3E;`

### Containers and boxes

- **External system or zone:** rounded rectangle, `#232F3E` border of 1.5, title top left. So the diagram does not look flat, each main zone gets a very soft, distinct background: `#F4F8FC` (application or client), `#F3FAF6` (platform or backend) and `#FBF7F2` (third parties). Groups and boxes inside the zone keep their own style; boxes stay white so they stand out against the zone background. With a corporate palette, use very light tints of the brand colors.
  `rounded=1;arcSize=2;absoluteArcSize=1;whiteSpace=wrap;html=1;fillColor=<zone background>;strokeColor=#232F3E;strokeWidth=1.5;verticalAlign=top;align=left;spacingLeft=12;spacingTop=6;fontSize=14;fontStyle=1;fontColor=#232F3E;`
- **Cloud platform (AWS):** the provider's group shape with its logo, filled with the platform background. Other providers use the zone style above with their logo icon in the corner.
  `points=[[0,0],[0.25,0],[0.5,0],[0.75,0],[1,0],[1,0.25],[1,0.5],[1,0.75],[1,1],[0.75,1],[0.5,1],[0.25,1],[0,1],[0,0.75],[0,0.5],[0,0.25]];outlineConnect=0;gradientColor=none;html=1;whiteSpace=wrap;fontSize=14;fontStyle=0;shape=mxgraph.aws4.group;grIcon=mxgraph.aws4.group_aws_cloud_alt;strokeColor=#232F3E;strokeWidth=1.5;fillColor=#F3FAF6;verticalAlign=top;align=left;spacingLeft=36;spacingTop=2;fontColor=#232F3E;dashed=0;`
- **Functional group:** gray dashed border, no fill, title on top. In a title with a qualifier, the base name is bold and the qualifier regular: set `fontStyle=0` and write `<b>Ingress</b> · single entry point`.
  `rounded=1;arcSize=3;absoluteArcSize=1;dashed=1;dashPattern=5 4;strokeColor=#879196;fillColor=none;verticalAlign=top;align=left;spacingLeft=12;spacingTop=6;fontColor=#4A5A68;fontSize=13;fontStyle=1;html=1;whiteSpace=wrap;`
- **Interface box or note** (an API, an entry point, the legend): white background, `#AAB7B8` border. In an interface box, the name in bold and under it what it is, in regular (`<b>REST API</b><br>order events`).
  `rounded=1;arcSize=8;whiteSpace=wrap;html=1;fillColor=#FFFFFF;strokeColor=#AAB7B8;fontColor=#232F3E;fontSize=12;`
- **Database without an official icon:** white cylinder with `#232F3E` border.
  `shape=cylinder3;whiteSpace=wrap;html=1;boundedLbl=1;backgroundOutline=1;size=8;fillColor=#FFFFFF;strokeColor=#232F3E;fontColor=#232F3E;fontSize=13;fontStyle=1;`

### Icons

- Use the **official icon of the vendor, platform or system**, because that is what readers recognize at a glance. draw.io already includes them: AWS in `mxgraph.aws4`, Azure in `img/lib/azure2/...`, Google Cloud in `mxgraph.gcp2`, plus Kubernetes, Cisco and others. Keep their official colors by category; do not recolor them.
- Get the exact name with the MCP's `search_shapes`. For AWS, prefer results whose style has `shape=mxgraph.aws4.resourceIcon` over the `aws3`, 3D or bare-glyph variants, and when the same service comes back in two colors use the one from the category list below. Without the MCP, do not invent names: a wrong one renders as an empty box. Use a generic shape and say so, or confirm the name in the visual review.
- For a system or product with its own logo, use its current logo as an embedded image. Confirm that the product's name and owner are up to date before placing it. Do not invent logos.
- If no official icon exists and the person allowed searching the internet, use the downloaded logo or icon at 64 × 64 with its original colors.
- If no official icon exists and there is no permission, do not leave a bare box: use a **generic draw.io icon** at 64 × 64 with the label below, choosing one that represents the function (users, phone or mobile app, server, database, folder or files, mail envelope, clock or scheduler, lock or identity, cloud, function). An external system with no closer match (a payment gateway, an ERP, a partner API) uses the server icon, `traditional_server`. Use a single family of generic icons across the diagram, in color `#232F3E` (the outlined general icons of `mxgraph.aws4.resourceIcon`, with `strokeColor=#232F3E;fillColor=#ffffff`, are square and work well in any cloud), and confirm in the image that none came out as an empty box.
- Only when there is neither an official icon nor a suitable generic one, use a generic shape in the same style (rounded box or cylinder) with the name in bold. Do not mix icon styles from different families for the same thing.
- **All icons the same size:** 64 × 64. Smaller icons disappear when the diagram is pasted into a slide or shared as a thumbnail.
- Label below the icon by default. Move it above or to a side only so that an arrow does not cross it.
- Use the service's **official name** (for example "Amazon S3", not "bucket").

Base style of an icon with the label below (AWS example):
`sketch=0;outlineConnect=0;fontColor=#232F3E;fillColor=<official color>;strokeColor=#ffffff;dashed=0;html=1;fontSize=13;aspect=fixed;shape=mxgraph.aws4.resourceIcon;resIcon=mxgraph.aws4.<service>;verticalLabelPosition=bottom;verticalAlign=top;align=center;spacingTop=-2;`

For the label above, replace the last four properties with `verticalLabelPosition=top;verticalAlign=bottom;align=center;spacingBottom=-2;`.

Libraries that come as images (Azure, and any result whose style has `image=`) use this base instead. Write the path relative, starting at `img/lib/...`, even if the search returns it with `https://app.diagrams.net/` in front, so the file works offline. These icons are not always square: give them a 64 × 64 box and let `aspect=fixed` fit them inside.
`image;aspect=fixed;html=1;image=img/lib/azure2/<category>/<Name>.svg;fontColor=#232F3E;fontSize=13;labelBackgroundColor=none;verticalLabelPosition=bottom;verticalAlign=top;align=center;spacingTop=-2;`

Two icons the search is known to miss: Amazon S3 is `resIcon=mxgraph.aws4.s3`, and Azure Blob Storage is `img/lib/azure2/general/Blob_Block.svg`.

Official AWS colors by category: compute `#ED7100`, integration and management `#E7157B`, storage `#7AA116`, databases `#C925D1`, networking `#8C4FFF` (this includes CloudFront and API Gateway), security `#DD344C`.

### Arrows

Always orthogonal (right angles), with a filled block head and the fewest crossings possible. Color and stroke change together, so that meaning never depends on color alone (color-blind readers and grayscale prints still work).

| Type | Color | Stroke | Width |
|---|---|---|---|
| Main or direct path (synchronous) | `#147EBA` blue | Solid | 2 |
| Alternate, fallback or asynchronous path | `#E07B00` orange | Dashed `8 4` | 2 |
| Logging and internal control | `#545B64` gray | Solid | 1 to 1.5 |
| Errors and alerts | `#DD344C` red | Dashed `2 3` | 1.5 |

Common base:
`edgeStyle=orthogonalEdgeStyle;rounded=0;html=1;endArrow=block;endFill=1;endSize=6;strokeColor=<color>;strokeWidth=<width>;fontSize=12;fontColor=<color>;labelBackgroundColor=#FFFFFF;jumpStyle=none;`

For the dashed stroke add `dashed=1;dashPattern=8 4;` or `dashed=1;dashPattern=2 3;`.

- Use only the types the diagram needs. A simple diagram can carry a single type.
- **One arrow per side of an icon.** Two arrows leaving the same side run side by side and read as one. The only exceptions are the two described in section 3: two actors entering the same component, and one component with two resources of its own in the row below. A component with three or four connections uses three or four different sides: place its neighbors so that this is possible (next on the main path to the right, a secondary target below, a supporting component above) before writing coordinates.
- A component's label goes on a side with no arrow (entering or leaving): below by default, above when the bottom carries an arrow. When all four sides carry arrows, put the label in the upper-right corner, which no orthogonal arrow crosses: replace the label properties of the base style with `labelPosition=right;verticalLabelPosition=top;align=left;verticalAlign=bottom;spacingLeft=-20;spacingBottom=4;`.
- No arrow may run through a title. A group's title occupies the top-left of the group, about 8 wide per character. Before writing an arrow that enters a group from above, compare its x with the end of the title: if it falls inside the title or within 20 of it, right-align that group's title (`align=right;spacingRight=12;`) instead of bending the arrow. If arrows cross the top near both corners, center the title (`align=center;`) in the space between them.
- Arrows are straight whenever source and target share a row or column. When a bend is needed, use one bend, or two with waypoints, and keep every segment at least 30 away from icons and labels it does not connect.
- Every arrow that crosses a boundary carries its protocol or action (for example "HTTPS · charge", "SFTP · nightly"), in the arrow's color and on a white background. The boundary crossings are where integrations break, so that is the information readers look for.
- With a **corporate palette**, replace the four colors with the brand's and keep the stroke difference between types.

### Numbered journey (technical audience, ordered flows)

- Circles of 28 × 28 with `#232F3E` fill, white border and a white bold number at 13, next to the point where each step happens.
  `ellipse;whiteSpace=wrap;html=1;aspect=fixed;fillColor=#232F3E;strokeColor=#FFFFFF;strokeWidth=1.5;fontColor=#FFFFFF;fontSize=13;fontStyle=1;`
- A "Journey" box 20 below the zones, starting at the left edge of the first zone and the same height as the legend row or taller, never wider than the space left of the legend, that tells each step in one line, with the number in bold. Use the note style with `align=left;verticalAlign=top;` and the title in bold. Translate the box title to the diagram's language.
- Between four and six steps, one per hop that matters. Merge trivial hops into one step. More than six means the diagram is telling too much.

### Legend

- It goes **only when the diagram uses two or more arrow types** or symbols that do not explain themselves. With a single type, leave it out.
- A single-row box 40 tall and about 220 wide per entry (text on one line, never wrapped), 20 below the zones and ending at the right edge of the last zone, without a title: each sample arrow (60 long) followed by its meaning, one after another on the same line. Always use the same four meanings (translated): "Synchronous call", "Asynchronous message", "Logging and control", "Error path". List only what appears in the diagram.

### Text boxes

- Size a text box to its content: 16 per line of text plus 24, and wide enough that no line wraps unexpectedly. Empty space inside a box looks unfinished.
- A notes panel goes below the zones, between the journey and the legend, only when the person gave decisions, constraints or figures worth keeping next to the picture (or asks for one). Three to six short lines, titled by what it holds ("Design decisions", "Cost notes"). Figures that change over time, such as prices and free-tier limits, are marked as estimates with the date, and checked against the provider's current page when you can search.

### What is left out

- No footer: no author, date or validation status.
- No "proposal" or "to be validated" marks on components, unless the person asks for them.
- No shadows, gradients or decoration.

## 5. Review before delivering

Generate the image, open it and review it. Image viewers shrink large images, which hides small text and cut edges: run the export with `--review` and look at the overview first, then at each full-size tile. Do not deliver without looking at it: XML that reads fine routinely renders with overlapping labels or arrows through boxes.

- No icon came out as an empty box.
- No text is cut off or overlapping icons, arrows or other text. Look specifically at every group title that has an arrow entering the group from above, and at every label longer than twenty characters against its group's border.
- No arrow is loose or crossing a box: every one leaves an element and reaches another (the samples in the legend are the exception).
- Nothing is missing compared with the XML: arrows, numbers, journey box and legend are all there, and the image is not cut: the last zone and the legend are fully visible with a blank margin after them.
- Icons are the same size and aligned to the grid; the main path is a straight line; spacing is even inside each group.
- With five or more platform components, none is outside a group. In a technical diagram every supporting component has exactly one arrow showing who uses it. When the architecture includes sign-in, it is visible as part of the flow; do not invent it when the person described the components and sign-in is not among them.
- Shrink test: the component names are still readable with the image shown 1000 px wide. If they are not, the diagram has too many columns for one view: split it.
- No icon has two arrows on the same side, apart from the two exceptions in section 3.
- Balance: all zones share top and bottom; groups sit on the column grid and share tops and edges where they line up; the cross-cutting band spans the full width of the groups. No empty column on the main path, no group more than half empty, and no group wider than the columns its icons use.
- Squint test: with the image shrunk until text is unreadable, the shapes still read as an aligned grid, with no large hollow box and no side visibly heavier than the other.
- Names of services, systems and vendors are written the same way across the diagram.
- All text is in one language (see Language).
- The legend matches the arrow types actually used.
- If the diagram has a journey, the numbers in the diagram and in the box match.

Fix and regenerate until everything passes.

## 6. Deliverables

1. **PNG** at double resolution (scale 2), white background. It is the base output and the one shown to the person.
2. **`.drawio`**, editable, with the same name as the PNG.
3. **SVG** only if the person asks for it: ask when delivering.

File name in lowercase with underscores that says what it shows, for example `erp_crm_integration_architecture.png`. Save them where the person keeps their deliverables; if there is no defined place, use the current working folder and say where they are.

After any change to the `.drawio`, regenerate the PNG so they never drift apart.

## 7. Later changes

When an adjustment is requested, edit the existing `.drawio` instead of redoing it, keep the style and regenerate the PNG. If the person moved things by hand in draw.io, work on their version so their adjustments are not lost. Change only what was asked and say what changed.
