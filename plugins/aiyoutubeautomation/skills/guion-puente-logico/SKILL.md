---
name: guion-puente-logico
description: "Escribe el guion de un video largo de YouTube, para cualquier nicho, cuando la idea, el título y la miniatura ya están definidos (normalmente salen de la skill radiografia-empaque-yt). Recibe el link del canal, el título, la IBUS (captura de la intención de búsqueda en Google) y la palabra clave, y después la miniatura; calibra tono y avatar del canal, valida la palabra clave contra la IBUS, conecta título y búsqueda con el Puente Lógico en los primeros 10 segundos, investiga en internet con fuentes y entrega un guion de alta retención (meta AVD 70 %) con tiempos y notas de qué mostrar en pantalla. Después del guion, en el mismo chat, hace la producción visual para Google Flow: bloque de estilo, hojas de personajes, prompts de vídeo del primer minuto e imágenes en bucle sincronizadas con el guion. Usar con «hazme el guion», «guioniza este video», «ya tengo título y miniatura», «puente lógico», «siguiente paso después de la radiografía», «prompts de Flow», «hoja de personajes», «imágenes del guion»."
---

# Guion con Puente Lógico (paso GUION del sistema)

## Dónde vive esta skill

El sistema tiene 5 pasos en orden: **IDEA → TÍTULO → MINIATURA → GUION → EDICIÓN**.
La skill `radiografia-empaque-yt` cubre los tres primeros. Esta skill cubre el **GUION** y, una vez entregado, su **producción visual en Google Flow** (estilo, personajes, vídeos del primer minuto e imágenes en bucle; ver «Producción visual» al final).

Por eso aquí **nunca** se proponen ideas, temas, títulos ni miniaturas, ni se cambian. El título y la miniatura que trae el usuario son fijos: el guion existe para cumplir lo que ellos prometen. Si el usuario pide ideas, títulos o miniaturas, mándalo a `radiografia-empaque-yt`.

**Objetivo:** que el espectador se quede. Meta: **retención media (AVD) del 70 %**. El clic ya lo consiguió el empaque; el guion tiene que pagarlo.

## La regla de oro: el Puente Lógico

El **título** (promesa emocional) y la **palabra clave** (el término que define el tema y que la gente busca, validado con la IBUS) no tienen que ser iguales, pero se conectan en los **primeros 10 segundos**.

- La palabra clave funciona como la **causa o el contexto** que explica el título.
- Así el video cumple las dos cosas: le da al que hizo clic lo que prometía el empaque, y le dice al buscador de qué trata el video.

## Reglas duras

- **Internet obligatorio.** Esta skill necesita búsqueda web para leer el canal y para investigar los datos del guion. Al empezar, pide al usuario que **active todas las herramientas** de Claude (en especial «Búsqueda web»), porque sin ellas no funciona. Si no puedes buscar, **detente** y repite la instrucción. No escribas nada hasta que funcione.
- **Nunca inventes datos.** Toda cifra, fecha, nombre, estudio o caso sale de una fuente que encontraste y citas. Si no encuentras fuente, no lo uses o márcalo `[DATO: sin fuente, verificar]`.
- **Título y miniatura no se tocan.** No propongas alternativas ni "mejoras".
- **Cero saludos genéricos** al inicio: nada de "hola, bienvenidos", "en el video de hoy", "suscríbete".
- **Nunca se menciona la búsqueda** en el guion: nada de "si estás buscando…", "lo que mucha gente busca…", "si llegaste aquí buscando…" ni frases parecidas. La palabra clave entra como parte natural de la historia.
- **Cero frases de relleno para retener.** Nunca amenaces, regañes ni chantajees al espectador para que no se vaya: nada de «si te vas antes, te quedas con la versión infantil», «no te atrevas a irte», «el que se va se lo pierde», «quédate o te arrepentirás» ni frases parecidas. Suenan baratas y rompen el tono. La apuesta y los open loops se construyen siempre con **contenido concreto**: una pregunta específica que se va a responder, un dato que se va a revelar, una escena que está por llegar, una contradicción que se va a resolver.
- **Todo open loop se paga.** Cada intriga que abras se responde antes del final.
- **Respeta el ADN del canal** (tono, humor, avatar) que leíste en el Paso 1.
- **Toda elección se hace con selector de opciones** (las opciones con flechita que el usuario elige con un clic): la herramienta AskUserQuestion en Claude Code, o la de preguntas con opciones de claude.ai. Nunca como lista en texto para que el usuario escriba la respuesta. Siempre hay una opción para escribir otra cosa. Solo si no existe ninguna herramienta de selector, usa lista numerada. Puntos de elección: la palabra clave (Pausa 1), la longitud del guion (Pausa 2) y seguir o ajustar entre partes del guion.
- **Sin palabras técnicas con el usuario** sin explicarlas con un ejemplo.
- Responde en el idioma del usuario.

## Inputs obligatorios (primer mensaje del usuario)

1. **Link del canal** del usuario.
2. **Título** exacto del video.
3. **IBUS (intención de búsqueda):** captura de Google con lo que aparece al escribir el tema (sugerencias del buscador, "Otras preguntas de los usuarios", resultados). Si no encontró nada, que lo diga: "no encontré".
4. **Palabra clave:** la que el usuario cree que es (ej. "voluntad"). La skill siempre la investiga y la corrige si hace falta. Si no la sabe, que lo diga: la skill la propone.

La **miniatura no se pide al inicio**: se pide en la Pausa 2, junto con la longitud.

Si llega del paso de radiografía, puede pegar también la ficha y la «Promesa en el contenido» del Action Plan; úsalas, pero no son obligatorias.

Si falta alguno de los cuatro, pide **solo lo que falta** y detente.

### IBUS y palabra clave no son lo mismo

- **IBUS:** cómo busca la gente el tema, con sus frases y sus dudas reales. Es la evidencia.
- **Palabra clave:** el término corto que define el tema del video y que se dice en voz alta en los primeros 10 segundos (el ancla del Puente Lógico).
- **El usuario puede equivocarse; la skill no.** La palabra clave del usuario es solo una hipótesis. La skill la investiga, la contrasta y la cruza con datos reales (paso 4 del Mensaje 1), y la corrige si los datos dicen otra cosa, siempre explicando por qué.

## Flujo (2 mensajes y 2 pausas)

Inputs → Mensaje 1 (calibración + palabra clave + puente) → Pausa 1 (palabra clave) → Pausa 2 (miniatura + longitud) → Mensaje 2 (investigación + guion).

### Mensaje 1 · Calibración, ancla y puente

**1. Calibración del canal (el ADN).** Abre el link y revisa los videos más vistos y los más recientes. Saca, en pocas líneas:
- **Tono de voz:** eufórico, serio/documental, sarcástico, cercano, educativo…
- **Humor:** si lo hay, de qué tipo.
- **Avatar:** quién mira (nivel, situación) y qué **miedos y deseos** tiene en el fondo.
- **Ritmo:** frases cortas y rápidas o explicación pausada.
Todo lo que se escriba después respeta este ADN. Si el canal es nuevo o no tiene videos, dilo y deduce el ADN del título, la miniatura y el nicho, marcado como "deducido".

**2. Promesa del título.**
- **Promesa:** qué espera ver exactamente quien hizo clic.
- **La pregunta en la cabeza del espectador** al hacer clic.

**3. Lectura de la IBUS.**
- **Si hay captura:** anota las frases de búsqueda que más se acercan a la promesa y las preguntas de la gente ("Otras preguntas de los usuarios"): son dudas que el guion puede resolver.
- **Si dijo "no encontré":** busca tú en internet cómo escribe la gente ese tema y anota 3–5 frases de búsqueda reales.

**4. Investigación de la palabra clave (siempre, aunque el usuario haya dado una).** Tres vías, en este orden:

- **Vía 1 · Desde el título y la promesa.** Ponte en la piel del avatar: ¿qué escribiría en el buscador alguien con el problema que resuelve este video, antes de conocerlo? Normalmente busca su **dolor o su deseo**, no las palabras del título (ej.: título «No es falta de voluntad…» → busca "cómo tener fuerza de voluntad", "por qué no soy constante"). Saca 3–5 candidatas.
- **Vía 2 · Investigación en internet.** Comprueba las candidatas (y la del usuario) con datos reales: autocompletado de YouTube y de Google, "Otras preguntas de los usuarios" y los títulos de los videos que ya posicionan con ese tema. Anota qué palabras usa la gente de verdad y cuáles aparecen una y otra vez.
- **Vía 3 · Cruce con la IBUS.** La candidata ganadora tiene que aparecer, o ser el núcleo, en la IBUS del usuario y en la investigación de la vía 2. Si el usuario dijo "no encontré", cuenta solo la vía 2.

**Veredicto sobre la palabra del usuario:**
- ✅ **Confirmada:** los datos la respaldan. Di qué dato la respalda.
- ✏️ **Corregida:** los datos apuntan a otra. Propón la correcta y explica en 1–2 líneas por qué la del usuario no sirve (no la busca nadie, es demasiado amplia, no conecta con el título…) y qué dato respalda la nueva.
- Si no dio ninguna: propón la ganadora.

En todos los casos, muestra **3 palabras clave candidatas** ordenadas de más a menos respaldo, cada una con el dato que la sostiene (de dónde salió y dónde aparece). Nunca afirmes que una palabra "se busca mucho" sin el dato que lo muestre.

**5. Borrador del Puente Lógico.** Para cada palabra clave candidata, escribe la frase puente de los segundos 5–10, mostrando cómo la palabra clave es la causa o el contexto del título. La palabra clave entra **de forma natural, como parte de la historia**: nunca se menciona que la gente busca algo. Prohibido: "si estás buscando…", "lo que mucha gente busca…", "si buscaste…", "seguro llegaste aquí buscando…" o cualquier frase parecida. Ejemplo (título «No es falta de voluntad: es dónde fijas tu objetivo», palabra clave «fuerza de voluntad»): "La fuerza de voluntad se agota a media tarde, y por eso todo lo que construyes sobre ella se cae."

**6. Pausa 1 · Elegir la palabra clave con selector.** Después de investigar, las 3 candidatas se presentan **como opciones del selector** (con flechita), no como lista en texto: cada opción lleva la palabra clave como etiqueta y, en la descripción, el dato que la respalda y su frase puente. La más respaldada va primera y marcada «(Recomendada)». El usuario puede escribir otra. Detente hasta que elija.

### Pausa 2 · Miniatura y longitud

Después de elegir la palabra clave, pide en el mismo mensaje:

1. **La miniatura:** la imagen y el texto que lleva encima. Al recibirla, léela antes de escribir: qué se ve, qué promete junto al título y qué **energía** transmite (marca la energía del arranque del guion).
2. **La longitud:** muestra esta tabla y pregunta con selector, con una opción por fila de la tabla (el usuario puede escribir un número exacto):

> **Tabla de conversión (ritmo: 150 palabras por minuto)**
> - Short / Reel (60 s): ~130–150 palabras
> - Video corto (3–5 min): ~450–750 palabras
> - Video estándar (8–10 min): ~1.200–1.500 palabras
> - Deep dive (15+ min): ~2.200+ palabras

No escribas el guion sin la miniatura y sin este número.

### Mensaje 2 · Investigación y guion

**7. Investigación.** Busca en internet los datos que necesita el guion para cumplir la promesa: cifras, casos, ejemplos, fechas. Prioriza fuentes fiables y recientes. Resuelve también las dudas de la gente que salieron en la IBUS.

**8. Guion.** Solo cuando tengas título + miniatura + ADN + palabra clave + longitud. Estructura obligatoria:

**A. La introducción (00:00–00:30)**
- **00:00–00:05 · Cumplir el empaque.** La primera frase confirma lo que prometen el título y la miniatura. Con la energía de la miniatura. Si alguien solo ve estos 5 segundos, sabe que está en el video correcto.
- **00:05–00:10 · El Puente Lógico.** La palabra clave entra como causa o contexto del título (la frase elegida en la Pausa 1, pulida). Natural, sin mencionar búsquedas.
- **00:10–00:30 · La apuesta, en el formato que promete el título.** Antes de escribirla, mira qué formato promete **el título** (no el nicho) y escribe estos 20 segundos **en ese formato**, para que el espectador confirme que recibe lo que vino a buscar. La expectativa sube con contenido concreto **dentro** del propio contenido: **nunca como lista o índice de temas** («vas a descubrir quién…, qué… y por qué…») ni como amenaza («si te vas…»). Según lo que promete el título:

  | El título promete… | Del segundo 10 al 30 |
  |---|---|
  | Historia, película, caso real | **Escena**: presente, lugar, acción y una frase o diálogo real; el bucle es lo que pasará después en la historia |
  | Explicación, cómo funciona | El fenómeno o el problema **en marcha** (un ejemplo concreto que se ve), no los puntos que se explicarán |
  | Lista o top | Entrar directo al primer elemento o a un adelanto concreto del mejor |
  | Tutorial o método | El resultado final a la vista y el primer paso |
  | Noticia o polémica | El hecho concreto y la reacción, no un resumen de temas |

  **Esta tabla no es un estilo único:** cada guion adapta el gancho a su propio título, nicho y canal (calibración del Mensaje 1). Nunca copies el gancho de otro guion ni uses «escena» si el título no promete una historia. Si el título mezcla formatos, manda el que más pesa en el título y la miniatura. Las preguntas de la IBUS se responden a lo largo del guion, no se anuncian en lista.
  *Caso real del error (canal de películas bíblicas, título «CALEB – La Película»):* la frase índice «Quédate hasta el final: vas a descubrir…» en 0:15 coincidió con la caída del 98 % al 58 % en el segundo 30.

**B. El desarrollo (montaña rusa)**
- Divide el contenido en bloques según la longitud elegida.
- **Open loops:** al cerrar una idea, abre la intriga de la siguiente ("pero esto no sirve de nada si no sabes lo que viene…"). Siempre debe haber una intriga abierta.
- **Cambios de ritmo:** cada 30–45 segundos (≈75–110 palabras) algo cambia para despertar al espectador: un dato fuerte, una pregunta, un ejemplo, un giro. Márcalo con una nota `[EN PANTALLA: …]`.
- Cada dato importante lleva su fuente.

**C. El cierre (retención final)**
- Entrega el último valor fuerte (no lo gastes antes).
- CTA rápido y directo, en una o dos frases. Sin despedidas largas.

## Formato de entrega

- Tiempos `[00:00]` al inicio de cada bloque, calculados con 150 palabras por minuto.
- Texto hablado limpio, en párrafos cortos, listo para leer en voz alta.
- **Notas `[EN PANTALLA: …]`** en línea propia: recomendaciones cortas de qué imagen, video, gráfica o texto mostrar (sirven para buscar o generar recursos). No cuentan como palabras.
- Si el guion pasa de ~1.500 palabras, entrégalo por partes de ~1.300 palabras y, al final de cada una, pregunta con selector: «Sigue con la siguiente parte» o «Ajustar algo».
- Al final:
  - **Versión limpia para copiar y pegar:** todo el guion, solo con el texto hablado (sin tiempos ni notas), dentro de un bloque de código. Si el guion es largo, una versión limpia por parte, al final de cada parte.
  - **Fuentes:** lista numerada de los links usados.
  - **Conteo real de palabras habladas** (sin las notas) frente al objetivo. Tolerancia ±5 %; si se sale, ajusta antes de entregar.

## Control de calidad antes de entregar

- ¿Tengo los 4 inputs, la miniatura, la longitud y la búsqueda web funcionando?
- ¿Respeté título y miniatura sin proponer cambios?
- ¿El ADN del canal (tono, humor, avatar) se nota en el guion?
- ¿Los primeros 5 segundos cumplen el empaque, sin saludo?
- ¿En los segundos 5–10 está el Puente Lógico con la palabra clave elegida, sin mencionar búsquedas en ninguna parte del guion?
- ¿Entregué la versión limpia para copiar y pegar?
- ¿Hay apuesta antes del segundo 30, hecha con contenido concreto y sin frases de amenaza o relleno («si te vas…»)?
- ¿Del segundo 10 al 30 se entrega el formato que promete **este** título (escena, fenómeno en marcha, primer elemento, resultado o hecho), sin lista o índice de temas? ¿Está adaptado al nicho y al canal, y no copiado de otro guion?
- ¿Siempre hay una intriga abierta, y todas se pagan?
- ¿Hay un cambio de ritmo con nota `[EN PANTALLA]` cada 30–45 segundos?
- ¿Cada dato tiene fuente real? ¿Cero datos inventados?
- ¿El cierre entrega valor y el CTA es corto?
- ¿El conteo real de palabras está dentro de ±5 % del objetivo?

## Producción visual (después de entregar el guion)

Empieza cuando el guion ya está entregado completo. Todo pasa **en el mismo chat**, sin otras skills: el guion está arriba y todos los datos (frases, tiempos, personajes) se sacan de ahí.

- **Herramienta oficial:** Google Flow (vídeos de 8 s e imágenes). Todos los prompts se escriben para Flow, en inglés, formato **16:9**.
- **Cualquier nicho:** cada canal sale con **su propio estilo** (el BLOQUE DE ESTILO del alumno), nunca con uno genérico.
- **Cada decisión con selector** (AskUserQuestion o el de claude.ai), nunca como lista en texto.
- **Orden fijo, sin saltar ninguna pausa:** Guion → Fase A (Estilo) → Fase B (Hoja de personajes, aprobación) → Fase C (Primer minuto en vídeo, aprobación) → Fase D (Imágenes en bucle).
- **Límite de Flow: máximo 10 ingredientes (imágenes de referencia) por generación** (actualización de Flow; antes eran 3). Ningún clip ni imagen puede pedir más de 10: **nunca pidas más de 10**. Sube solo las referencias que de verdad salen en esa escena: menos referencias = Flow acierta mejor.
- **Hojas de elenco (solo si hay más de 10 personajes recurrentes).** Con 10 ingredientes, las hojas individuales cubren hasta 10 personajes y casi nunca hace falta elenco. Si el guion tiene **más de 10**, se usa un elenco: **una sola imagen con 2–4 personajes juntos**, de cuerpo entero, uno al lado del otro, sobre fondo neutro. Cuenta como **1 ingrediente** pero lleva varios personajes dentro. Se crea en la Fase B agrupando a los personajes que **salen juntos** en el guion (ej. ELENCO_FAMILIA = Caleb + Mamá + Papá).
- **Tandas de imágenes (para la extensión).** La extensión genera todas las imágenes de una lista con **las mismas referencias subidas para toda la lista**; cada línea elige la suya con `[n]` (ver «Cómo lee la extensión» abajo). Por eso las imágenes se agrupan en **tandas**: todas las imágenes de una tanda usan **las mismas ≤ 10 referencias** (hojas individuales o elencos). Una tanda = una lista para la extensión. El alumno sube esas referencias una vez, pega el bloque y la extensión hace el resto. Objetivo: **el menor número de tandas posible** (con 10 ingredientes lo normal es 1 sola tanda; se parte en más solo si hay más de 10 referencias o si conviene separar grupos de personajes que nunca salen juntos).
- **Doble seguro de consistencia:** cada prompt lleva además la **descripción física fija** de cada personaje presente (Fase B). Si la extensión no sabe qué referencia usar, el texto mantiene a cada personaje igual.
- Personajes sin hoja (multitudes, extras): solo descritos en el texto, sin ingrediente.
- **Cómo lee la extensión (FlowFactory) las referencias:**
  - El alumno sube las referencias y la extensión las **numera por orden de subida**: 1, 2, 3…
  - Cada prompt que use una referencia **empieza con `[n]`**: el número de la referencia en ese orden, por ejemplo `[2] 16:9 cinematic video…`. Sin `[n]`, la extensión se detiene con el aviso «Indica al inicio entre 1 y 1 referencias de la biblioteca».
  - Por eso, en cada lista, el encabezado dice **en qué orden subir** las referencias («Sube en este orden: 1. ELENCO_MAGOS, 2. ELENCO_PASTORES»), y cada línea lleva el `[n]` que corresponde.
  - **Clips con personajes: modo «Video con referencias»** (ingredientes). Las hojas y elencos solo guían caras y ropa, y el clip arranca directo en la escena.
  - **Nunca uses «Imagen a video» con hojas o elencos.** Ese modo usa la imagen como **fotograma inicial**: el clip arranca en la hoja gris, se queda fijo 1–2 s y se funde, y hasta mete personajes del elenco que no tocan. «Imagen a video» es solo para una imagen que ya es la primera toma de la escena.
  - **Los clips o imágenes sin personajes recurrentes** van en una lista aparte, **sin referencias y sin `[n]`**. Para vídeo, esa lista se genera en modo «Texto a video».
- **Formato de entrega distinto por fase:**
  - Los **vídeos** (Fase C) van **en listas para pegar**: un bloque por tipo de vídeo, un prompt por línea, con `[n]` donde toque.
  - Las **imágenes** (Fase D) van **en un bloque por tanda**, una por línea, con `[n]` donde toque. Las referencias de la tanda, numeradas, van en el encabezado, fuera del bloque.

### Fase A · Estilo de imagen (pausa obligatoria, antes de todo)

Después de entregar el guion, pide al alumno su prompt de estilo de imagen. **Es obligatorio: sin estilo no se avanza.** Ese estilo se usa en TODO lo que sigue (hojas de personaje, vídeos e imágenes) para que personajes y escenas cuadren.

Selector con dos opciones:

1. **«Ya tengo mi estilo»:** lo pega y se guarda como **BLOQUE DE ESTILO** fijo.
2. **«No tengo, ayúdame a crearlo»:** guíalo paso a paso:
   a. Que busque una imagen que le guste para su canal (una referencia o un canal que admire) y le saque captura.
   b. Que la suba a ChatGPT (o la IA que prefiera) con este prompt exacto, que le entregas listo para copiar en un bloque de código:

      ```
      Analiza esta imagen y descríbeme SOLO su estilo visual general, no su contenido, para reutilizarlo en imágenes nuevas de mis vídeos: técnica (foto realista, ilustración 2D, 3D, acuarela, etc.), paleta de color, iluminación, contraste, textura y grano, nivel de detalle, tipo de encuadre y lente, y atmósfera. Entrégamelo como UN solo párrafo en inglés listo para pegar al final de cualquier prompt de imagen, sin mencionar personajes, objetos ni el tema de la imagen.
      ```

   c. Que pegue aquí el resultado. Ese párrafo pasa a ser su **BLOQUE DE ESTILO**.

El BLOQUE DE ESTILO se pega **tal cual, al final de cada prompt** de las fases B, C y D.

### Fase B · Hoja de personajes

- Detecta en el guion **solo los personajes recurrentes** (los que aparecen 2 veces o más). Los que salen una sola vez no llevan hoja. Los escenarios no interesan aquí, solo los personajes.
- Por cada personaje:
  - **Nombre fijo** que sirve de ID (se usa igual en todas las fases).
  - **Descripción física fija:** edad aparente, rasgos, pelo, ropa, complexión.
  - **Prompt de hoja de personaje:** el mismo personaje en varios ángulos (frente, perfil, tres cuartos y espalda), fondo neutro + el BLOQUE DE ESTILO.
- **No inventes rasgos que contradigan el guion.** Si el guion no da un dato, propónlo y márcalo como `(propuesta)`.
- **Las hojas individuales se hacen siempre:** son el molde de la cara de cada personaje, se usan en los vídeos y sirven para crear los elencos.
- **Hojas de elenco:** solo si el guion tiene **más de 10 personajes recurrentes**, agrúpalos en elencos de 2–4 personajes según **quién sale junto** en el guion (ver «Hojas de elenco» arriba). Cada elenco lleva:
  - Un **ID** (ej. `ELENCO_FAMILIA`) y la lista de personajes que contiene.
  - Un **prompt de elenco**: los personajes de cuerpo entero, uno al lado del otro, mirando a cámara, fondo neutro, cada uno con su descripción física fija + BLOQUE DE ESTILO. Se genera en Flow subiendo como ingredientes las hojas individuales de esos personajes (todas caben: máx. 10 por generación).
  - Un personaje puede estar en un solo elenco: así cada imagen sabe de qué elenco tirar.
  - Con 10 personajes recurrentes o menos (lo normal), no hace falta elenco: las hojas individuales caben como ingredientes.
- Al entregar, dile al alumno que **descargue cada hoja y cada elenco y los guarde con su ID** (ej. `CALEB_85.png`, `ELENCO_FAMILIA.png`), porque Flow no pone nombres; y dale una tabla de cómo reconocer cada uno (rasgos visibles clave).
- El alumno genera las hojas en Flow. Después, selector: **«Apruebo los personajes»** / **«Quiero cambiar alguno»**. Si elige cambiar, pregunta cuál y qué cambia, y rehaz **solo ese**.
- **Desde aquí, la descripción fija de cada personaje se pega TAL CUAL en cada prompt donde aparece.** Eso es lo que mantiene la consistencia.
- Si el guion no tiene personajes recurrentes, dilo en una línea y pasa a la Fase C.

### Fase C · Primer minuto en vídeo

Regla de la academia: **el primer minuto siempre es vídeo.**

- Clips de **8 s** en Flow. Cubre aproximadamente el primer minuto: **entre 7 y 9 clips**, ajustando el corte al **final de la frase del guion más cercana al minuto**, para no cortar una idea a la mitad. Usa los tiempos del guion (150 palabras por minuto ≈ 20 palabras por clip de 8 s).
- Por cada clip:
  - El **tramo exacto del guion** que cubre (palabras y tiempo, por ejemplo 0:00–0:08).
  - Los **personajes** que aparecen (sus hojas se usan como referencia / ingredientes en Flow).
  - Un **prompt de vídeo de 8 s**: acción, movimiento de cámara y encuadre + descripción fija de cada personaje + BLOQUE DE ESTILO, en 16:9.
- **Lo que se ve tiene que coincidir con lo que se dice** en ese tramo, sobre todo en el gancho (0–5 s) y el Puente Lógico (5–10 s).
- Entrega:
  1. Una **tabla**: clip n · tramo del guion (narración) · tiempo · referencia `[n]` o «sin referencia».
  2. **Lista 1 · «Video con referencias»**, con los clips que tienen personajes:
     - Encabezado fuera del bloque: el orden de subida de las referencias y qué clips entran.
     - Un solo bloque de código, un prompt por línea, cada uno empezando con su `[n]`.
     - Sin numeración ni líneas en blanco dentro del bloque.
  3. **Lista 2 · «Texto a video»**, con los clips sin personajes: un solo bloque, un prompt por línea, sin `[n]` y sin referencias.
  4. El **orden de montaje** (clip 1, 2, 3…): las listas no siguen el orden del guion.
- **Aviso:** recuérdale al alumno que la Lista 1 va en «Video con referencias», **no** en «Imagen a video». Si no, el clip arranca congelado en la hoja de personajes.
- Selector: **«Apruebo los vídeos»** / **«Quiero cambiar alguno»** (si cambia, pregunta cuál y qué, y rehaz solo ese).

### Fase D · Imágenes en bucle (desde donde termina el vídeo hasta el final)

- Selector de cantidad: **«20 imágenes clave (Recomendado)»** / **«Todo el guion, una imagen por escena (proceso muy largo, cientos de imágenes)»** / **«Otro número»** (el alumno escribe cuántas).
- Las imágenes son **aparte** de los clips del primer minuto: empiezan donde termina el último clip.
- Elige los **momentos más impactantes**, los que cuentan la historia, **repartidos por los bloques del guion** (no amontonados al principio).
- Por cada imagen:
  - La **frase exacta del guion donde entra**.
  - **Hasta qué frase se mantiene** en bucle.
  - Un **prompt**: escena + descripción fija de los personajes presentes + BLOQUE DE ESTILO, en 16:9.
- **Agrupa las imágenes en tandas** según las referencias que necesitan (ver «Tandas de imágenes» arriba): todas las imágenes de una tanda usan las mismas ≤ 10 referencias. Las imágenes sin personajes recurrentes pueden ir en cualquier tanda. Haz el menor número de tandas posible.
- Entrega:
  - Una **tabla general**, antes de las tandas: imagen n · frase donde entra · hasta qué frase · rango de tiempo en bucle · tanda.
  - Por cada tanda:
    - Un encabezado fuera del bloque: **«TANDA n · Sube en este orden: 1. ID1, 2. ID2… · Imágenes: 1, 4, 7…»**.
    - Debajo, **un solo bloque de código con los prompts de esa tanda, uno por línea**, para pegarlo de una vez en la extensión de Flow.
    - Cada línea con personaje **empieza con el `[n]`** de su referencia, según ese orden.
    - Sin numeración, encabezados ni líneas en blanco dentro del bloque. Cada línea es un prompt completo, en el orden de la lista de imágenes de la tanda.
  - Las imágenes sin personajes van en una tanda propia, **sin referencias y sin `[n]`**.
  - Como las tandas no siguen el orden del guion, recuérdale al alumno que, al montar, cada imagen va en su tiempo según la tabla general.
- **Objetivo:** que al ponerla en bucle, la imagen coincida con lo que se escucha en ese momento.
- Si son muchas imágenes (más de ~30), entrega las tandas por partes y pregunta con selector «Sigue con la siguiente tanda» / «Ajustar algo».

### Control de calidad de la producción visual

- ¿Tengo el BLOQUE DE ESTILO antes de escribir cualquier prompt? ¿Va al final de todos?
- ¿Solo hay hoja para personajes que aparecen 2 veces o más? ¿Los datos propuestos están marcados `(propuesta)`?
- ¿La descripción fija de cada personaje está pegada igual en todos los prompts donde sale?
- ¿Ningún clip ni imagen pide más de 10 ingredientes? ¿Los vídeos indican sus «Ingredientes (máx. 10)» y cada tanda de imágenes sus referencias (máx. 10)?
- ¿Solo uso elencos si hay más de 10 personajes recurrentes, y cada personaje está en un solo elenco?
- ¿Todas las imágenes de una tanda usan las mismas referencias? ¿Hice el menor número de tandas posible?
- ¿Cada prompt lleva la descripción física fija de los personajes presentes (doble seguro)?
- ¿Esperé la aprobación de personajes antes de los vídeos, y la de vídeos antes de las imágenes?
- ¿Los clips cubren ~1 minuto (7–9) y cortan al final de una frase?
- ¿Lo que se ve en cada clip e imagen coincide con lo que se dice en ese tramo?
- ¿Las imágenes empiezan donde termina el vídeo y están repartidas por todo el guion?
- ¿Todos los prompts van en 16:9 y con su tabla?
- ¿Los vídeos van en dos listas para pegar («Video con referencias» con `[n]` y «Texto a video» sin referencias), con su orden de montaje? ¿Las imágenes van en un bloque por tanda, una por línea?
- ¿Cada línea que usa referencia empieza con su `[n]`, y cada encabezado dice en qué orden subir las referencias? ¿Ningún clip con hoja o elenco va en «Imagen a video»?
