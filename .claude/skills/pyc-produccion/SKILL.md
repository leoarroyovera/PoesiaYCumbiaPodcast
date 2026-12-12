---
name: pyc-produccion
description: Lleva un tomo de "Poesía y Cumbia" desde el Guion Final aprobado hasta su publicación. Arma el kit de grabación (guion por voz, fichas de voces con cadenas de Adobe Audition, cue sheet de música y SFX), revisa la mezcla, prepara el estreno en Poesía y Cumbia Radio, el paquete para las plataformas de podcast y la promoción en Instagram, TikTok y YouTube.
---

# Poesía y Cumbia: producción

Parte de un **Guion Final** aprobado en `temporada-2/tomo-NN-slug.md` (lo escribe `pyc-guionista`). El autor graba todas las voces y edita en Adobe Audition. Claude prepara los documentos y las herramientas; no graba ni edita el audio por él.

## Lee primero
- [references/voces.md](references/voces.md): principios de voz, cadenas de medio (teléfono, WhatsApp, Zoom, cassette, terreno…), fichas por tipo de voz, mezcla y loudness.
- [references/publicacion-y-promo.md](references/publicacion-y-promo.md): orden de salida, estreno en la radio, paquete de publicación, carátulas y clips.
- `.claude/skills/pyc-guionista/references/aprendizajes.md`: también manda aquí.

## Pasos
1. **Kit de grabación.** Se agrega al archivo del tomo, en una sección "Kit de grabación":
   - **Reparto:** cada personaje con su ficha (ejecución, posición de micro, medio, cadena de Audition, frase de calentamiento). Si un personaje no está en `voces.md`, se crea su ficha y se agrega ahí.
   - **Guion por voz:** todas las líneas de cada personaje juntas, numeradas con la escena, con la réplica anterior como pie.
   - **Cue sheet:** música (artista – tema, fragmento, cómo entra/sale), SFX y ambientes en orden y con el bloque.
   - **Pistas sugeridas de la sesión multipista:** Antonio, Llamadas, Invitados, Música, SFX, Ambiente.
2. **Grabación y edición** (el autor). Si sirve, Claude transcribe la toma con Whisper para comparar con el guion y marcar líneas faltantes o cambios.
3. **Revisión de la mezcla.** Con el MP3 exportado, Claude mide la duración y el loudness con ffmpeg (`loudnorm` en modo análisis) y lo compara con el objetivo de −16 LUFS / −1 dBTP y 15–20 min.
4. **Publicación.** Paquete de publicación (título, descripciones, capítulos, tracklist, poemas, hashtags) en la sección "Publicar" del tomo. Confirmar con el autor la fecha y hora del estreno en la radio.
5. **Promoción.** Selección de 3–5 clips con su minutaje (desde la transcripción del master), copy de cada pieza y calendario según `publicacion-y-promo.md`.
6. **Retro.** Las correcciones del autor van a `aprendizajes.md`. Al cerrar cada paso aprobado, haz commit.

## Herramientas locales
- ffmpeg: `C:/Users/Usuario/Downloads/Utils/ffmpeg/ffmpeg` (no está en el PATH).
- Transcribir: `python herramientas/transcribir.py <audio o carpeta> <salida>` (genera `[mm:ss] texto`).
- faster-whisper está instalado. CUDA no carga (falta `cublas64_12.dll`): usa `device="cpu"`, modelo `small`, `compute_type="int8"`. Decodifica el audio con ffmpeg a float32 mono de 16 kHz y pásale el arreglo (la versión instalada de PyAV choca con faster-whisper al abrir el archivo directo).
- Los audios y videos no van al repo (ver `.gitignore`).
