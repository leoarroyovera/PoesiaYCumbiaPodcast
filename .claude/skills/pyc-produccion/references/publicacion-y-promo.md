# Publicación y promoción

## Orden de salida de cada tomo
| Día | Qué |
|---|---|
| E−5 | Teaser 1 en Instagram, TikTok y YouTube Shorts: el gancho del tomo (15–30 s), sin revelar el remate. |
| E−2 | Teaser 2: carátula del tomo + fecha y hora del estreno en la radio. Historia con cuenta regresiva. |
| **E** | **Estreno en Poesía y Cumbia Radio** a una hora fija. Historia "Estreno ahora" con el enlace a la radio. |
| E+1 | Publicación en plataformas (Spotify, Apple Podcasts, YouTube, etc.). Historia "Disponible". |
| E+2 … E+10 | 3–5 clips verticales, uno cada 2 días. El remate se publica último. |
| E+14 | Empieza el teaser del tomo siguiente (cadencia de 3 semanas). |

## Estreno en la radio
- La radio corre AzuraCast (`../PoesiaYCumbiaAzuracast`). El estreno va como playlist programada de una sola vez, con fecha y hora, o con el mismo mecanismo que ya usan los bloques con intro (`[intro] Tu Tarde BKN`, `[intro] Noche de Cucharitas`). Antes del estreno se confirma con el autor cuál de las dos.
- La radio ya tiene bloques llamados *Tu Tarde BKN* y *Noche de Cucharitas*: es una buena oportunidad de promo cruzada, y el guion puede hacerles guiños.
- Las repeticiones van en una franja fija semanal mientras dure la temporada.

## Paquete de publicación (lo prepara Claude en `temporada-2/tomo-NN-slug.md`, sección "Publicar")
- **Título:** `Tomo NN · <Título>` (igual en todas las plataformas).
- **Descripción** corta (2–3 líneas, en la voz de Antonio) y larga (con créditos).
- **Capítulos con minutaje** (YouTube y Spotify) sacados de la escaleta final.
- **Tracklist** con artista y tema, y **poemas** con autor.
- Etiquetas y hashtags.
- Textos para cada teaser y clip (copy + texto en pantalla).

## Carátulas
- Plantillas SVG en `Guion/Promos/00-Caratula SVG/`; la T1 terminada está en `Guion/Promos/Done/`.
- Por tomo: cuadrada de 3000×3000 (plataformas), vertical de 1080×1920 (historias y clips) y horizontal de 1920×1080 (YouTube).

## Clips verticales
- 30–60 s, con subtítulos quemados (palabras clave destacadas) y forma de onda o imagen fija animada.
- Se eligen por chiste autónomo: que se entienda sin contexto.
- Un clip por tipo: el puente poema→cumbia, la irrupción más absurda, un detalle de nombres y lugares, y el remate (el último).
- Las transcripciones con minutaje (Whisper) sirven para ubicar los momentos y generar los subtítulos.
