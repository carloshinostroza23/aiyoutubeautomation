# Cómo sacar la FICHA DE ESTILO DE EDICIÓN con Gemini

Pasos para el alumno (entrégalos tal cual, numerados):

1. Elige **un vídeo con la edición que quieres para tu canal**: uno tuyo que te gustó o uno de un canal que admiras **de tu mismo nicho**. Mejor de 3 a 15 minutos.
2. Entra en **gemini.google.com** con tu cuenta de Google y elige el modelo **Pro** (el más potente que te ofrezca).
3. Pega el **enlace de YouTube** del vídeo en el chat (o súbelo con el botón **+** si lo tienes descargado).
4. En el mismo mensaje pega este prompt y envíalo:

```
Mira este vídeo completo y analiza SOLO su estilo de edición, no su tema, para que otro editor lo copie en CapCut con otro contenido. Responde con esta ficha, con números concretos (segundos, veces por minuto, porcentajes) y sin frases vagas:
1. FORMATO: horizontal 16:9 o vertical 9:16. ¿Es con imágenes fijas, clips de vídeo, persona hablando a cámara o mezcla? Porcentaje aproximado de cada uno.
2. RITMO: cuántos segundos dura cada imagen o clip de media en el primer minuto y en el resto. ¿Los cortes siguen la voz, la música o ambas?
3. MOVIMIENTO: ¿las imágenes están quietas o se mueven? (zoom lento hacia dentro o hacia fuera, paneo, zoom de golpe, sacudida). Velocidad (sutil, normal, marcado) y en qué porcentaje de las imágenes.
4. TRANSICIONES: ¿corte seco o transiciones? Cuáles (fundido, fundido a negro, deslizar, desenfoque, destello blanco, zoom) y cada cuánto.
5. TEXTO EN PANTALLA: ¿subtítulos palabra a palabra, de 2 a 4 palabras, por frase o ninguno? ¿Textos aparte para datos o palabras clave, cada cuánto? Letra (gruesa tipo Anton, redonda tipo Montserrat, con serifa tipo periódico), mayúsculas o no, color principal y color de resaltado en código hexadecimal, borde o sombra, posición en la pantalla, animación de entrada.
6. EFECTOS DE SONIDO: cuáles (whoosh, golpe o impacto, clic, pop, campanita, subida o riser, glitch, papel) y cuándo (en cada corte, solo en datos, en cambios de bloque). Cuántos por minuto.
7. MÚSICA: género y emoción, volumen frente a la voz (muy bajo, bajo, notorio), ¿cambia por bloques?, ¿hay silencios de música para dar impacto?
8. EFECTOS VISUALES: viñeta, grano, destellos, desenfoque, glitch, sacudidas, filtros. Dónde y cada cuánto.
9. COLOR: tono general (cálido, frío, desaturado, contrastado, natural).
10. GANCHO: ¿qué hace distinto la edición en los primeros 30 segundos (más cortes, más efectos, más texto)?
11. RECURSOS ESPECIALES: flechas, círculos, recuadros, mapas, contadores, capturas de pantalla, logos, marcos.
Termina con 5 REGLAS imprescindibles para clonar esta edición, en frases cortas.
```

5. Copia **toda** la respuesta de Gemini y pégala aquí.

Si Gemini dice que no puede ver el vídeo: que lo descargue y lo suba con **+**, o que pruebe con otro vídeo público.

---

# Cómo traducir la ficha al plan (para Claude)

| Ficha dice | En plan.json |
|---|---|
| imagen cada N s | escenas de ≈ N s; cortar en la primera palabra de cada idea nueva, nunca a mitad de palabra |
| zoom lento / sutil | `mov` zoom_in/zoom_out alternados, `intensidad` 0.04–0.06 |
| zoom normal | 0.07–0.10 · marcado 0.12–0.18 |
| paneo | pan_izq / pan_der alternados en planos anchos |
| zoom de golpe | `golpe` en datos y cambios de bloque |
| sacudida | `temblor` solo en momentos de tensión (≤ 1 de cada 10 escenas) |
| fundido / deslizar / desenfoque | `transicion` con el nombre más parecido del catálogo; si no hay, corte seco + `flash` o `whoosh` |
| destello blanco | overlay `flash` 0.08–0.12 s en el corte |
| fundido a negro | overlay `negro` 0.2–0.4 s entre bloques |
| subtítulos palabra a palabra / 2–4 / frase | `subtitulos.modo` palabra / grupo / frase |
| títulos de datos | `textos` con `acento: true` en cifras y palabras clave |
| letra gruesa / redonda / serifa | Anton / Montserrat / Cormorant (o fuente del catálogo si coincide) |
| colores hex | `estilo_texto.color` y `acento_color` |
| whoosh en cada corte | `sfx` whoosh 0.2 s antes del corte, vol 0.3–0.45 |
| impacto en datos | `impacto` en el instante del dato, `max` 1.2–2.5 |
| música muy baja / baja / notoria | vol 0.08 / 0.13 / 0.2 |
| viñeta | overlay `vineta` todo el vídeo, fuerza 0.6–0.9 |
| grano, glitch, destellos de luz | `efectos` del catálogo si existen; si no, anótalo como «no disponible» |
| gancho más intenso | primeros 30 s: escenas un 30 % más cortas, más `golpe` y `sfx` |

Lo que la ficha pida y el motor no pueda hacer (flechas, mapas, capturas animadas, color grading fino): **dilo en el plan de edición** como «lo añades tú en CapCut» y no lo finjas.
