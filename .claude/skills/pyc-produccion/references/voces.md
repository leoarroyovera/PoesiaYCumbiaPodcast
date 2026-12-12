# Voces y cadenas de Audition

El autor hace todas las voces y su rango es acotado. **La voz se arma con tres cosas, en este orden: actuación, filtro de medio y efecto.** El efecto es lo último y lo más leve posible.

## Principios
1. **El medio disfraza más que el pitch.** Un teléfono, un audio de WhatsApp, Zoom o una radio de carabineros cambian tanto el timbre que dos voces del mismo actor dejan de sonar iguales. Por eso los personajes fuera de rango entran por llamada.
2. **El pitch, máximo ±3 semitonos.** Más allá suena a robot. Usa *Effects > Time and Pitch > Stretch and Pitch (process)* (*Efectos > Tiempo y tono > Estirar y cambiar tono*) con **"Preserve Speech Characteristics" / "Conservar características del habla"** activado.
3. **Cada personaje tiene su posición de micrófono**: Antonio a 15 cm, frontal. Los oyentes más lejos o de lado. DJ Toño pegado al micro (efecto de proximidad).
4. **Actúa el cuerpo**: sonrisa, mandíbula, nariz, aire, velocidad. Cambian más la voz que cualquier plugin.
5. **Graba por personaje** (el kit de grabación ordena el guion así). Mantén la ficha abierta mientras grabas.
6. **Guarda cada cadena como preset del Effects Rack** con el nombre `PYC – <medio o personaje>` y aplícala por pista en la sesión multipista.

Las rutas de menú van en inglés, con el español entre paréntesis. Pueden variar levemente según la versión de Audition.

## Cadenas de medio (presets base)

### PYC – Teléfono (llamadas al programa)
1. *Filter and EQ > Parametric Equalizer* (*Ecualizador paramétrico*): pasa-altos 300 Hz (24 dB/oct), pasa-bajos 3.400 Hz (24 dB/oct), +3 dB a 1,5 kHz (Q 1).
2. *Amplitude and Compression > Dynamics* (*Procesamiento dinámico*): compresión 4:1, umbral −20 dB.
3. *Special > Distortion* (*Distorsión*): muy leve (curva suave, mezcla 10–15 %).
4. Opcional: un *Generate > Noise* (*Generar > Ruido*) marrón a −45 dB bajo la llamada.

### PYC – WhatsApp (audios de oyentes)
Más ancho que el teléfono: pasa-altos 150 Hz y pasa-bajos 7 kHz, compresión 3:1, *Hard Limiter* (*Limitador duro*) a −3 dB. Agrega el "tic" de inicio de audio y algo de ruido de calle o de casa.

### PYC – Zoom / videollamada (invitados a distancia, como el profe Carrillo)
Pasa-altos 100 Hz y pasa-bajos 8 kHz, compresión fuerte. Para los cortes, borra trozos de 80–200 ms en medio de palabras y repite una sílaba. Un *Pitch Shifter* de +0,5 st en una frase suelta da el efecto de "robotizado".

### PYC – Radio de carabineros
Pasa-banda de 500 Hz a 2.800 Hz, *Distortion* al 30 %, compresión 8:1. Squelch (ruido blanco corto) al inicio y al final de cada intervención. Muletillas: "Afirmativo", "Negativo", "Cambio".

### PYC – Cassette 1999 (Tu Tarde BKN, flashbacks)
1. Pasa-altos 80 Hz y pasa-bajos 9 kHz; +2 dB a 200 Hz.
2. *Modulation > Chorus* o *Flanger* con rate muy bajo (≈0,3 Hz) y profundidad mínima: el wow y flutter de la cinta.
3. *Special > Distortion* suave: saturación de cinta.
4. Ruido rosa a −40 dB (siseo).
5. *Amplitude and Compression > Multiband Compressor* (*Compresor multibanda*) agresivo, tipo broadcast: el sonido de una FM de pueblo.
6. Agrega el SFX de play/stop o de cinta enredada en los cortes.

### PYC – FM romántica 2003 (Noche de Cucharitas)
Voz muy cerca y susurrada. *Studio Reverb* (*Reverberación de estudio*) de sala chica, mezcla 8–12 %. Compresor multibanda y pasa-bajos a 12 kHz.

### PYC – En terreno / conversatorio (salón, gimnasio, media luna)
*Reverb > Convolution Reverb* (*Reverberación de convolución*) con una respuesta de sala grande o *Studio Reverb* "Great Hall", mezcla 20–30 %. Ambiente de público (librería de sonidos) bajo todo el bloque. Para que hable el público, graba 4–6 tomas de la misma frase con distintas voces y apílalas con ±1–2 st y paneos distintos.

### PYC – Vinilo / grabación antigua
Pasa-banda de 300 Hz a 4 kHz, mono, crepitar de vinilo (SFX) y una leve *Distortion*. Para "grabaciones históricas" absurdas (la cueca de 1817).

## Fichas por tipo de voz

| Tipo | Ejecución (actuación) | Efecto (además del medio) |
|---|---|---|
| **Antonio Vera** | Pausado, voz de pecho, vocales largas, pausas dramáticas. Sube el registro cuando pierde el control. | Seco, presente: EQ de limpieza, compresión 3:1, *DeEsser*. Es la referencia: nunca lleva medio. |
| **DJ Toño (Antonio joven, 1999)** | Rápido, sonrisa en la voz, nasal, arrastra las eses ("familiareh y amigoh"), muletillas: "ahí te la dejo", "llegó papá". | Stretch and Pitch +1 st + cadena Cassette 1999. |
| **Anthoine Vera (2003)** | Susurro seductor, muy pegado al micro, vocales húmedas. | FM romántica 2003. |
| **Hombre mayor** (profe Carrillo, Rigoberto) | Lento, aire al final de las frases, temblor leve en las vocales largas, chasquido de placa dental, carraspeo. Voz algo más aguda y delgada, no más grave. | Stretch and Pitch −1 st (o 0); EQ: cortar bajo 150 Hz y +2 dB a 2,5 kHz. Medio: Zoom o teléfono. |
| **Mujer adulta** (Eduviges, Esperanza) | Voz de cabeza suave (no falsete pleno), más melodía en la frase, articulación precisa, menos pecho. | Stretch and Pitch +2 a +3 st con conservar habla; EQ: cortar bajo 200 Hz y +2 dB a 4 kHz. **Siempre por teléfono o WhatsApp**: el filtro tapa el resto. |
| **Anciana extrema** (la señora de 146 años) | Falsete débil y quebrado, temblor exagerado, frases cortas, respiración audible, lentitud. | +2 st, Chorus leve como vibrato, teléfono. Aquí el chiste aguanta que suene rara. |
| **Niño o niña** | Evitarlo o hacerlo breve: frases de 2–3 palabras, entusiasmo, sin consonantes duras. | +3 st y teléfono; o que Antonio repita lo que dice el niño ("dice que…"). |
| **Huaso / campo** (concejal, Romualdo/Banksy) | Voz de pecho, cantadito del campo, arrastra las palabras, "pus", "oiga". | Ninguno o −1 st. Ambiente de campo (perros, gallos). |
| **Extranjero** (Matilde, el traductor británico) | El acento se arma con consonantes: r suave o gutural, vocales cerradas, errores de género. No exageres la entonación. | Ninguno. Si hay dos extranjeros, distínguelos por el medio. |
| **Controlador / colega de radio** (Manuel Zapata, Raúl) | Fuera de micrófono: a 1–2 m, de lado. | *Studio Reverb* de sala chica 15 %, −6 dB respecto de Antonio. |
| **Carabinero** (subprefecto Bahamondes) | Monótono, formal y burocrático ("el occiso", "procedimiento"). | Radio de carabineros o teléfono. |

## Mezcla y loudness
- Música bajo la voz: −18 a −24 dB. Usa *Essential Sound > Music > Ducking* para que la música baje sola cuando habla alguien.
- Los puentes a cumbia entran a volumen pleno 1–2 s después del último verso: el silencio corto ayuda al chiste.
- Final: *Window > Match Loudness* (*Coincidir volumen*), ITU-R BS.1770, **−16 LUFS integrados, true peak −1 dBTP**.
- Exporta MP3 a 128 kbps estéreo y 44,1 kHz (igual que la T1) para las plataformas, y un WAV maestro de respaldo.
