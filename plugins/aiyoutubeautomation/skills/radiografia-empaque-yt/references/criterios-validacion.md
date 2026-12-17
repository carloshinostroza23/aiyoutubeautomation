# Criterios de validación: ¿vale la pena modelar esta referencia?

Dos filtros que se suman. El VPH no se reemplaza: es el filtro de demanda. El semáforo es el filtro de oportunidad. Usa solo datos visibles en las capturas.

---

## Filtro 1 · Demanda (VPH)

Dice cuántas personas entran al video por cada hora que pasa: si el tema está caliente ahora.

| VPH | Lectura |
|---|---|
| ≥ 100 | Temazo. Modelar cuanto antes: la ventana se cierra cuando otros copian. |
| 20 – 99 | Buen tema, demanda activa. |
| < 20 | Señal débil. Solo pasa si el multiplicador es verde o amarillo (4x o más). |

**Ajuste por antigüedad (obligatorio):**
- **Menos de 48 h:** todo video nuevo tiene VPH alto por el empuje inicial a suscriptores. Márcalo como "señal temprana". Pasa solo si además el multiplicador es 4x o más, o si el VPH es ≥ 100.
- **De 3 días a 3 meses:** la lectura más fiable. Un VPH ≥ 20 aquí es tendencia real.
- **Más de 3 meses con VPH ≥ 20:** evergreen fuerte. Sigue entrando gente sin empuje de novedad.
- **Sin VPH visible:** calcula vistas ÷ horas desde la publicación, márcalo como "VPH estimado" y baja la confianza un nivel.

Reporta también las vistas por día aproximadas (200.000 vistas en 2 semanas no es lo mismo que en 3 años).

⛔ **Corte del filtro 1:** VPH < 20 y multiplicador menor de 4x → NO MODELAR.

---

## Filtro 2 · Oportunidad (semáforo)

| Criterio | 🟢 Verde | 🟡 Amarillo | 🔴 Rojo |
|---|---|---|---|
| 1. Multiplicador | 7x o más | 4x – 6,9x | menos de 4x |
| 2. Ola (solo ruta A) | 3 o más canales distintos con outlier este mes | 2 canales | solo la referencia |
| 3. Frescura | 14 días o menos | 15 – 21 días | más de 21 días |
| 4. Hueco en el idioma del usuario, ruta A | nadie lo hizo o solo hay videos flojos | 1 – 2 versiones flojas | ya existe una versión que funcionó |
| 4. Hueco, ruta B | el original es la única versión que funcionó | 1 – 2 copias flojas | otra copia ya funcionó, o hay 3 o más copias |
| 5. Encaje con el canal | Condicional. Ver abajo. | | |

### Cómo leer cada criterio

**1. Multiplicador.** El badge que muestra la extensión ("3.5x" = el video lleva 3,5 veces las vistas normales del canal).
- Sin badge: con la captura de la pestaña Videos del canal de referencia, estima el promedio de vistas, divide y escribe "multiplicador estimado". Un multiplicador estimado **baja un nivel la confianza**.
- Si no hay badge ni pestaña Videos, pide la captura (`guia-capturas.md`). Vistas ÷ suscriptores solo sirve como señal de apoyo, nunca como sustituto del multiplicador.

**2. Ola (solo ruta A).** En la captura de la búsqueda en inglés (Este mes + Popularidad), cuenta cuántos **canales distintos** tienen un video que destaca: 7x o más, o más vistas que suscriptores. La referencia cuenta como uno. Una ola de 3 o más canales pesa más que un éxito aislado. En ruta B escribe "No aplica".

**3. Frescura.** Días desde la publicación de la referencia. Llegar primero al idioma del usuario es la ventaja; cada semana de retraso la reduce.
- Si el video tiene más de 21 días pero su VPH actual es ≥ 20 (el tema sigue caliente), la frescura cuenta como 🟡 en vez de 🔴 y se dice por qué.

**4. Hueco.** En la captura de la búsqueda en el idioma del usuario (Este mes), mira si ya hay videos con el mismo tema y la misma promesa y cómo les fue. "Funcionó" = destaca frente a su canal (multiplicador visible alto o más vistas que suscriptores). "Floja" = no destaca.

**5. Encaje con el canal.** Solo se evalúa si llega la pestaña Populares del canal propio y el canal tiene **10 o más videos largos**: ¿el tema y la promesa se parecen a lo que mejor le funciona? **Nunca bloquea, solo advierte.** En canales nuevos o sin esa captura: "No aplica".

### Veredicto del semáforo (criterios 1 a 4)

- ⛔ **Corte:** multiplicador en rojo, hueco en rojo, o 2 o más criterios en rojo. Si el corte viene del hueco y el tema tiene demanda, el veredicto es 🟠 y no 🔴 (ver «Veredicto final»).
- 🟢 **Verde:** ningún amarillo ni rojo en los criterios 1 a 4.
- 🟡 **Amarillo:** cualquier otro caso. Continúa, con cada advertencia explicada en una línea.

---

## Corte de replicabilidad (se mantiene)

Revisa si el empaque depende de algo que el usuario no tiene:
- Una persona famosa o el propio creador como gancho ("reaccioné a…", "mi historia con…").
- Acceso exclusivo, dinero o lugar que el usuario no puede mostrar.
- Una noticia de un solo día que ya pasó.
- Resultados personales del creador original ("gané 10.000 $"). Se puede modelar con un resultado real del usuario; nunca inventándolo.

⛔ **Corte:** si la promesa no se puede cumplir sin cambiarla → NO MODELAR (cambiarla rompería la réplica fiel).

---

## Engagement (solo si lo envían; nunca cambia el veredicto)

- Si los likes son menos del 1–2 % de las vistas, añade la alerta: **"promesa posiblemente incumplida"**. Revisa los comentarios, si los hay, para confirmarlo.
- De los comentarios se extraen las dudas del público para el Action Plan («promesa en el contenido»).
- Si muchos comentarios hablan de engaño o clickbait, dilo como alerta fuerte, pero el veredicto lo siguen decidiendo los filtros.

---

## Veredicto final

- 🟠 **TEMA CALIENTE, PROMESA SATURADA:** el tema está bien y solo está gastada esta promesa en el idioma del usuario. Se da cuando se cumplen las cuatro condiciones a la vez:
  1. El filtro 1 está superado (hay demanda).
  2. El multiplicador no está en rojo (4x o más).
  3. El hueco está en 🔴.
  4. No hay corte de replicabilidad.
  La frescura o la ola de la referencia en rojo no lo impiden, porque se va a cambiar de referencia; solo se mencionan. No es un «no»: abre la **Ruta C · promesa hermana** (ver abajo).
- 🔴 **NO MODELAR:** cualquier otro corte (filtro 1, multiplicador en rojo, 2 o más rojos sin hueco en rojo, o replicabilidad). Di si es **tema frío** (falla la demanda) o **referencia débil o no replicable** (falla la referencia, no el tema).
- 🟢 **MODELAR YA:** filtro 1 superado y semáforo verde. Si VPH ≥ 100, dilo como prioridad.
- 🟡 **MODELAR CON ADVERTENCIAS:** filtro 1 superado y semáforo amarillo, o filtro 1 superado solo por la vía de "VPH < 20 con multiplicador 4x o más". Cada advertencia se explica. Si la frescura está en amarillo, la urgencia es publicar lo antes posible. Si el hueco está en amarillo, recomienda que el usuario mire los títulos modelados para diferenciarse de las copias flojas.

**Confianza (Alta / Media / Baja):** baja un nivel por cada uno de estos: multiplicador estimado, VPH estimado, estilo deducido solo de una imagen, captura borrosa o recortada que obligó a suponer.

---

## Ruta C · Promesa hermana (solo con veredicto 🟠)

**Para qué sirve.** El tema está caliente, pero esta promesa ya está gastada en el idioma del usuario. Se sigue con **el mismo tema concreto** y se le cambia la promesa: la misma limonada con otro letrero. Así el usuario aprovecha el timing del tema sin repetir la promesa que ya tiene copias, y no tiene que salir a buscar a ciegas.

**Mismo tema concreto = el mismo personaje, suceso, herramienta o producto de la referencia** (si la referencia es Moisés, las candidatas hablan de Moisés). **No vale saltar a otro tema del subnicho** (de Moisés a Adán y Eva): eso es cambiar de producto, no de letrero.

**De dónde salen las candidatas.** Solo de los videos visibles en las capturas recibidas: la búsqueda de la ola (ruta A), la búsqueda del hueco y la pestaña Videos del canal de referencia, si llegó. Cada pieza de cada candidata tiene que verse en una captura. **Nunca promesas sin prueba.**

### Tipo 1 · Promesa probada
Un video visible **del mismo tema concreto**, con otra promesa, que destaca. Vale si cumple todo esto:
1. **Mismo tema concreto** y la misma audiencia, y el usuario puede cumplirla en su video.
2. **Otra promesa:** en la frase «Si veo este video voy a ___», la respuesta es distinta. Reformular la promesa saturada con otras palabras **no cuenta**.
3. **Destaca:** multiplicador visible de 4x o más. Sin badge, vale «más vistas que suscriptores», marcado «estimado», y baja la confianza un nivel.
4. **Datos visibles:** título, vistas y antigüedad. Si falta alguno, no se propone.
5. **Hueco abierto:** en la búsqueda en el idioma del usuario no hay ya una versión de esa promesa que haya funcionado.

### Tipo 2 · Promesa construida
**El tema lo prueba la referencia** (su VPH). **El ángulo lo prueba otro video visible del mismo subnicho** que destaca. El ángulo es la forma de la promesa, no el tema: «lo que no te mostraron», «la escena que cortaron», «el último día de…», «X contra Y», «lo que pasó después de…», «el secreto de…». Se aplica el ángulo al tema. Vale si cumple todo esto:
1. **El video del ángulo destaca:** 4x o más (o más vistas que suscriptores, «estimado») y se ven su título, vistas y antigüedad.
2. **Otra promesa:** aplicado al tema, da una promesa distinta de la saturada y de sus copias.
3. **El tema la sostiene sin inventar hechos:** lo que promete existe en la historia, el producto o el caso del tema. Si hay que inventar algo para cumplirla, no se propone.
4. **Hueco abierto:** en las capturas del idioma del usuario no existe ya esa combinación (tema + ángulo) funcionando.

Riesgo **medio**: son dos pruebas separadas, no un solo video que lo demuestre todo. La confianza baja un nivel.

**Una sola referencia por empaque.** En el tipo 2, el **video del ángulo es la referencia única**: de él salen la fórmula del título, la composición de la miniatura y la anatomía. La referencia original solo prueba la demanda del tema; de su empaque no se copia nada. Así nunca se mezclan dos empaques.

### Cómo se entrega
Primero, una línea clara: «Tu tema está bien; lo que está gastado es esta promesa». Después, una tabla con **5 candidatas como máximo**: primero las de tipo 1 (de mayor a menor multiplicador) y después las de tipo 2 (de mayor a menor multiplicador del ángulo).

| # | Tipo | Promesa en una frase | Prueba del tema | Prueba del ángulo (título exacto · multiplicador · antigüedad · vistas) | Título de ejemplo | ¿Versión en el idioma del usuario? |
|---|---|---|---|---|---|---|

- En el tipo 1, «Prueba del tema» y «Prueba del ángulo» son el mismo video: escríbelo una vez y pon «—» en la otra columna.
- El título de ejemplo es solo para que se entienda el letrero; los títulos de verdad salen en el Mensaje 2.

Pide con selector cuál sigue y **detente**. No hagas la anatomía ni pidas estilo todavía. **No recomiendes ninguna.**

**Si no hay ninguna candidata de los dos tipos:** da **una sola búsqueda concreta del mismo tema concreto** (por ejemplo «Moses movie», no «bible»), en el idioma de la ola (inglés en ruta A), con los filtros «Este mes» + «Popularidad», para encontrar más ángulos. Pide esa captura y detente. Con ella, repite la Ruta C. Si sigue sin haber candidatas, el veredicto pasa a 🔴 y explicas qué tipo de referencia buscar.

### Cuando el usuario elige una
- **Tipo 1:** ese video pasa a ser **la nueva referencia única**. Su VPH y su multiplicador se leen de la captura de búsqueda si se ven; si no se ve el VPH, se calcula como vistas ÷ horas y se marca «estimado»; si tampoco se puede, pide la captura de la referencia de ese video.
- **Tipo 2:** el **video del ángulo** pasa a ser la nueva referencia única, con el tema sustituido. En la ficha se añade: «Tema sustituido: [tema] · demanda probada por [título de la referencia original] (VPH [x])». En los filtros:
  - **Demanda (filtro 1) y frescura:** se leen de la referencia original, porque el timing es del tema.
  - **Multiplicador:** el del video del ángulo.
  - **Hueco:** el de la combinación tema + ángulo en el idioma del usuario.
- Si la búsqueda en el idioma del usuario que ya tienes no cubre la nueva promesa, pide solo esa captura de hueco.
- Vuelve a empezar el Mensaje 1 con la nueva referencia: ficha, filtros, semáforo y todo lo demás, sin saltarse nada. La anterior queda descartada: nunca se mezclan.
- Si la nueva referencia también sale 🟠, vuelve a dar la tabla solo con candidatas que no se habían mostrado. Si ya no quedan, sigue la regla de «si no hay ninguna candidata de los dos tipos».

## Referencia en otro idioma

El VPH y el multiplicador demuestran demanda en el mercado de la referencia, no en el del usuario. Por eso en la ruta A la ola y el hueco son obligatorios: la ola confirma que el tema no es un golpe de suerte, y el hueco confirma que en el idioma del usuario todavía hay sitio.
