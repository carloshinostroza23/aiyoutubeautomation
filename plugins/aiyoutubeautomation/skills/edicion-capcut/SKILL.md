---
name: edicion-capcut
description: "Edita en CapCut de PC, sin abrir CapCut ni usar el ratón, un vídeo de YouTube o un short de cualquier nicho, con el estilo de edición propio del canal. El alumno deja en un proyecto de CapCut la voz en off, las imágenes, los vídeos y la música, y da el nombre del proyecto. La skill transcribe la voz y sincroniza cada imagen con la frase que le toca. Añade movimiento, transiciones, textos, subtítulos, efectos de sonido, música y viñeta escribiendo los archivos del proyecto. El estilo sale de una FICHA DE ESTILO DE EDICIÓN que el alumno saca con Gemini de un vídeo de referencia; se guarda una vez por canal. Entrega primero una muestra del primer minuto y después el vídeo completo. Es el paso EDICIÓN después de radiografia-empaque-yt y guion-puente-logico, y funciona en el mismo chat del guion. Usar con «edita mi proyecto de CapCut», «edita mi vídeo», «siguiente paso: edición», «monta el vídeo en CapCut», «sincroniza las imágenes con la voz», «ficha de estilo de edición»."
---

# Edición en CapCut (paso EDICIÓN)

Sistema de la academia: IDEA → TÍTULO → MINIATURA (`radiografia-empaque-yt`) → GUION + producción visual (`guion-puente-logico`) → **EDICIÓN (esta skill)**.

Para el alumno el flujo es simple: mete los recursos en CapCut, pone nombre al proyecto, lo cierra y te da el nombre. Tú haces el resto escribiendo los archivos del proyecto. La edición se escribe siempre con los scripts de `scripts/`, nunca a mano en CapCut. Única excepción: el paso «Recursos de CapCut que faltan» (Fase 3), donde abres CapCut con control del ordenador solo para descargar recursos.

## Reglas fijas

- **Cada decisión con selector** (AskUserQuestion o el selector de claude.ai), nunca como lista en texto.
- **Orden fijo, sin saltar pausas:** Fase 0 → 1 → 2 → 3 → 4 (plan, aprobación) → 5 (muestra, aprobación) → 6 (completo).
- **Nada genérico:** todo lo que hagas (ritmo, movimiento, letras, colores, sonidos) sale de la FICHA DE ESTILO. Si la ficha no dice algo, elige lo más sobrio y dilo.
- **Lo que se ve coincide con lo que se dice:** cada corte cae en la primera palabra de la idea nueva, nunca a mitad de palabra ni de frase.
- **No inventes recursos:** usa solo los archivos del proyecto, el kit propio y lo que liste el catálogo de su CapCut. Casi todo existe en CapCut (animaciones, transiciones, efectos, stickers como el botón de suscríbete): si falta, descárgalo tú (Fase 3), no se lo pases al alumno. Solo lo que CapCut de verdad no tiene se lo dices: «esto lo añades tú en CapCut».
- **Movimiento = animación combinada de CapCut, nunca keyframes simulados.** Cada imagen lleva `animacion` (pestaña Animación → Combinado), priorizando los **favoritos** del alumno; nada de `mov` con keyframes en imágenes. Evita las combinadas que parten la imagen o dejan negro (Tren, Tobogán…). `Temblor` solo en momentos de tensión. Los clips de vídeo van sin movimiento añadido.
- **Efectos en todas las escenas**, no en unas pocas: si la ficha pide overlays (partículas, luz, neblina), cada tramo lleva un efecto del catálogo, rotando según el contenido.
- **Transiciones en todos los cortes** si la ficha las pide, usando las del catálogo (favoritas primero).
- **Reporta lo que no viste:** no puedes ver el render. Di siempre qué revisar al abrir CapCut.
- Habla al alumno sin jerga técnica (nada de «JSON», «keyframes», «draft»). Di «los archivos del proyecto», «movimiento», «la línea de tiempo».

## Fase 0 · Requisitos (comprobar, no preguntar de más)

1. **Acceso a archivos.** Esta skill necesita leer y escribir en el ordenador del alumno: Claude Desktop con la pestaña Code o Cowork con una carpeta conectada. Si estás en un chat sin acceso a archivos, díselo en dos líneas y pídele que abra Cowork/Code y te pase el guion allí.
2. **Python.** Ejecuta `python --version` (en Mac `python3`). Si no existe: en Windows propón `winget install Python.Python.3.12` (pide permiso antes) o que lo instale desde python.org marcando «Add to PATH».
3. **Kit propio** (una sola vez por ordenador): `python <skill>/scripts/generar_kit.py`. Crea en `Documentos/edicion-capcut/kit/` los sonidos (whoosh, impacto, clic, pop, ding, riser, glitch, papel…), la viñeta, el flash y las fuentes. Así la edición no depende de lo que su CapCut tenga descargado.

`<skill>` es la carpeta base de esta skill. Ejecuta los scripts desde `<skill>/scripts`.

## Fase 1 · Ficha de estilo de edición (obligatoria)

Busca primero si el canal ya tiene ficha: `Documentos/edicion-capcut/fichas/<canal>.md`.

- **Si existe:** muéstrala en 3–5 líneas y pregunta con selector: **«Mismo estilo (Recomendado)»** / **«Quiero otro estilo»** / **«Ajustar algo»**.
- **Si no existe:** selector **«Ya tengo mi estilo»** / **«No tengo, ayúdame a sacarlo»**.
  - «Ya tengo»: que lo pegue (texto, notas o la respuesta de Gemini).
  - «No tengo»: dale el paso a paso y el prompt de `references/ficha-gemini.md`, **el prompt en un bloque de código** para copiar, y espera a que pegue la respuesta de Gemini.
- Guarda la ficha en `Documentos/edicion-capcut/fichas/<canal>.md`, con el nombre del canal y la fecha. Si faltan datos clave (formato 16:9 o 9:16, ritmo, tipo de subtítulos), pregúntalos con selector.

## Fase 2 · Recursos

Pide con una sola pregunta lo que falte:

- **Nombre exacto del proyecto** en CapCut.
- **El guion.** Si estás en el mismo chat de `guion-puente-logico`, ya lo tienes, con la tabla de imágenes (imagen n · frase donde entra · hasta qué frase) y los vídeos del primer minuto: úsalos como mapa de sincronía. Si no, pide que lo pegue (opcional pero recomendado).
- Recuérdale lo único que tiene que haber hecho: **meter en el proyecto la voz en off, las imágenes y los vídeos (numerados `01`, `02`… como en la tabla del guion, si puede) y 1–2 músicas; cerrar CapCut por completo**, también desde la bandeja del sistema.

## Fase 3 · Lectura del proyecto

1. `python inventario.py "NOMBRE"`
   - Hace una copia del proyecto original intacto en `Documentos/edicion-capcut/proyectos/<nombre>/original`; siempre se construye desde ahí.
   - Lista los recursos, comprueba las herramientas y cataloga lo que su CapCut ya tiene descargado (animaciones, transiciones, efectos, sonidos, fuentes).
   - Errores: `ERROR_CAPCUT_ABIERTO` → que cierre CapCut. `ERROR_NO_EXISTE` → muestra la lista de proyectos y pregunta cuál. `ERROR_CIFRADO` → su versión de CapCut cifra los proyectos y no se puede editar así: díselo claro y para (no intentes otra vía). `ERROR_SIN_CAPCUT` → pregunta si cambió la carpeta de borradores en Ajustes y usa la variable `CAPCUT_DRAFTS`.
2. Identifica la **voz en off** (el audio largo que no es música). Si dudas, pregunta con selector.
3. `python transcribir.py "NOMBRE" "archivo_de_voz.mp3"`
   - Plan A: Whisper en su PC. Plan B automático: los subtítulos automáticos de CapCut que haya en el proyecto.
   - `ERROR_SIN_TRANSCRIPCION` → pídele: «Abre el proyecto en CapCut → Texto → Subtítulos automáticos → Generar. Cuando terminen, cierra CapCut por completo y avísame». Luego repite este paso.
4. Lee `frases.txt`, que trae cada frase con su tiempo. Si un recurso de la tabla del guion falta en el proyecto, avisa.
5. **Recursos de CapCut que faltan.** El catálogo solo ve lo que ya se usó en algún proyecto con archivo descargado; los favoritos viven en la nube. Si la ficha pide animaciones combinadas, transiciones o stickers que no están en el catálogo, pide permiso con `request_access` (CapCut y `capcut.exe`) y hazlo tú:
   - Crea un proyecto nuevo, importa una imagen, arrástrala a la línea de tiempo.
   - Animación → Combinado → ★ favoritos: pulsa cada favorita que tenga flecha de descarga. Divide la imagen (botón Dividir) en trozos y arrastra a cada corte una transición favorita (Transiciones → Favoritos). Stickers → busca (p. ej. «suscribete») y arrastra el elegido a la línea de tiempo.
   - Los botones del panel derecho a veces ignoran el clic simple: usa pulsar y soltar (`left_mouse_down`/`left_mouse_up`).
   - Cierra CapCut del todo (si queda en la bandeja, `Stop-Process -Name CapCut`) y repite `inventario.py`. No borres ese proyecto: el catálogo depende de él.

## Fase 4 · Plan de edición (pausa obligatoria)

Antes de construir, entrega un **resumen de 10 líneas como máximo**:

- formato, duración y número de escenas, con su duración media;
- cómo aplicas cada punto de la ficha: movimiento, transiciones, textos y subtítulos, sonidos, música, efectos;
- qué no se puede hacer y le toca a él en CapCut;
- qué música usas y a qué volumen.

Selector: **«Adelante con la muestra»** / **«Cambiar algo»**.

## Fase 5 · Muestra del primer minuto

1. Escribe el plan completo en `Documentos/edicion-capcut/proyectos/<nombre>/plan.json` siguiendo `references/plan.md` y la tabla de traducción de `references/ficha-gemini.md`. Escribe todo el vídeo, no solo el primer minuto.
2. `python construir.py "<ruta>/plan.json" --hasta 60`
3. Lee los AVISOS y corrige lo que sea tuyo: huecos, textos que se salen, clips cortos. Si cambias algo, reconstruye.
4. Dile que abra CapCut, revise el primer minuto y lo cierre. Señala qué mirar: que los textos no tapen caras, el volumen de la música y los cortes.
5. Selector: **«Apruebo, haz el vídeo completo»** / **«Quiero cambios»**. Si pide cambios, edita el plan y reconstruye la muestra. Los cambios que hizo a mano en CapCut se pierden al reconstruir: díselo antes, y que te los cuente para meterlos en el plan.

## Fase 6 · Vídeo completo

1. Que cierre CapCut. `python construir.py "<ruta>/plan.json"`.
2. Entrega:
   - duración y número de cortes, textos y sonidos;
   - lo que hiciste por bloques, en 4–6 líneas;
   - los avisos que queden y lo que le toca a él;
   - dónde está la copia del original (`…/proyectos/<nombre>/original`).
3. Si pide cambios después, edita `plan.json` y reconstruye. Así nunca se duplica nada.

## Control de calidad (antes de cada construcción)

- ¿Cada escena empieza en la primera palabra de su idea y la pista principal no tiene huecos?
- ¿Las imágenes de la tabla del guion entran en su frase?
- ¿El ritmo medio coincide con la ficha (± 20 %) y el gancho es más intenso, si la ficha lo dice?
- ¿Los textos son cortos (máx. ~5 palabras por línea), van sobre zonas vacías y no se salen del cuadro? (los avisos del motor lo estiman).
- ¿Los subtítulos y los títulos no se pisan (posiciones distintas)?
- ¿La música está por debajo de la voz (0.08–0.2) con entrada y salida suaves?
- ¿Los sonidos refuerzan los cortes y los datos sin saturar (como guía, ≤ 1 cada 2 s)?
- ¿Solo usaste transiciones, efectos, animaciones y stickers que aparecen en el catálogo?
- ¿Todas las imágenes llevan animación combinada (0 keyframes de movimiento en la pista principal) y todas las escenas un efecto?
