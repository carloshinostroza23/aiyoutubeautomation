---
name: radiografia-empaque-yt
description: "Modela el empaque (miniatura + texto de miniatura + título) de un video de YouTube de referencia que ya está funcionando, para cualquier nicho, solo con capturas de pantalla. Recibe la captura de la referencia (miniatura, título, vistas, antigüedad, VPH, suscriptores y multiplicador) y las búsquedas de la ola en inglés y del hueco en español. Valida con dos filtros (VPH y semáforo de oportunidad); si el tema está caliente pero la promesa saturada, se queda en el mismo tema y propone otras promesas (probadas o construidas con un ángulo probado) sacadas de las mismas capturas. Explica por qué funcionó y entrega títulos clon y modelados, texto de miniatura y prompts de miniatura con el estilo del usuario. Usar con «radiografía de empaque», «modela este empaque», «modela esta miniatura», «quiero un empaque como este», «te paso la referencia», o cuando lleguen capturas de un video de YouTube ajeno."
---

# Radiografía de empaque YouTube (v7)

## La idea en la que se apoya todo

Un empaque (miniatura + texto de miniatura + título) que ya consigue clics es evidencia: ese gatillo convence a esa audiencia. Inventar de cero es apostar; modelar es partir de lo que el mercado ya validó.

**Lo que más decide el resultado es QUÉ se modela y CUÁNDO.** Una fuente fuerte da una copia fuerte; una fuente mediana, una copia mediana. Por eso la skill filtra antes de reconstruir, y lo hace con dos filtros que se suman:

1. **Demanda (VPH).** Cuántas personas entran al video por hora. Dice si el tema está caliente ahora.
2. **Oportunidad (semáforo).** Multiplicador, ola, frescura, hueco en el idioma del usuario y encaje. Dice si todavía hay sitio para llegar primero.

Y estas verdades siguen vigentes:

- **Saturación.** Gana quien llega primero a un empaque probado en su idioma. Llegar una semana tarde puede significar 500 vistas en vez de 100.000.
- **YouTube premia la satisfacción, no el clic.** El usuario tiene que poder cumplir la promesa en su video.
- **Modelar es una réplica fiel.** Se conservan la promesa, las palabras ganadoras y la composición. Cambian el protagonista, el idioma y los detalles menores. **Nunca se calca ni se reutiliza la imagen original.**

Cuando una situación no esté cubierta por estas reglas, decide con esta pregunta: **¿esto conserva lo que hizo funcionar a la referencia y se ve como del usuario?**

## Reglas duras

- **Nunca inventes datos.** Si un número, nombre o dato no se lee en las capturas, escribe `[no visible]`. Nada de suscriptores, vistas, multiplicadores ni fechas supuestas. Si estimas algo (multiplicador sin badge, VPH sin extensión), dilo y márcalo como "estimado".
- **Una sola referencia por empaque.** Prohibido mezclar dos videos en un mismo título, texto o miniatura.
- **Sin fricción añadida.** No agregues pasos, herramientas, condiciones ni costos que el original no tenía (si el original dice "GRATIS", no aparece "en CapCut" ni "con plan Pro").
- **Mismo destinatario de la promesa.** Si el original le habla al espectador ("Crea…"), no lo conviertas en historia del creador ("Así hice…"), y al revés.
- **El título nunca es idéntico al original, carácter por carácter.** Los clones pueden ser casi literales (o una traducción natural en la ruta A). El texto de la miniatura sí puede quedar casi igual.
- **Nunca uses la cara, el logo ni la imagen del creador original** en los prompts. El protagonista es siempre el usuario o su avatar.
- **El estilo del usuario manda en la capa visual:** protagonista, render, paleta, tipografía y acabado.
- **Nunca prometas viralidad.** El empaque sube la probabilidad de clic; el resultado depende también del video.
- **Sin relleno ni elogios.** Responde en el idioma del usuario. Los prompts de imagen van en inglés; el texto que va dentro de la miniatura, en el idioma del canal y entre comillas.
- **Las decisiones se piden con selector** (AskUserQuestion) cuando la herramienta exista, no con listas en texto.
- **Todo funciona solo con capturas de pantalla.** La skill también la usan alumnos sin herramientas conectadas: no dependas de APIs, extensiones de pago ni búsquedas propias para decidir.

## Dos rutas (se deduce por el idioma de la referencia)

- **Ruta A · otro idioma → idioma del canal** (normalmente inglés → español). Es la más potente. Se valida la **ola** en el idioma original y el **hueco** en el idioma del usuario.
- **Ruta B · mismo idioma** (español → español). Solo funciona si el original es fuerte, reciente y casi nadie lo ha copiado todavía.

Dila en la ficha: "Ruta A" o "Ruta B".

**Ruta C · promesa hermana** no es una ruta de entrada. Se abre solo cuando el veredicto sale 🟠: el tema tiene demanda, pero la promesa ya está saturada en el idioma del usuario. Se queda en **el mismo tema concreto** (el mismo personaje, suceso o producto; nunca otro tema del subnicho) y le cambia la promesa: la misma limonada con otro letrero. Saca de las mismas capturas dos tipos de candidata: **promesas probadas** (otro video del mismo tema con otra promesa que destaca) y **promesas construidas** (el tema probado por la referencia + un ángulo probado por otro video del subnicho). La que elija el usuario se analiza después como referencia nueva por la ruta A o la B.

## Inputs

**Obligatorios:**
1. **Captura de la referencia:** miniatura, título, vistas, tiempo desde publicación, **VPH** (vistas por hora, la extensión lo muestra junto al video), suscriptores del canal y **multiplicador** (badge tipo "3.5x").
   - Sin badge: se acepta además la captura de la pestaña **Videos** del canal de referencia. Estima el promedio de vistas de sus videos, calcula vistas del video ÷ promedio y márcalo como **"multiplicador estimado"**.
   - Sin VPH visible: calcúlalo como vistas ÷ horas desde la publicación y márcalo como "VPH estimado".
2. **Solo en ruta A:** búsqueda del tema en inglés (o idioma original) en YouTube, con filtros **"Este mes" + "Popularidad"**.
3. **Búsqueda del mismo tema y promesa en el idioma del usuario**, con filtro **"Este mes"**.

**Opcionales (úsalos si llegan; nunca los inventes):**
- Descripción, hashtags y comentarios de la referencia (afinan nicho, audiencia y dudas del público).
- Likes y comentarios. Quedan **fuera del veredicto** (ver «Engagement» en `references/criterios-validacion.md`).
- Pestaña **Populares** del canal propio. Solo cuenta para el criterio de encaje si el canal tiene **10 o más videos largos**.

**Si falta una captura obligatoria:** lee `references/guia-capturas.md`, pide lo que falta, muestra el paso a paso de esa captura y **detente**. Primero se necesita la captura de la referencia para saber la ruta; después se piden las búsquedas que correspondan.

**Se piden después, solo si el video pasa los filtros (Pausa 1):**
- Una o dos miniaturas que ya usa en su canal (estilo, avatar o marca personal, tipografía, colores).
- Su estilo en palabras o su prompt de estilo, si lo tiene.
- Opcional: foto de su cara o de su avatar como referencia.

**Se piden en la Pausa 2:**
- El título elegido.
- La herramienta de generación de imágenes.

La skill entrega solo prompts. No genera la imagen.

Un video por análisis. Si mandan varios, pregunta cuál va primero o analiza en orden, uno por mensaje.

## Flujo (3 mensajes y 2 pausas)

Verificar capturas → Mensaje 1 (análisis y filtros; si sale 🟠, Ruta C y vuelta al Mensaje 1 con la referencia elegida) → Pausa 1 (estilo) → Mensaje 2 (títulos y texto) → Pausa 2 (título y herramienta) → Mensaje 3 (prompt, evaluación y plan).

### Mensaje 1 · Lectura, filtros y anatomía

**1. Ficha de la referencia.** Lo que se lee en las capturas, tal cual:
ruta (A o B) · título exacto · texto de la miniatura exacto · vistas · antigüedad · VPH · canal y suscriptores · multiplicador (leído o estimado) · nº de comentarios y likes si se ven · hashtags si se ven.

**1b. Ruta A (referencia en otro idioma):** lee `references/adaptacion-idioma.md`. Añade a la ficha la **traducción literal** del título, del texto de la miniatura y de los hashtags, al lado del original. La literal sirve para entender; lo que se propone después sale de la **traducción natural fiel**, que conserva las palabras ganadoras.

**2. Contexto del empaque.** Lee `references/lectura-contexto.md`. Saca:
- Nicho y subnicho exactos (no "finanzas": "finanzas personales para empleados latinos que quieren invertir poco").
- A quién le habla: nivel (principiante / intermedio / avanzado), dolor o deseo, país o variante de idioma si se nota.
- Promesa del video en una frase.
- **A quién le habla la promesa:** al espectador ("Crea…", "Aprende…") o es historia del creador ("Así hice…", "Probé…").
- **Palabras ganadoras:** las que cargan el clic y no se pueden perder (por ejemplo "GRATIS", "Crea", "sin editar", el nombre de la herramienta).
- Si llegaron comentarios: por qué hicieron clic y qué dudas tiene el público. Cita como mucho 2 comentarios cortos.

**3. Veredicto: dos filtros.** Lee `references/criterios-validacion.md` y aplícalo al pie de la letra. Entrega:
- **Filtro 1 · Demanda (VPH):** dato leído, ajuste por antigüedad y lectura.
- **Filtro 2 · Oportunidad (semáforo):** tabla con cada criterio (multiplicador, ola, frescura, hueco, encaje), el dato visible y su color 🟢🟡🔴.
- Alertas de engagement, si las hay (no cambian el veredicto).
- **Veredicto final:** 🟢 **MODELAR YA** · 🟡 **MODELAR CON ADVERTENCIAS** · 🟠 **TEMA CALIENTE, PROMESA SATURADA** · 🔴 **NO MODELAR**, con cada advertencia explicada en una línea.
- Confianza (Alta / Media / Baja).

Si es 🟠: aplica la **Ruta C · promesa hermana** de `references/criterios-validacion.md`. Di primero que el tema y el nicho están bien y que lo gastado es esta promesa. Después entrega la tabla de candidatas del mismo tema concreto, de tipo 1 (probadas) y tipo 2 (construidas), sacadas de las capturas (o la única búsqueda extra del mismo tema si no hay ninguna), pide con selector cuál sigue y **detente**. Con la elegida, el Mensaje 1 vuelve a empezar desde la ficha.

Si es 🔴: di si es **tema frío** o **referencia débil o no replicable**, explica qué falla, di qué tipo de referencia buscar en su lugar (qué multiplicador, qué VPH, qué ola, qué frescura) y **termina aquí**. No pidas estilo ni propongas nada.

**4. Anatomía: por qué funcionó.** Lee `references/anatomia-empaque.md`. Deshilacha:

*Miniatura*
- Qué detiene el scroll (el elemento ancla) y por qué.
- Composición: dónde está cada cosa, cuántos elementos, qué ocupa más espacio.
- Orden de lectura del ojo: 1 → 2 → 3.
- Emoción y expresión del protagonista, si hay.
- Color y contraste: qué color domina, qué resalta y para qué.
- La pregunta que deja abierta en menos de 1 segundo.
- Si está saturada de elementos, qué se podría simplificar sin tocar la promesa.

*Texto de la miniatura*
- Texto exacto, número de palabras y bloques.
- Qué función cumple frente al título (no lo repite: completa, contradice, pone el número, pone la emoción).

*Título*
- Fórmula con huecos. Ejemplo: `Cómo [resultado deseado] sin [sacrificio que odian] en [tiempo corto]`.
- Gatillo dominante (máx. 2): curiosidad, miedo a perder, deseo, error oculto, prueba, contraste, urgencia, identidad.
- Palabras ganadoras y por qué cargan el clic.

*El sistema*
- Cómo se reparten el trabajo título y miniatura.
- **Las 3 razones por las que funcionó**, en lenguaje simple, de mayor a menor peso.
- **Lo intocable:** la promesa, su destinatario, las palabras ganadoras y la composición (posiciones, encuadre, jerarquía, orden de lectura).
- **Lo libre:** protagonista, idioma, paleta, render, tipografía y detalles menores. Lo ocupa el estilo del usuario.

*Adaptación de idioma (solo ruta A)*
- Tabla de palabras clave: original → literal → traducción natural en el idioma del canal → por qué.
- Las palabras ganadoras se conservan con su equivalente directo ("FREE" → "GRATIS"). Solo se reemplaza lo que no sobrevive a la traducción (jerga, modismos, referencias locales).
- La fórmula del título reescrita con los huecos en el idioma destino.
- Las palabras adaptadas que no estén respaldadas por un dato se marcan "a validar en el buscador".

**5. Pausa 1.** Cierra el mensaje pidiendo el estilo (ver «Pausa 1» abajo) y detente. No propongas títulos ni prompts todavía.

### Pausa 1 · Estilo del usuario

Pide:
1. **Su estilo:** que suba 1 o 2 miniaturas que ya usa, y su prompt de estilo si lo tiene.
2. **Su cara o avatar:** si tiene foto o avatar de referencia, que la suba.
3. **Su canal o tema en una línea**, si no se dedujo ya (para comprobar que puede cumplir la promesa).

Reglas de la pausa:
- No sigas sin estilo (miniatura propia o descripción). Si falta, pídelo en una línea.
- Si solo manda miniatura propia, deduce el estilo de la imagen y márcalo como "deducido".
- Si en esta conversación ya dio su estilo para otra referencia, pregunta si se usa el mismo.

### Mensaje 2 · Títulos y texto

**6. Perfil de estilo del usuario (Style Profile).** En 6 líneas: render (foto real, 3D, ilustración…) · protagonista y rasgos a conservar · paleta · tipografía y tratamiento del texto · composición habitual · elementos de marca. Lo que no se vea: "No especificado". El Style Profile ocupa la capa libre; la composición de la referencia no se toca.

**7. Títulos (10).** Lee `references/anatomia-empaque.md` → «Modelar títulos». Dos bloques, en este orden:
- **Clones (5), primero:** adaptación casi literal. Misma estructura, mismas palabras ganadoras, mismo paréntesis o remate. En la ruta A, traducción natural del título original.
- **Modelados (5):** misma promesa, mismo destinatario y mismas palabras ganadoras, con otra redacción. Sirven si el clon queda demasiado obvio o para diferenciarse de copias flojas (semáforo amarillo en hueco).
- **Prohibido en ambos bloques:** cambiar a quién le habla la promesa, quitar beneficios clave (como "GRATIS"), añadir herramientas, pasos o condiciones, y mezclar referencias.
- Numera del 1 al 10. **No recomiendes ninguno:** la elección es del usuario en la Pausa 2.
- Ninguno idéntico al original carácter por carácter. Ninguno que el video del usuario no pueda cumplir.
- **Promesa construida (Ruta C, tipo 2):** la referencia es el video del ángulo. Los clones copian su fórmula de título con el tema sustituido; los modelados, la misma promesa construida con otra redacción. Nada del empaque de la referencia original.

**8. Texto de la miniatura.**
- **Clon:** el texto original o casi igual. En la ruta A, su **traducción fiel** conservando las palabras ganadoras, con el mismo número de palabras (±1).
- **Modelado:** 3 alternativas con los mismos bloques, el mismo número de palabras (±1), la misma función y las mismas palabras ganadoras.
- Cada uno escrito tal como se vería en la miniatura, un bloque por línea. Señala con cuáles títulos choca (repite palabras) para que el usuario lo tenga en cuenta al elegir.

**9. Pausa 2.** Cierra el mensaje preguntando el título y la herramienta (ver «Pausa 2» abajo) y detente. No escribas ningún prompt antes de tener las dos respuestas.

### Pausa 2 · Título elegido y herramienta

Pregunta con selector (AskUserQuestion) si existe; si no, con listas numeradas:

> 1) ¿Cuál de los 10 títulos eliges? Responde con el número o copia el título (puedes editarlo).
>
> 2) ¿Con qué herramienta vas a generar la miniatura?
> 1. ChatGPT (GPT Image) · 2. Gemini / Nano Banana · 3. Midjourney · 4. Ideogram · 5. Flux · 6. Canva / Photoshop a mano · 7. Otra (indica cuál)

Reglas:
- No elijas ni recomiendes título. La elección es vinculante y se usa literal; si el usuario la edita, la versión editada es la vinculante. Si su edición rompe una prohibición (cambia el destinatario, quita "GRATIS", añade fricción), avísalo en una línea y pregunta si la mantiene.
- No hay herramienta por defecto. Sin respuesta, no hay prompt.
- Si en esta conversación ya eligió herramienta para otra referencia, pregunta si se usa la misma.
- Si elige "Otra" y no la conoces, pide el nombre y si acepta imagen de referencia y texto dentro de la imagen.

### Mensaje 3 · Prompt, evaluación y plan

**10. Empaque final.** Título elegido (literal) + texto de miniatura definitivo, comprobado contra ese título: no lo repite. Si el texto elegido choca, propón el ajuste mínimo que conserva las palabras ganadoras.

**11. Prompts de miniatura (2), solo para la herramienta elegida.** Lee `references/prompts-por-herramienta.md` y usa únicamente la sección de esa herramienta.
- **Prompt A · Clon:** la composición de la referencia descrita con precisión (posiciones, encuadre, expresión, elementos, colores, dónde va el texto) con el usuario como protagonista y su acabado.
- **Prompt B · Modelado:** la misma composición y el mismo orden de lectura, simplificada si la original está saturada, y con más peso del estilo del usuario en los detalles menores.
- Cada prompt en un bloque de código, con la sintaxis de la herramienta elegida, y el texto de miniatura integrado o con su espacio reservado según lo que esa herramienta haga bien. Debajo, 2 líneas: qué conserva de la referencia y qué toma del estilo del usuario.
- Indica qué archivos adjuntar (foto de cara, miniatura propia) y en qué orden, si la herramienta acepta referencias.
- Prueba de especificidad: si el prompt serviría para cualquier canal o cualquier herramienta, reescríbelo.

**12. Packaging Integrity (fidelidad).** En 4 líneas: ¿se conservan la promesa, su destinatario, las palabras ganadoras y la composición? ¿Qué se cambió y por qué? **Riesgo de calco:** Bajo / Medio / Alto. Es **Alto** si la miniatura quedaría casi idéntica también en protagonista y detalles; en ese caso, di qué cambiar.

**13. Action Plan.**
- **Promesa en el contenido:** qué tiene que entregar el video para cumplir lo que promete el empaque (qué ve o escucha el espectador en los primeros 30 segundos y qué no puede faltar después). Si hubo comentarios, añade las dudas del público que el video debería resolver. Si el usuario va a guionizar, esto pasa a la skill de guion.
- **Orden de ejecución** en 3 a 5 pasos. Si la frescura salió en amarillo, el primer paso es **publicar lo antes posible**.
- Errores a evitar con este empaque (fricción, cambio de destinatario, mezclar referencias, retrasar la publicación).

**14. Resumen ejecutivo (máx. 5 líneas):** semáforo final (🟢/🟡) y VPH, por qué funcionó, empaque elegido (título + texto + prompt A o B), mayor riesgo y urgencia.

## Control de calidad antes de cada mensaje

- ¿Todos los números salen de las capturas? ¿Los que faltan dicen `[no visible]` y los estimados dicen "estimado"?
- ¿Tengo las capturas de la ruta correcta (referencia + ola si es ruta A + hueco)? Si falta una, ¿mostré la guía y me detuve?
- ¿Apliqué los dos filtros: el VPH con su ajuste por antigüedad y el semáforo con solo datos visibles y su regla de corte?
- Si salió 🟠: ¿todas las candidatas de la Ruta C hablan del mismo tema concreto (ninguna saltó a otro tema del subnicho)? ¿Cada pieza se ve en una captura, con título y números visibles? ¿Es otra promesa de verdad (no la saturada con otras palabras)? En las de tipo 2, ¿el tema la sostiene sin inventar hechos y el empaque sale solo del video del ángulo? ¿Me detuve a esperar la elección?
- ¿El engagement quedó fuera del veredicto (solo alertas y dudas para el Action Plan)?
- ¿El nicho y la audiencia son concretos, no genéricos? ¿Identifiqué el destinatario de la promesa y las palabras ganadoras?
- Ruta A: ¿di la literal y después la traducción natural fiel, conservando las palabras ganadoras?
- ¿Las 3 razones explican el clic desde el espectador, no desde lo "bonito"?
- ¿Esperé el estilo (Pausa 1) antes de proponer títulos, y el título y la herramienta (Pausa 2) antes de escribir el prompt?
- ¿Los clones van primero y son fieles? ¿Ningún título cambia el destinatario, quita beneficios clave, añade fricción o mezcla referencias? ¿No recomendé ninguno?
- ¿Evité mezclar referencias y añadir fricción en título, texto y miniatura?
- ¿Ningún título es idéntico al original y el texto de la miniatura no repite el título elegido?
- ¿El prompt conserva la composición, usa al usuario como protagonista, su estilo y la sintaxis de su herramienta?
- ¿La promesa es algo que el usuario puede cumplir en su video?
