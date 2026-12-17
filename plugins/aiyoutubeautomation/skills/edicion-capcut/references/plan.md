# plan.json — formato que lee `construir.py`

Tiempos en **segundos** del vídeo final. Coordenadas normalizadas: `x` −1 (borde izquierdo) … 1 (borde derecho), `y` −1 (abajo) … 1 (arriba); 0,0 = centro.

```json
{
 "proyecto": "NOMBRE EXACTO EN CAPCUT",
 "lienzo": "16:9",                 // "16:9" (YouTube) o "9:16" (shorts/reels)
 "fin": 59.5,                       // duración total (voz + cola)
 "mov_defecto": "zoom_in",         // movimiento si la escena no dice otro
 "intensidad_defecto": 0.08,       // 0.03 sutil · 0.08 normal · 0.15 marcado
 "dur_transicion": 0.4,

 "escenas": [                       // pista principal, sin huecos, en orden
  {"ini": 0, "fin": 2.0, "media": "01.png",
   "mov": "zoom_in",               // zoom_in · zoom_out · pan_izq · pan_der · pan_arriba · pan_abajo · golpe · temblor · quieto
   "intensidad": 0.08,
   "zoom": 1.0,                    // >1 = punch-in (reusar la misma imagen más cerca)
   "x": 0, "y": 0,                 // reencuadre (con zoom > 1)
   "desde": 0,                     // solo vídeos: segundo del clip donde empieza
   "vol": 0,                       // solo vídeos: volumen del clip (0 = mudo)
   "transicion": "Desvanecimiento oscuro",  // OPCIONAL, sale de esta escena hacia la siguiente; solo si está en el catálogo
   "animacion": "Zoom 1"           // animación combinada del catálogo (sustituye a "mov"); OBLIGATORIA en imágenes, sin keyframes
  }
 ],

 "stickers": [                     // stickers de CapCut: SOLO nombres del catálogo (clave "sticker")
  {"nombre": "Social Media Commerce EN Subscribe Bell", "ini": 54.7, "fin": 61.0, "x": 0, "y": -0.42, "escala": 0.8}
 ],

 "overlays": [                      // kit propio, funcionan siempre
  {"tipo": "vineta", "ini": 0, "fin": 59.5, "fuerza": 0.8},
  {"tipo": "flash",  "ini": 13.35, "dur": 0.1},
  {"tipo": "negro",  "ini": 11.1, "fin": 11.4}
 ],

 "efectos": [                       // efectos de CapCut: SOLO nombres del catálogo
  {"nombre": "Polvo de oro", "ini": 53.3, "fin": 59.5}
 ],

 "estilo_texto": {                  // valores por defecto de todos los textos
  "fuente": "Anton",               // Anton · Montserrat · Cormorant · o una fuente del catálogo
  "color": "#FFF6E6", "acento_color": "#F9B947",
  "borde": "#2E1C0F", "grosor_borde": 0.12, "sombra": true,
  "anim": "pop",                   // pop · subir · ninguna · o animación de texto del catálogo
  "ancho_max": 0.82
 },
 "textos": [
  {"ini": 2.4, "fin": 4.55, "texto": "UN RADIO DE\n2 METROS", "x": -0.62, "y": 0, "tam": 13, "acento": true}
 ],

 "subtitulos": {                    // OPCIONAL: se generan solos desde palabras.json
  "modo": "grupo",                 // palabra · grupo · frase
  "palabras_por_pantalla": 3,
  "fuente": "Montserrat", "tam": 9, "x": 0, "y": -0.72,
  "color": "#FFFFFF", "borde": "#000000", "grosor_borde": 0.1, "anim": "pop",
  "mayusculas": true, "sin_puntuacion": true
 },

 "audio": {
  "voz":    {"archivo": "voz.mp3", "ini": 0, "vol": 1.0},
  "musica": [{"archivo": "musica.mp3", "ini": 0, "fin": 59.5, "desde": 0, "vol": 0.13, "fade_in": 0.8, "fade_out": 2.5}],
  "sfx": [                          // kit: whoosh whoosh_suave swish impacto golpe_grave clic pop ding riser glitch tic papel
   {"t": 1.95, "sonido": "whoosh", "vol": 0.35},
   {"t": 4.6,  "sonido": "impacto", "vol": 0.4, "max": 2.6},          // max = recorta el sonido
   {"t": 40.1, "sonido": "RISER_01", "vol": 0.3, "max": 3.75}          // nombre del catálogo o archivo del proyecto
  ]
 }
}
```

## Reglas del motor
- `media`, `archivo` y sonidos de archivo aceptan el nombre exacto, el nombre sin extensión o el prefijo único (`"01"` → `01_algo.png`).
- Las imágenes se escalan solas para **llenar** el lienzo (sin bandas). `zoom` multiplica sobre eso.
- Un clip más corto que su escena se ralentiza (aviso). Mejor partir la escena o usar `desde` en otro tramo.
- Textos en la misma `capa` que se solapan: el anterior se recorta. Los subtítulos van en su propia capa.
- La música más corta que el vídeo se repite sola.
- `--hasta 60` recorta todo al primer minuto (muestra).

## Tamaños orientativos
| Lienzo | Título grande | Título normal | Subtítulo |
|---|---|---|---|
| 16:9 | 14–16 | 11–13 | 8–9 |
| 9:16 | 15–18 | 12–14 | 8–10 |

En 16:9 cada carácter ocupa ≈ 0,0042 × tam del ancho del lienzo; en 9:16 ≈ 0,0075 × tam. Una línea no debe pasar del 90 % del ancho: parte en dos con `\n`.
