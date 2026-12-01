# Providers: icons, containers and logos

`SKILL.md` holds every rule and they apply the same to any provider. This file holds only what changes from one icon library to another: which search results to prefer, which container and logo exist, and known gaps. Read the sections for the providers and platforms that appear in the diagram before drawing.

In every case:

- Look up each icon with `search_shapes`. From the result keep only what identifies the icon (`shape`, `resIcon`, `prIcon` or `image`, and the official `fillColor`). Size (64 × 64), font and label position come from the base style in `SKILL.md`, section 4.
- Results come in three forms. A named shape (`shape=mxgraph.<library>...`) or an embedded image (`image=data:image/svg+xml,...`) work offline and are always fine. A path under `https://app.diagrams.net/img/lib/...` is the built-in library: drop the prefix and keep `img/lib/...`. Only `icons.diagrams.net` is hosted on the internet and needs the person's permission (question 5 in section 2).
- Replace a result's own `labelBackgroundColor` with `labelBackgroundColor=none`, so labels do not draw white patches on a zone.
- Keep the official colors of each library; never recolor a provider's icons.
- When the search returns several variants of the same service, prefer the current icon set described below, and use one set for the whole diagram.

## AWS

- **Icons:** prefer `shape=mxgraph.aws4.resourceIcon;resIcon=mxgraph.aws4.<service>` over the `aws3`, 3D and bare-glyph variants.
  `sketch=0;outlineConnect=0;fontColor=#232F3E;fillColor=<official color>;strokeColor=#ffffff;dashed=0;html=1;fontSize=13;aspect=fixed;shape=mxgraph.aws4.resourceIcon;resIcon=mxgraph.aws4.<service>;fontFamily=Helvetica;verticalLabelPosition=bottom;verticalAlign=top;align=center;spacingTop=-2;`
- **Colors by category,** used when a service comes back in two colors: compute `#ED7100`, integration and management `#E7157B`, storage `#7AA116`, databases `#C925D1`, networking `#8C4FFF` (this includes CloudFront and API Gateway), security `#DD344C`.
- **Container:** the AWS Cloud group shape, which carries the logo.
  `points=[[0,0],[0.25,0],[0.5,0],[0.75,0],[1,0],[1,0.25],[1,0.5],[1,0.75],[1,1],[0.75,1],[0.5,1],[0.25,1],[0,1],[0,0.75],[0,0.5],[0,0.25]];outlineConnect=0;gradientColor=none;html=1;whiteSpace=wrap;fontSize=14;fontStyle=0;shape=mxgraph.aws4.group;grIcon=mxgraph.aws4.group_aws_cloud_alt;strokeColor=#232F3E;strokeWidth=1.5;fillColor=#F3FAF6;verticalAlign=top;align=left;spacingLeft=36;spacingTop=2;fontColor=#232F3E;dashed=0;fontFamily=Helvetica;`
  Title: `<b>AWS Cloud</b>` plus the context the person gave (`· region us-east-1`).
- **Known gap:** the search does not return Amazon S3; use `resIcon=mxgraph.aws4.s3` with fill `#7AA116`.

## Microsoft Azure

- **Icons:** the `azure2` library comes as images. Write the path relative (`img/lib/azure2/<category>/<Name>.svg`) even when the search returns it with `https://app.diagrams.net/` in front. These icons are not always square: give them a 64 × 64 box and let `aspect=fixed` fit them.
  `image;aspect=fixed;html=1;image=img/lib/azure2/<category>/<Name>.svg;fontColor=#232F3E;fontSize=13;labelBackgroundColor=none;fontFamily=Helvetica;verticalLabelPosition=bottom;verticalAlign=top;align=center;spacingTop=-2;`
- **Container:** no container shape exists. Use the zone style from `SKILL.md` with the logo `img/lib/azure2/other/Azure_A.svg` at 28 × 28 in the top-left corner and the title indented (`spacingLeft=52;spacingTop=10;`). Title: `<b>Microsoft Azure</b>` plus the context the person gave.
- **Known gap:** the search does not return Blob Storage directly; use `img/lib/azure2/general/Blob_Block.svg`.

## Google Cloud

- **Icons:** prefer the current Google Cloud icons, which the search returns as embedded images (`image=data:image/svg+xml,...`, often with `editableCssRules=.*`). Keep the whole `image=` value as returned. Use the older `mxgraph.gcp2` and `mxgraph.gcp3` shapes only for a service the current set does not have, and check in the image that they are not stretched or empty.
  `editableCssRules=.*;html=1;shape=image;aspect=fixed;imageAspect=0;image=<as returned>;fontColor=#232F3E;fontSize=13;labelBackgroundColor=none;fontFamily=Helvetica;verticalLabelPosition=bottom;verticalAlign=top;align=center;spacingTop=-2;`
- **Container:** no container shape and no Google Cloud logo in the library. Use the zone style with the title only: `<b>Google Cloud</b>` plus the context the person gave. Add a logo only if the person allowed logos from the internet.

## Kubernetes

- **Icons:** `shape=mxgraph.kubernetes.icon2;prIcon=<resource>` (pod, deploy, svc, ing, cm, secret and so on), fill `#2875E2`, stroke white. Kubernetes resources are drawn with these icons whatever the cloud underneath.
- **Cluster:** a cluster is a real boundary: draw it as a container with the group style and its real name ("GKE cluster", "EKS cluster", "on-premises cluster"), with the functional groups inside. The Kubernetes logo exists as an embedded image (search "kubernetes logo") and can go at 28 × 28 in the container's corner.
- A managed cluster service (EKS, AKS, GKE) uses its provider's icon where one component stands for the whole cluster.

## On-premises and private data centers

- **Zone:** the zone style, titled by the site or system ("Data center · Monterrey", "ERP · on-premises"). Do not use a cloud container.
- **Icons:** the generic family from `SKILL.md` (server, database, folder, users). For a named product (an ERP, a mainframe, a legacy app) follow the "system with its own identity" rule: its own zone with interface boxes, logo only with permission.
- Networking products (Cisco and others) have their own libraries; search them by name and keep their colors.

## SaaS and other products

- A SaaS the platform integrates with is a system with its own identity: its own zone with interface boxes.
- When the search returns its logo as an embedded image or named shape, it can be used. A logo under `icons.diagrams.net` or downloaded from the vendor needs the person's permission.

## More than one provider

- Each provider gets its own zone and container, drawn as its section above says, all sharing top and bottom.
- Do not mix icon sets for the same kind of thing across providers when a generic icon would read better; keep each provider's official icons inside its own zone.
