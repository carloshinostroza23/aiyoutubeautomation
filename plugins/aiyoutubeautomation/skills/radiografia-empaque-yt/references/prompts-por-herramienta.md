# Prompts de miniatura por herramienta

## Estructura de todo prompt (en este orden)

1. Formato: YouTube thumbnail, 16:9, 1280×720.
2. Referencia: si el usuario sube su cara, avatar o miniatura propia, indica adjuntarla y úsala ("Use the attached photo as the face reference…" / "Match the style of the attached thumbnail…").
3. Protagonista: el usuario o su avatar, rasgos a conservar, ropa si es parte de su marca.
4. Acción y expresión: la que transmite el gatillo de la referencia (no "smiling": "eyes wide, mouth slightly open, eyebrows raised, looking at the object in his hand").
5. Composición exacta: posición del protagonista (left third / center / right third), encuadre, qué objeto, dónde y de qué tamaño, hacia dónde mira o señala.
6. Fondo: color o escena, desenfoque, profundidad.
7. Iluminación: dirección y tono (rim light, luz de estudio, neón…), según el estilo del usuario.
8. Paleta: dominante + acento, del estilo del usuario y con el mismo nivel de contraste que la referencia.
9. Texto: si la herramienta escribe bien texto, el texto exacto entre comillas con tipografía, color, borde y posición. Si no, deja un espacio vacío en la zona exacta ("leave clean empty space in the upper right third for text").
10. Acabado: el render del usuario (foto real, 3D estilo Pixar, ilustración plana…) y 5 a 8 palabras clave de su estilo.

Nunca añadas "hyperrealistic", "8k", "masterpiece" ni estilos que el usuario no usa. Nunca pidas la cara o la marca del creador original.

## Prompt A (Clon) frente a B (Modelado)

La composición es núcleo intocable en los dos.

- **A** describe la composición de la referencia casi plano por plano: misma posición, mismo encuadre, mismo tipo de objeto, mismo esquema de color adaptado a la paleta del usuario, mismo sitio para el texto.
- **B** conserva la misma composición y el mismo orden de lectura, pero simplificada si la original está saturada (menos elementos, el ancla más clara), y con más peso del estilo del usuario en los detalles menores (fondo, objetos secundarios, acabado).
- En ninguno se calca la imagen original ni se usa como imagen de referencia para la herramienta. Si el resultado quedaría casi idéntico también en protagonista y detalles, el riesgo de calco es Alto: cambia detalles menores.

## Sintaxis por herramienta

**ChatGPT (GPT Image):** lenguaje natural en párrafos. Escribe bien el texto: inclúyelo entre comillas y entrega también una versión sin texto. Con referencia: "Use the attached image as…".

**Gemini / Nano Banana:** lenguaje natural. Muy bueno conservando una cara de una foto adjunta: pide "keep the exact face and identity from the attached photo". Para editar una miniatura propia, describe el cambio sobre la imagen adjunta. Texto: correcto en frases cortas; verifica la ortografía en español.

**Midjourney:** frases cortas separadas por comas, de lo más importante a lo menos, y parámetros al final: `--ar 16:9 --style raw`. Cara: `--cref <url de su foto>`; estilo: `--sref <url de su miniatura>`. No escribas texto en el prompt: deja el espacio y que el texto se ponga en Canva.

**Ideogram:** el mejor para texto. El texto entre comillas, con tipografía ("bold condensed sans-serif"), color, borde y posición. Ideal para la versión con texto integrado.

**Flux:** lenguaje natural detallado, de lo más a lo menos importante. Texto corto entre comillas posible; si es largo, deja el espacio.

**Canva / Photoshop a mano:** en lugar de prompt, entrega una ficha de armado: foto que tiene que tomarse (encuadre, expresión, luz), fondo, elementos y su posición, texto con tamaño, color y borde, y orden de capas.

**Otra:** lenguaje natural siguiendo la estructura y una nota sobre qué parámetro ajustar (proporción, referencia de cara).

## Después de cada prompt

Dos líneas:
- Conserva de la referencia: …
- Toma del estilo del usuario: …
