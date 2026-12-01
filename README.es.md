<h1 align="center">drawio-architecture-diagrams</h1>

<p align="center">
  <b>Diagramas de arquitectura hechos por tu agente de código que parecen dibujados por la misma persona.</b>
</p>

<p align="center">
  <a href="README.md">English</a> |
  <a href="README.es.md">Español</a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/versión-1.1.2-blue?style=for-the-badge" alt="Versión 1.1.2">
  <a href="LICENSE"><img src="https://img.shields.io/badge/licencia-MIT-green?style=for-the-badge" alt="Licencia MIT"></a>
  <img src="https://img.shields.io/badge/salida-.drawio_+_PNG-F08705?style=for-the-badge" alt="Salida: .drawio y PNG">
  <img src="https://img.shields.io/badge/idioma_del_diagrama-el_tuyo-purple?style=for-the-badge" alt="Idioma del diagrama: el tuyo">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Claude_Code-plugin-D97757?style=flat-square" alt="Plugin de Claude Code">
  <img src="https://img.shields.io/badge/Claude.ai-skill-D97757?style=flat-square" alt="Skill de Claude.ai">
  <img src="https://img.shields.io/badge/Codex-compatible-000000?style=flat-square" alt="Codex">
  <img src="https://img.shields.io/badge/GitHub_Copilot-compatible-000000?style=flat-square" alt="GitHub Copilot">
  <img src="https://img.shields.io/badge/OpenCode-compatible-000000?style=flat-square" alt="OpenCode">
</p>

<p align="center">
  <img src="docs/example.png" alt="Arquitectura de pedidos de una tienda en línea ficticia en AWS, dibujada por un agente con esta skill" width="900">
</p>

<p align="center">
  <sub>Dibujado por un agente con esta skill a partir de una petición corta en español, sin retoques manuales. <a href="skills/drawio-architecture-diagrams/assets/example.drawio">Archivo editable</a>.</sub>
</p>

---

**Alcance:** arquitectura de software e integración entre sistemas, en nivel técnico o ejecutivo, en cualquier nube, plataforma o stack. No procesos de negocio, secuencias ni modelos de datos.

Una skill para agentes que fija **cómo** se ve un diagrama de arquitectura o de integración, para que tú solo digas **qué** lleva. Describes los sistemas y cómo se conectan; el agente devuelve un `.drawio` editable y un PNG con iconos oficiales, zonas claras, flechas por tipo y leyenda, igual cada vez.

## Contenido

- [Por qué](#por-qué)
- [Cómo funciona](#cómo-funciona)
- [Qué obtienes](#qué-obtienes)
- [Ejemplos](#ejemplos)
- [Qué agrega](#qué-agrega)
- [Cómo se compara con otras skills de draw.io](#cómo-se-compara-con-otras-skills-de-drawio)
- [Inicio rápido](#inicio-rápido)
- [Uso](#uso)
- [El estilo de un vistazo](#el-estilo-de-un-vistazo)
- [Requisitos](#requisitos)
- [Qué hay dentro](#qué-hay-dentro)
- [Preguntas frecuentes](#preguntas-frecuentes)
- [Contribuir](#contribuir)
- [Licencia](#licencia)

## Por qué

Pídele dos veces a un agente un diagrama de arquitectura y obtienes dos dibujos distintos: otros colores, otros tamaños de icono, otras flechas, a veces una caja donde debía ir un logo. Cada uno necesita limpieza antes de entrar a un documento, y varios juntos nunca se ven como un conjunto.

Esta skill le da al agente un sistema de diseño pequeño y estricto, y una rutina de revisión:

- **Consistente.** La misma tipografía, separaciones, colores y significado de flechas en cada diagrama, en cualquier nube.
- **Legible.** Un solo sentido de lectura, un solo nivel de detalle y etiqueta en cada cruce de frontera.
- **Verificado.** El agente exporta la imagen, la mira y corrige encimados e iconos vacíos antes de mostrártela.
- **Editable.** Recibes el `.drawio` fuente, no solo una imagen.

## Cómo funciona

```
┌──────────────────────────────────────────────────────────────────┐
│ 1. PIDES                                                         │
│    "Diagrama cómo el ERP manda facturas al CRM pasando por Azure"│
└──────────────────────────────────────────────────────────────────┘
                                 │
                                 ▼
┌──────────────────────────────────────────────────────────────────┐
│ 2. REVISA Y PREGUNTA                                             │
│    Busca draw.io de escritorio y el MCP de draw.io en tu equipo  │
│    Hace como máximo cinco preguntas, cada una con valor por      │
│    defecto                                                       │
└──────────────────────────────────────────────────────────────────┘
                                 │
                                 ▼
┌──────────────────────────────────────────────────────────────────┐
│ 3. DIBUJA                                                        │
│    Busca el icono oficial de cada servicio                       │
│    Escribe el diagrama con coordenadas exactas en el estilo fijo │
└──────────────────────────────────────────────────────────────────┘
                                 │
                                 ▼
┌──────────────────────────────────────────────────────────────────┐
│ 4. EXPORTA Y REVISA                                              │
│    Exporta a PNG, abre la imagen y la compara contra una lista   │
│    Corrige y vuelve a exportar hasta que nada se encime ni falte │
└──────────────────────────────────────────────────────────────────┘
                                 │
                                 ▼
┌──────────────────────────────────────────────────────────────────┐
│ 5. ENTREGA                                                       │
│    PNG a doble resolución + .drawio editable (+ SVG si lo pides) │
└──────────────────────────────────────────────────────────────────┘
```

## Qué obtienes

| | |
|---|---|
| **Iconos oficiales** | AWS, Azure, Google Cloud, Kubernetes, Cisco y el resto de la biblioteca de draw.io, a un solo tamaño y con sus colores oficiales |
| **Zonas** | La nube en el contenedor de su proveedor, con su logo y su contexto (región, ambiente); los sistemas que integras como caja propia con las interfaces que exponen; cada una con su fondo suave |
| **Grupos por función** | Cada componente vive en un grupo con el nombre de su etapa: entrada, procesamiento, datos, mensajería, más un grupo por camino cuando hay dos, y una banda transversal de seguridad y operación |
| **Flechas por tipo** | Síncrona, asíncrona, control interno y errores, distinguidas por color y trazo |
| **Recorrido numerado** | Para audiencia técnica, cuando el diagrama cuenta un flujo con orden: números en el diagrama y un recuadro que los narra |
| **Soporte e inicio de sesión** | La autenticación de los usuarios se dibuja como parte del flujo; secretos, monitoreo y despliegue aparecen con una flecha cada uno que muestra quién los usa |
| **Panel de notas** | Las decisiones de diseño o restricciones que diste, junto al dibujo |
| **Leyenda** | Solo cuando el diagrama usa más de un tipo de flecha |
| **Tu idioma** | Las preguntas, las respuestas y cada etiqueta siguen el idioma en el que escribes |
| **Tu marca** | Cambia la paleta estándar por tus colores institucionales respondiendo una pregunta |
| **Cambios posteriores** | El agente edita el archivo existente, conserva tus ajustes manuales y regenera la imagen |

## Ejemplos

**Una vista técnica.** Tres zonas del mismo alto, el contenedor de AWS con sus grupos, el inicio de sesión como parte del flujo, flechas de soporte a secretos y bitácoras, recorrido numerado y leyenda. Se pidió en español, así que todas las etiquetas están en español. Es la imagen del inicio de la página.

**Una integración densa con dos caminos.** Dos sistemas con sus interfaces, un camino directo y uno de respaldo como grupos separados, rutas de error, una banda transversal con sus flechas de soporte y un recorrido de seis pasos.

<p align="center">
  <img src="docs/example_middleware_two_paths.png" alt="Middleware entre un sistema de almacén y un ERP en AWS, con camino directo y camino de respaldo" width="900">
</p>

**Una vista técnica en Azure.** Inicio de sesión, despliegue desde CI/CD, detalle de configuración bajo cada componente, flechas de soporte, recorrido y un panel con las decisiones de diseño que venían en el pedido.

<p align="center">
  <img src="docs/example_azure_serverless.png" alt="Aplicación web serverless en Azure con inicio de sesión, despliegue, monitoreo y decisiones de diseño" width="900">
</p>

**Una vista ejecutiva.** La misma skill con la audiencia en ejecutiva: solo el flujo principal, sin componentes de soporte ni recorrido. El ERP y el CRM aparecen como cajas propias con la interfaz que cada uno expone. Se pidió en inglés.

<p align="center">
  <img src="docs/example_azure_integration.png" alt="Vista ejecutiva de una integración nocturna de ERP a CRM pasando por Azure" width="900">
</p>

Los cuatro archivos fuente están en [`skills/drawio-architecture-diagrams/assets/`](skills/drawio-architecture-diagrams/assets/). Ábrelos en draw.io para ver cómo están armados.

## Qué agrega

Un agente capaz ya dibuja un diagrama correcto por su cuenta. Lo que la skill agrega es lo que lo deja listo para un documento:

| | Un agente por su cuenta | Con la skill |
|---|---|---|
| Zonas | Solo la nube es un contenedor; clientes y terceros quedan sueltos | Una zona por cada frontera real, todas del mismo alto, cada una con su fondo |
| Grupos por función | Ninguno | Cada componente en un grupo con el nombre de su etapa, en una cuadrícula alineada |
| Flechas | Un solo estilo para todo | Síncrona, asíncrona, soporte y error se distinguen por color y trazo, con leyenda |
| Acomodo | Donde quepan las cosas | Camino principal en línea recta, un segundo camino en su propio grupo, seguridad y operación en una banda |
| Piezas de soporte | Suelen faltar, o se conectan con todo | Inicio de sesión en el flujo; secretos, monitoreo y despliegue con una flecha cada uno |
| Etiquetas | Algunas quedan sobre bordes | Se revisan en la imagen exportada y se mueven |
| Siguiente diagrama | Otro estilo distinto | El mismo estilo y las mismas reglas de acomodo |

## Cómo se compara con otras skills de draw.io

Hay varias skills buenas que generan archivos de draw.io, incluida la [oficial del equipo de draw.io](https://github.com/jgraph/drawio-mcp), que cubre cualquier tipo de diagrama. Esta es más acotada a propósito: solo hace diagramas de arquitectura y de integración, y dedica sus reglas a que salgan consistentes y revisados. Usa el MCP oficial de draw.io para buscar iconos, así que las dos se complementan. Si necesitas diagramas de flujo, ERD o UML, usa una skill general de draw.io; si necesitas un conjunto de diagramas de arquitectura que se vean como una familia, usa esta.

## Inicio rápido

### Claude Code

```
/plugin marketplace add emmanuel-esquivel/drawio-architecture-diagrams
/plugin install drawio-architecture-diagrams@drawio-architecture-diagrams
```

Después agrega el MCP de draw.io para que el agente pueda buscar el nombre exacto de los iconos (recomendado):

```
claude mcp add drawio -- npx -y @drawio/mcp
```

<details>
<summary><b>Cualquier agente, con el CLI de skills</b></summary>

```
npx skills add emmanuel-esquivel/drawio-architecture-diagrams
```

</details>

<details>
<summary><b>Claude Code, sin el sistema de plugins</b></summary>

Copia la carpeta `skills/drawio-architecture-diagrams` a `~/.claude/skills/` (todos tus proyectos) o a `.claude/skills/` dentro de un proyecto.

</details>

<details>
<summary><b>Claude.ai y Claude de escritorio</b></summary>

Comprime la carpeta `skills/drawio-architecture-diagrams` en un `.zip` y súbela en Configuración > Capacidades > Skills.

</details>

<details>
<summary><b>Codex, GitHub Copilot en VS Code y OpenCode</b></summary>

Copia la carpeta `skills/drawio-architecture-diagrams` a la carpeta de skills o instrucciones de tu herramienta, o pide al agente que lea `SKILL.md` antes de dibujar. Con `SKILL.md` basta; los demás archivos solo ahorran tiempo.

Cómo registrar el MCP de draw.io en cada herramienta está en [`references/setup.md`](skills/drawio-architecture-diagrams/references/setup.md) (en inglés).

</details>

## Uso

Pide con lenguaje natural. La skill se activa sola cuando la petición trata de un diagrama de arquitectura o de integración.

```
Hazme el diagrama de arquitectura de este proyecto.
```

```
Diagrama cómo el ERP manda facturas al CRM pasando por Azure. Audiencia ejecutiva, 16:9.
```

```
Diagram the integration between the mobile app, the backend and the payment gateway.
```

```
En el diagrama que hiciste, agrega una caché delante de la base de datos y regenera el PNG.
```

### Las cinco preguntas

El agente las hace en un solo mensaje y se salta las que ya respondiste. Si dejas una en blanco, toma el valor por defecto.

| # | Pregunta | Por defecto |
|---|---|---|
| 1 | Lienzo: ajustado al contenido, o una página fija (16:9, 4:3, carta, A4, A3) | Ajustado al contenido |
| 2 | Audiencia: ejecutiva (solo el flujo principal) o técnica (componentes de soporte, recorrido, detalle) | Técnica |
| 3 | Paleta: estándar o institucional | Estándar |
| 4 | Recorrido numerado (no se pregunta) | Activo en diagramas técnicos que cuentan un flujo con orden |
| 5 | Iconos de internet, solo si algún componente no tiene icono oficial | Iconos genéricos de draw.io |

## El estilo de un vistazo

**Flechas.** El color y el trazo cambian juntos, para que el significado sobreviva a una impresión en grises y al daltonismo.

| Tipo | Color | Trazo |
|---|---|---|
| Camino principal o directo (síncrono) | `#147EBA` azul | Continuo, 2 |
| Camino alterno, de respaldo o asíncrono | `#E07B00` naranja | Punteado largo, 2 |
| Registro y control interno | `#545B64` gris | Continuo, 1 a 1.5 |
| Errores y alertas | `#DD344C` rojo | Punteado corto, 1.5 |

**Zonas.** `#F4F8FC` para aplicaciones y clientes, `#F3FAF6` para la plataforma y `#FBF7F2` para terceros.

**Texto.** Helvetica en cuatro tamaños: 26 para el título, 14 para subtítulo y títulos de zona, 13 para grupos y componentes, 12 para etiquetas de flecha y notas. Los iconos miden 64 × 64. Los tamaños son grandes a propósito, porque los diagramas casi siempre se leen dentro de una diapositiva o un documento a la mitad de su tamaño real.

**Acomodo.** Todas las zonas comparten borde superior e inferior. Dentro de la plataforma, los grupos forman una cuadrícula alineada: el camino principal en línea recta, un grupo por etapa, un segundo camino en su propio grupo, y seguridad y operación en una banda al fondo con una flecha de soporte por componente.

**Lo que se deja fuera a propósito.** Pies de página, sellos de "borrador", sombras, degradados y decoración.

Las reglas completas, con los estilos exactos de draw.io, están en [`SKILL.md`](skills/drawio-architecture-diagrams/SKILL.md) (en inglés).

## Requisitos

| Pieza | Para qué | ¿Obligatoria? |
|---|---|---|
| [draw.io de escritorio](https://github.com/jgraph/drawio-desktop/releases) | Exportar a PNG y SVG | Necesaria para que el agente genere y revise la imagen |
| MCP de draw.io (`@drawio/mcp`) | Buscar el nombre exacto de unos 10,000 iconos | Recomendada |
| Node.js | Ejecutar el MCP con `npx` | Solo si usas el MCP |

Todo es gratuito y no requiere cuenta. El agente revisa lo que tienes antes de dibujar y nunca instala nada sin preguntar. Sin draw.io de escritorio igual recibes el `.drawio`, con los pasos para exportarlo tú.

## Qué hay dentro

```
.claude-plugin/
  plugin.json                 Manifiesto del plugin de Claude Code
  marketplace.json            Permite instalarlo en Claude Code desde este repositorio
docs/                         Imágenes de este README
skills/
  drawio-architecture-diagrams/
    SKILL.md                  La skill: reglas de estilo, preguntas y lista de revisión
    references/providers.md   Iconos, contenedores y logos por proveedor y plataforma
    references/setup.md       Pasos de instalación, se lee solo si falta algo
    scripts/export_drawio.py  Encuentra draw.io en Windows, macOS o Linux y exporta
    assets/                   Diagramas de ejemplo terminados
    evals/                    Tres peticiones de prueba para revisar la skill tras un cambio
CHANGELOG.md
LICENSE
```

## Preguntas frecuentes

**¿Por qué draw.io y no Mermaid o un generador de imágenes?**
Porque el resultado tiene que poder editarlo alguien que no programa, y tiene que usar los iconos reales de cada proveedor. draw.io permite ubicar todo con exactitud, trae las bibliotecas oficiales de iconos y abre gratis en cualquier equipo. Mermaid acomoda las cosas por su cuenta y los generadores de imágenes devuelven una imagen que no se puede corregir.

**¿Qué pasa si no tengo instalado draw.io de escritorio?**
El agente te avisa antes de dibujar y te ofrece instalarlo. Si no quieres, igual recibes el archivo `.drawio` y los pasos para exportar la imagen tú en app.diagrams.net. Lo único que se pierde es que el agente revise la imagen.

**¿Necesito el MCP de draw.io?**
No, pero los diagramas salen mejor con él. Con el MCP el agente busca el nombre exacto de cada icono. Sin él usa los nombres que recuerda y comprueba en la imagen exportada que ninguno haya salido vacío.

**¿Qué nubes y productos cubre?**
Cualquiera. Las reglas no dependen del proveedor; solo cambian los detalles de iconos, que están en [`references/providers.md`](skills/drawio-architecture-diagrams/references/providers.md), con AWS, Azure, Google Cloud, Kubernetes, instalaciones locales y SaaS. La biblioteca de draw.io ya incluye sus iconos.

**¿Puedo usar los colores de mi empresa en lugar de los estándar?**
Sí. Dilo cuando el agente pregunte por la paleta y dale los colores o el manual de marca. Sustituye los cuatro colores de flecha y los fondos de zona, y conserva la diferencia de trazo entre tipos de flecha.

**¿Cómo cambio un diagrama después de la entrega?**
Pide el cambio en la misma conversación o indícale al agente el archivo `.drawio`. Edita ese archivo, cambia solo lo que pediste y regenera el PNG. Si moviste cosas a mano en draw.io, trabaja sobre tu versión.

**Mi sistema tiene decenas de componentes. ¿Cabe?**
Al pasar de unos 25 componentes, el agente parte el diagrama en una vista general y vistas de detalle y te avisa, porque un solo diagrama saturado no se puede leer a tamaño de pantalla.

**¿Qué tipos de diagrama no hace?**
Procesos de negocio (BPMN), secuencia, modelo de datos, organigramas o cadenas de valor. Sí dibuja una vista ejecutiva de qué sistemas hablan con cuáles. Para lo demás, el agente avisa que queda fuera y pregunta cómo quieres seguir.

## Contribuir

Los issues y pull requests son bienvenidos. Si cambias `SKILL.md`, vuelve a correr las peticiones de `evals/` y adjunta las imágenes resultantes, porque el estilo se juzga viéndolo. Con Claude Code, desde la carpeta de la skill:

```
claude plugin eval . --allow-tools Write,Edit,Bash
```

## Licencia

[MIT](LICENSE). Los iconos que la skill descarga conservan la licencia de su fuente, y las marcas pertenecen a sus dueños. Los diagramas de ejemplo describen sistemas ficticios.
