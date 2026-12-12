# Rondas de trabajo y plantilla del tomo

Cada tomo vive en un archivo: `temporada-2/tomo-NN-slug.md`. Todo se trabaja ahí, por rondas. Claude no avanza de paso sin la aprobación del autor.

## Pasos
1. **Premisa.** 3 opciones. Cada una lleva: título provisional, formato (normal, flashback, en terreno, entrevista, otro), tema central en una línea, la **última llamada** (remate) y por qué descoloca, y la forma poética de la pregunta de apertura. El autor elige o mezcla.
2. **Escaleta.** Bloques de la estructura vigente con minutaje, semillas que se plantan y dónde se pagan, poemas (reales o inventados), puentes a cumbia, canciones y personajes. **Mapa del giro:** qué cree el oyente antes del remate y qué le revela el remate.
3. **Ronda 1 · Guion base.** Guion completo en formato de grabación, con conteo de palabras y duración estimada por bloque.
4. **Preliminar del autor.** El autor escribe su versión en el mismo archivo (o marca cambios).
5. **Ronda N ≥ 2 · 3 variantes sobre la preliminar.** Cada una mueve palancas distintas: más detalles en la escalera, cambios de sentido nuevos, mejores puentes a cumbia, sonido en lugar de texto, remates alternativos (callback, regla de 3, juego de palabras). Cada variante lista sus cambios. No repetir lo que el autor ya descartó.
6. **Guion Final.** Incorpora los retoques del autor tal cual. Revisa duración (15–20 min) y que cada semilla tenga pago.
7. **Kit de grabación** (lo arma `pyc-produccion`).
8. **Retro.** Cada corrección del autor va a `aprendizajes.md`.

## Formato del guion
```
## BLOQUE 2 · Primer poema (3:00–6:00) · ~380 palabras

[MÚSICA: Amar Azul – El polvito del amor | entra bajo, desde el coro]
ANTONIO: (solemne, lento) Nacido en Madrid…
[SFX: risas grabadas a destiempo]
LLAMADA · JOHN SMITH (teléfono, entusiasta, gringo-chileno): Hola, don Antonio…
```
- Personajes en MAYÚSCULAS; entre paréntesis, intención y ritmo.
- `[MÚSICA: artista – tema | qué parte | cómo entra/sale]`, `[SFX: …]`, `[EFECTO: teléfono / cassette / zoom]`.
- Los poemas reales se citan completos con autor; los inventados se marcan *(inédito)*.

## Plantilla del archivo del tomo
```markdown
# Tomo NN · Título provisional
| Campo | Valor |
|---|---|
| Estado | Premisa / Escaleta / Ronda N / Guion Final / Grabado / Publicado |
| Estreno radio | AAAA-MM-DD |
| Formato | normal / flashback / … |
| Pregunta de apertura | ¿Querías ___? |
| Duración estimada | mm:ss |

## Historial de rondas
| Ronda | Fecha | Qué cambió | Decisión del autor |

## Premisa(s)
## Escaleta y mapa del giro
## Guion (ronda vigente)
## Preliminar del autor
## Variantes
## Guion Final
## Notas: fuentes de poemas, personas reales, música
```
