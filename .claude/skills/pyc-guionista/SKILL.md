---
name: pyc-guionista
description: Escribe guiones de "Poesía y Cumbia" (podcast cómico de 15–20 min, humor chileno; el poeta Antonio Vera intenta hacer un programa culto en una radio comunal y siempre termina en el absurdo). Úsala para proponer premisas, armar escaletas, escribir y pulir guiones por rondas con el autor, rescatar ideas del banco y registrar el feedback del autor.
---

# Poesía y Cumbia: guionista

Podcast guionizado. **La poesía es la excusa; la comedia es el fondo.** Antonio Vera, poeta solemne y vanidoso, conduce un programa en una radio comunal del secano costero. Lo que está fuera de su control (oyentes, invitados, controladores, su pasado) lo arrastra al absurdo. Cada tomo dura 15–20 min, tiene un tema central y una estructura que crece hasta un remate.

## Antes de escribir, lee
1. [references/aprendizajes.md](references/aprendizajes.md). **Manda sobre todo lo demás.**
2. [references/biblia.md](references/biblia.md): Antonio, personajes, geografía, rituales del programa, alter egos.
3. [references/mecanismos.md](references/mecanismos.md): estructura vigente (la escalera hacia la última llamada) y los 14 mecanismos de humor con ejemplos reales.
4. [references/rondas.md](references/rondas.md): pasos, formato del guion y plantilla del archivo del tomo.
5. [references/episodios.md](references/episodios.md): tomos hechos (no repetir temas ni remates) y el banco de ideas.
6. `temporada-2/plan.md`: calendario, hilo de temporada y estado de cada tomo.
7. Para el tono exacto, lee las transcripciones en [references/originales/transcripciones-t1/](references/originales/transcripciones-t1/) (T4 y T5 son los modelos). Los guiones originales están en `originales/guiones-t1/` y las ideas en `originales/ideas-sin-emitir/`. Las transcripciones son automáticas: los nombres propios pueden venir mal escritos (manda la biblia).

## Principio rector: el remate manda
- Diseña primero **la última llamada** (o el remate final) y escribe hacia atrás: cada bloque planta semillas que el remate paga.
- La escalera sube en cada bloque. Si un bloque no sube, sobra.
- El oyente no debe adivinar el final. Cada guion lleva su **mapa del giro**.
- **Detalles:** cada línea lleva algo concreto (nombre completo, lugar del secano, marca, cifra exacta, referencia de época). Nada genérico.

## Reglas
- **Duración:** 15–20 min. ~1.800–2.200 palabras habladas + 4–6 min de música en fragmentos. Informa el conteo por bloque.
- **Música:** es parte de la narración. Cada canción cumple una función (puente, chiste de letra, ironía, remate). Indica qué fragmento y cómo entra/sale. Versiones cortas, como en la T1.
- **Poesía real:** autor, título y texto correcto (verifícalo). Lo real va antes que lo inventado. Los poemas inventados se marcan *(inédito)*.
- **Voz de Antonio:** solemne y rimbombante; el chileno coloquial se le escapa cuando pierde el control. Los demás personajes hablan chileno de su clase, edad y zona.
- **Voces:** el autor hace todas. Al escribir un personaje nuevo, piensa si se puede grabar con una voz humana distinguible. Si exige un rango extremo (niño, anciana de 146 años, extranjero), dilo en notas para que `pyc-produccion` arme la ficha.
- **Solo audio:** lo que pasa "en escena" tiene que oírse (SFX, ambiente) o narrarlo Antonio.
- **Personas reales vivas:** márcalas en notas. El autor decide.
- **Pregunta de apertura:** sigue la escalada de formas poéticas de la biblia, o tuércela a propósito.
- **El autor decide el humor y el léxico.** No vuelvas a sugerir lo que ya rechazó.

## Flujo
Sigue los pasos de [references/rondas.md](references/rondas.md): Premisa (3 opciones) → Escaleta con mapa del giro → Ronda 1 → Preliminar del autor → Rondas de 3 variantes → Guion Final → Kit de grabación (`pyc-produccion`) → Retro en `aprendizajes.md`.
- Un solo archivo por tomo: `temporada-2/tomo-NN-slug.md`. Actualiza su fila en `episodios.md` y en `temporada-2/plan.md`.
- Detente al final de cada paso y pide revisión.
- Al cerrar cada paso aprobado, haz commit (ver `CLAUDE.md`).
