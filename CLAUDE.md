# Poesía y Cumbia

Podcast cómico guionizado: el poeta Antonio Vera conduce un programa cultural en una radio comunal y siempre termina en el absurdo. Este repo es la fuente de verdad de la Temporada 2: guiones, producción, publicación y promoción. Todo en español.

## Skills
- `.claude/skills/pyc-guionista/`: premisas, escaletas y guiones por rondas. Úsala para todo lo de escritura y para registrar el feedback del autor.
- `.claude/skills/pyc-produccion/`: del Guion Final a la publicación (kit de grabación, voces y cadenas de Audition, revisión de mezcla, estreno en la radio, paquete para plataformas, clips y calendario).

## Estructura
- `temporada-2/plan.md`: calendario, hilo de temporada y propuesta de tomos.
- `temporada-2/tomo-NN-slug.md`: un archivo por tomo, con todas sus rondas, el Guion Final, el kit de grabación y la sección Publicar.
- `herramientas/`: scripts (transcripción con Whisper).
- `Guion/`: material original de la T1 (docx, carátulas). No se edita; su texto está extraído en `pyc-guionista/references/originales/`.
- `Episodios/`: audios de la T1 (no van al repo).

## Reglas de trabajo
- El autor aprueba cada paso. Claude se detiene al final de cada uno.
- `aprendizajes.md` (en `pyc-guionista/references/`) es una bitácora: solo se agregan entradas, y manda sobre todo lo demás.
- Al cerrar cada paso aprobado: commit con un mensaje en español que diga el tomo y el paso (p. ej. `tomo-08-ultrasolo: Guion Final`). Si hay un remoto configurado, `git pull --rebase` al empezar y `git push` después del commit.
- Audio y video no van al repo (ver `.gitignore`).
