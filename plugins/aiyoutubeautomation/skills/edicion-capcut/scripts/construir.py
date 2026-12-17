"""Paso final del motor. Uso:
    python construir.py plan.json              -> vídeo completo
    python construir.py plan.json --hasta 60   -> muestra (solo los primeros 60 s)
Lee el plan (ver references/plan.md), construye la línea de tiempo y escribe el proyecto de CapCut.
Siempre parte del ORIGINAL limpio (Documents/edicion-capcut/proyectos/<nombre>/original), así se puede
repetir cuantas veces haga falta sin duplicar nada. Antes de escribir guarda una copia del estado actual."""
import copy, json, os, sys
from capcut_comun import (S, us, nid, buscar_proyecto, leer_json, escribir_json, exigir_capcut_cerrado, timelines,
                          carpeta_proyecto, backup_previo, SKILL, TRABAJO)

AVISOS = []


def aviso(t):
    AVISOS.append(t)


# ---------------------------------------------------------------- carga
def cargar():
    a = sys.argv[1:]
    if not a:
        sys.exit("Uso: python construir.py plan.json [--hasta 60]")
    hasta = None
    if "--hasta" in a:
        i = a.index("--hasta")
        hasta = float(a[i + 1])
        del a[i:i + 2]
    plan = json.load(open(a[0], encoding="utf-8"))
    return plan, hasta


PLAN, HASTA = cargar()
NOMBRE = PLAN["proyecto"]
CP = carpeta_proyecto(NOMBRE)
ROOT, PDIR = buscar_proyecto(NOMBRE)
exigir_capcut_cerrado()
ORIG = os.path.join(CP, "original")
if not os.path.isdir(ORIG):
    sys.exit("ERROR: falta el original limpio. Ejecuta primero inventario.py.")
INV = json.load(open(os.path.join(CP, "inventario.json"), encoding="utf-8"))
CAT = json.load(open(os.path.join(CP, "catalogo.json"), encoding="utf-8"))
T = json.load(open(os.path.join(SKILL, "assets", "templates.json"), encoding="utf-8"))
KIT = os.path.join(TRABAJO, "kit")
if not os.path.isdir(KIT):
    sys.exit("ERROR: falta el kit. Ejecuta primero generar_kit.py.")

draft = leer_json(os.path.join(ORIG, "draft_content.json"))
M = draft["materials"]
for k in ("videos", "audios", "texts", "material_animations", "transitions", "video_effects", "audio_fades",
          "speeds", "placeholder_infos", "canvases", "sound_channel_mappings", "material_colors", "vocal_separations", "beats"):
    M.setdefault(k, [])

LIENZO = PLAN.get("lienzo", "16:9")
W, H = (1920, 1080) if LIENZO == "16:9" else (1080, 1920)
TAG = "16x9" if LIENZO == "16:9" else "9x16"
FIN = float(PLAN["fin"])
if HASTA:
    FIN = min(FIN, HASTA)

tracks = []


def nueva_pista(tipo, flag=0):
    t = {"id": nid(), "type": tipo, "flag": flag, "attribute": 0, "name": "", "is_default_name": True, "segments": []}
    tracks.append(t)
    return t


def ref(kind, obj):
    o = copy.deepcopy(obj)
    o["id"] = nid()
    M.setdefault(kind, []).append(o)
    return o["id"]


def refs_estandar(tpl, extra=()):
    out = [ref(k, v) for k, v in T[tpl]["refs"].items() if k != "audio_fades"]
    return out + list(extra)


def kf(prop, pts):
    """pts: [(segundos desde el inicio del segmento, valor)]"""
    return {"id": nid(), "material_id": "", "property_type": prop, "keyframe_list": [
        {"id": nid(), "curveType": "Line", "time_offset": us(t), "left_control": {"x": 0.0, "y": 0.0},
         "right_control": {"x": 0.0, "y": 0.0}, "values": [float(v)], "string_value": "", "graphID": ""} for t, v in pts]}


def recortar(a, b):
    """Recorta un intervalo a [0, FIN]. None si queda fuera."""
    a, b = max(0.0, float(a)), min(float(b), FIN)
    return (a, b) if b - a >= 0.04 else None


# ---------------------------------------------------------------- recursos del alumno
REC = INV["recursos"]


def recurso(nombre):
    n = str(nombre).lower()
    for r in REC:
        if r["archivo"].lower() == n:
            return r
    base = os.path.splitext(n)[0]
    cand = [r for r in REC if os.path.splitext(r["archivo"].lower())[0] == base]
    if not cand:  # "01" -> "01_algo.png"
        cand = [r for r in REC if r["archivo"].lower().startswith(base)]
    if len(cand) == 1:
        return cand[0]
    if os.path.isfile(nombre):
        e = os.path.splitext(nombre)[1].lower()
        return {"archivo": os.path.basename(nombre), "ruta": nombre, "duracion": 0, "ancho": 0, "alto": 0, "meta_id": "",
                "tipo": "audio" if e in (".mp3", ".wav", ".m4a") else "video" if e in (".mp4", ".mov") else "imagen"}
    sys.exit("ERROR_RECURSO: '%s' %s" % (nombre, "es ambiguo: " + ", ".join(r["archivo"] for r in cand) if cand
                                       else "no está entre los recursos del proyecto"))


mats_media = {}


def material_media(r):
    if r["ruta"] in mats_media:
        return mats_media[r["ruta"]]
    tpl = "photo" if r["tipo"] == "imagen" else "video"
    m = copy.deepcopy(T[tpl]["mat"])
    m.update(id=nid(), path=r["ruta"], material_name=r["archivo"], width=r["ancho"] or W, height=r["alto"] or H,
             local_material_id=r.get("meta_id", ""), unique_id="")
    if tpl == "photo":
        m.update(type="photo", duration=10800000000)
    else:
        m.update(type="video", duration=us(r["duracion"]), has_audio=True, crop_ratio="free", crop_scale=1.0)
        m["crop"] = {"upper_left_x": 0.0, "upper_left_y": 0.0, "upper_right_x": 1.0, "upper_right_y": 0.0,
                     "lower_left_x": 0.0, "lower_left_y": 1.0, "lower_right_x": 1.0, "lower_right_y": 1.0}
    M["videos"].append(m)
    mats_media[r["ruta"]] = m["id"]
    return m["id"]


def escala_cubrir(r):
    """CapCut encaja (fit) a escala 1. Factor para que llene el lienzo sin bandas."""
    w, h = r.get("ancho") or W, r.get("alto") or H
    fit, cover = min(W / w, H / h), max(W / w, H / h)
    return cover / fit


# ---------------------------------------------------------------- movimiento
def movimiento(seg, mov, dur, base, intensidad):
    """Movimiento por keyframes (no necesita nada descargado en CapCut)."""
    i = float(intensidad)
    pts_s, pts_x, pts_y = None, None, None
    if mov == "zoom_in":
        pts_s = [(0, base), (dur, base * (1 + i))]
    elif mov == "zoom_out":
        pts_s = [(0, base * (1 + i)), (dur, base)]
    elif mov in ("pan_izq", "pan_der", "pan_arriba", "pan_abajo"):
        s = base * (1 + i + 0.02)
        pts_s = [(0, s), (dur, s)]
        d = i * 0.9  # desplazamiento normalizado (1 = medio lienzo)
        if mov == "pan_izq":
            pts_x = [(0, d), (dur, -d)]
        elif mov == "pan_der":
            pts_x = [(0, -d), (dur, d)]
        elif mov == "pan_arriba":
            pts_y = [(0, -d), (dur, d)]
        else:
            pts_y = [(0, d), (dur, -d)]
    elif mov == "golpe":  # zoom rápido de entrada y luego lento
        pts_s = [(0, base * (1 + i * 1.6)), (min(0.18, dur / 3), base * (1 + i * 0.3)), (dur, base * (1 + i * 0.5))]
    elif mov == "temblor":
        s = base * 1.06
        pts_s = [(0, s), (dur, s)]
        pts_x, pts_y, t, k = [], [], 0.0, 0
        amp = 0.012 + i * 0.06
        while t <= dur:
            pts_x.append((t, amp * (1 if k % 2 else -1) * (0.6 + 0.4 * ((k * 7) % 3) / 2)))
            pts_y.append((t, amp * (1 if (k // 2) % 2 else -1) * 0.7))
            t += 0.05
            k += 1
    elif mov in ("quieto", None, ""):
        pass
    else:
        aviso("movimiento desconocido '%s' (se deja quieto)" % mov)
    kfs = []
    if pts_s:
        seg["clip"]["scale"] = {"x": pts_s[0][1], "y": pts_s[0][1]}
        kfs.append(kf("KFTypeScaleX", pts_s))
    if pts_x:
        kfs.append(kf("KFTypePositionX", [(t, seg["clip"]["transform"]["x"] + v) for t, v in pts_x]))
    if pts_y:
        kfs.append(kf("KFTypePositionY", [(t, seg["clip"]["transform"]["y"] + v) for t, v in pts_y]))
    seg["common_keyframes"] = kfs


def animacion_catalogo(nombre, tipo_mat, dur):
    for clave in ("animacion_imagen", "animacion_texto"):
        x = CAT[clave].get(nombre)
        if x and x.get("material_type") == tipo_mat:
            an = copy.deepcopy(x)
            an["start"] = 0
            an["duration"] = dur if an.get("type") == "group" else min(an.get("duration") or 500000, 500000, dur)
            return ref("material_animations", {"id": "", "type": "sticker_animation", "animations": [an],
                                               "multi_language_current": "none"})
    aviso("animación '%s' no está descargada en su CapCut" % nombre)
    return None


def transicion(nombre, dur):
    x = CAT["transicion"].get(nombre)
    if not x:
        aviso("transición '%s' no está descargada en su CapCut (queda corte seco)" % nombre)
        return None
    t = copy.deepcopy(x)
    t["id"] = nid()
    t["duration"] = us(dur)
    M["transitions"].append(t)
    return t["id"]


# ---------------------------------------------------------------- escenas (pista principal)
principal = nueva_pista("video")
escenas = sorted(PLAN["escenas"], key=lambda e: float(e["ini"]))
for n, e in enumerate(escenas):
    rg = recortar(e["ini"], e["fin"])
    if not rg:
        continue
    a, b = rg
    dur = b - a
    r = recurso(e["media"])
    tpl = "photo" if r["tipo"] == "imagen" else "video"
    seg = copy.deepcopy(T[tpl]["seg"])
    extra = []
    sig = escenas[n + 1] if n + 1 < len(escenas) else None
    tr = e.get("transicion")
    if tr and sig and float(sig["ini"]) < FIN:
        td = min(float(e.get("dur_transicion", PLAN.get("dur_transicion", 0.4))), dur / 2,
                 (float(sig["fin"]) - float(sig["ini"])) / 2)
        tid = transicion(tr, td)
        if tid:
            extra.append(tid)
    anim = e.get("animacion")
    if anim:
        aid = animacion_catalogo(anim, "video", us(dur))
        if aid:
            extra.append(aid)
    src_in = float(e.get("desde", 0))
    if tpl == "video" and r["duracion"] and src_in + dur > r["duracion"] + 0.01:
        aviso("escena %d: el clip %s dura %.2fs y se pidieron %.2fs desde %.2f (se ralentiza para cubrir la escena)"
              % (n + 1, r["archivo"], r["duracion"], dur, src_in))
        dur_src = max(0.04, r["duracion"] - src_in)
    else:
        dur_src = dur
    seg.update(id=nid(), material_id=material_media(r), extra_material_refs=refs_estandar(tpl, extra),
               source_timerange={"start": us(src_in), "duration": us(dur_src)},
               target_timerange={"start": us(a), "duration": us(b) - us(a)},
               render_index=0, track_render_index=0, keyframe_refs=[], common_keyframes=[],
               volume=float(e.get("vol", 0.0 if tpl == "video" else 1.0)), last_nonzero_volume=1.0, visible=True)
    if dur_src != dur:
        seg["speed"] = dur_src / dur
    base = escala_cubrir(r) * float(e.get("zoom", 1.0)) if e.get("encuadre", "cubrir") == "cubrir" else float(e.get("zoom", 1.0))
    seg["clip"] = {"alpha": 1.0, "flip": {"horizontal": bool(e.get("espejo", False)), "vertical": False}, "rotation": 0.0,
                   "scale": {"x": base, "y": base}, "transform": {"x": float(e.get("x", 0)), "y": float(e.get("y", 0))}}
    seg["uniform_scale"] = {"on": True, "value": base}
    if not anim:
        movimiento(seg, e.get("mov", PLAN.get("mov_defecto", "zoom_in")), dur, base,
                   e.get("intensidad", PLAN.get("intensidad_defecto", 0.08)))
    principal["segments"].append(seg)

# huecos en la pista principal
fin_ant = 0.0
for s in principal["segments"]:
    ini = s["target_timerange"]["start"] / S
    if ini - fin_ant > 0.05:
        aviso("hueco negro en la pista principal de %.2f a %.2f" % (fin_ant, ini))
    fin_ant = ini + s["target_timerange"]["duration"] / S
if FIN - fin_ant > 0.05:
    aviso("la última escena termina en %.2f y el vídeo en %.2f (negro al final)" % (fin_ant, FIN))


# ---------------------------------------------------------------- overlays (viñeta, flash, negro)
def overlay_png(pista, ri, nombre_png, a, b, alpha):
    ruta = os.path.join(KIT, "overlays", nombre_png + ".png")
    r = {"archivo": os.path.basename(ruta), "ruta": ruta, "tipo": "imagen", "ancho": W // 2, "alto": H // 2, "meta_id": ""}
    seg = copy.deepcopy(T["photo"]["seg"])
    seg.update(id=nid(), material_id=material_media(r), extra_material_refs=refs_estandar("photo"),
               source_timerange={"start": 0, "duration": us(b) - us(a)},
               target_timerange={"start": us(a), "duration": us(b) - us(a)},
               render_index=ri, track_render_index=ri, keyframe_refs=[], common_keyframes=[], volume=1.0, visible=True)
    s = escala_cubrir(r) * 1.01
    seg["clip"] = {"alpha": float(alpha), "flip": {"horizontal": False, "vertical": False}, "rotation": 0.0,
                   "scale": {"x": s, "y": s}, "transform": {"x": 0.0, "y": 0.0}}
    seg["uniform_scale"] = {"on": True, "value": s}
    pista["segments"].append(seg)


ov = PLAN.get("overlays", [])
pistas_ov = []
for o in sorted(ov, key=lambda o: float(o.get("ini", 0))):
    tipo = o["tipo"]
    a = float(o.get("ini", 0))
    if tipo == "flash":
        b = a + float(o.get("dur", 0.12))
    else:
        b = float(o.get("fin", FIN))
    rg = recortar(a, b)
    if not rg:
        continue
    lane = next((p for p in pistas_ov if p["segments"][-1]["target_timerange"]["start"]
                 + p["segments"][-1]["target_timerange"]["duration"] <= us(rg[0])), None)
    if lane is None:
        lane = nueva_pista("video", flag=2)
        pistas_ov.append(lane)
    ri = 1 + pistas_ov.index(lane)
    png = {"vineta": "vineta_", "flash": "flash_", "negro": "negro_"}.get(tipo)
    if not png:
        aviso("overlay desconocido '%s'" % tipo)
        continue
    overlay_png(lane, ri, png + TAG, rg[0], rg[1], o.get("fuerza", 0.85 if tipo == "flash" else 1.0))

# ---------------------------------------------------------------- efectos de CapCut (solo si están descargados)
pistas_fx = []
for n, f in enumerate(PLAN.get("efectos", [])):
    rg = recortar(f["ini"], f.get("fin", FIN))
    x = CAT["efecto"].get(f["nombre"])
    if not rg:
        continue
    if not x:
        aviso("efecto '%s' no está descargado en su CapCut (omitido)" % f["nombre"])
        continue
    m = copy.deepcopy(x)
    m.update(id=nid(), apply_target_type=2)
    M["video_effects"].append(m)
    lane = next((p for p in pistas_fx if p["segments"][-1]["target_timerange"]["start"]
                 + p["segments"][-1]["target_timerange"]["duration"] <= us(rg[0])), None)
    if lane is None:
        lane = nueva_pista("effect")
        pistas_fx.append(lane)
    seg = copy.deepcopy(T["effect"]["seg"])
    seg.update(id=nid(), material_id=m["id"], extra_material_refs=[],
               target_timerange={"start": us(rg[0]), "duration": us(rg[1]) - us(rg[0])},
               render_index=11000 + n, track_render_index=1 + pistas_fx.index(lane), keyframe_refs=[], common_keyframes=[])
    lane["segments"].append(seg)

# ---------------------------------------------------------------- textos
FUENTES_KIT = {"anton": "Anton-Regular.ttf", "montserrat": "Montserrat-Bold.ttf", "cormorant": "CormorantGaramond.ttf"}


def fuente(nombre):
    n = (nombre or "anton").lower()
    for k, f in FUENTES_KIT.items():
        if n.startswith(k):
            return {"path": os.path.join(KIT, "fuentes", f).replace("\\", "/"), "resource_id": "", "title": os.path.splitext(f)[0]}
    for k, v in CAT["fuente"].items():
        if k.lower().startswith(n):
            return {"path": v["path"], "resource_id": v.get("resource_id", ""), "title": k}
    aviso("fuente '%s' no disponible; uso Anton" % nombre)
    return fuente("anton")


def rgb(hexa):
    h = hexa.lstrip("#")
    return [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]


EST = PLAN.get("estilo_texto", {})
textos = list(PLAN.get("textos", []))

# subtítulos generados desde palabras.json
SUB = PLAN.get("subtitulos")
if SUB and SUB.get("modo") in ("palabra", "grupo", "frase"):
    pal = json.load(open(os.path.join(CP, "palabras.json"), encoding="utf-8"))["palabras"]
    k = 1 if SUB["modo"] == "palabra" else int(SUB.get("palabras_por_pantalla", 3 if SUB["modo"] == "grupo" else 7))
    grupos, cur = [], []
    for p in pal:
        cur.append(p)
        corta = p["w"][-1:] in ".,;:!?…"
        if len(cur) >= k or corta:
            grupos.append(cur)
            cur = []
    if cur:
        grupos.append(cur)
    for i, g in enumerate(grupos):
        fin_g = grupos[i + 1][0]["ini"] if i + 1 < len(grupos) else g[-1]["fin"] + 0.3
        fin_g = min(fin_g, g[-1]["fin"] + 0.6)
        txt = " ".join(x["w"] for x in g)
        if SUB.get("mayusculas", True):
            txt = txt.upper()
        if SUB.get("sin_puntuacion", True):
            txt = txt.rstrip(".,;:")
        textos.append(dict(SUB, texto=txt, ini=g[0]["ini"], fin=fin_g, _sub=True))

pistas_txt = {}
for n, tx in enumerate(sorted(textos, key=lambda t: float(t["ini"]))):
    rg = recortar(tx["ini"], tx["fin"])
    if not rg:
        continue
    a, b = rg
    st = dict(EST, **{k: v for k, v in tx.items() if not k.startswith("_")})
    texto = st["texto"]
    f = fuente(st.get("fuente"))
    size = float(st.get("tam", 12))
    color = rgb(st.get("acento_color", "#F9B947") if st.get("acento") else st.get("color", "#FFFFFF"))
    style = {"fill": {"alpha": 1.0, "content": {"render_type": "solid", "solid": {"alpha": 1.0, "color": color}}},
             "font": {"id": f["resource_id"], "path": f["path"]}, "size": size, "range": [0, len(texto)],
             "useLetterColor": True}
    borde = st.get("borde")
    if borde:
        style["strokes"] = [{"content": {"render_type": "solid", "solid": {"alpha": 1.0, "color": rgb(borde)}},
                             "width": float(st.get("grosor_borde", 0.1)), "mode": 0}]
    if st.get("sombra", True):
        style["shadows"] = [{"alpha": 0.8, "angle": -45.0, "content": {"render_type": "solid", "solid": {"alpha": 1.0, "color": [0, 0, 0]}},
                             "diffuse": 0.08, "distance": 6.0, "feather": 0.2}]
    m = copy.deepcopy(T["text"]["mat"])
    m.update(id=nid(), content=json.dumps({"styles": [style], "text": texto}, ensure_ascii=False),
             font_path=f["path"], font_resource_id=f["resource_id"], font_id="", font_name="", font_title="none",
             font_size=size, text_size=30, text_color="#%02x%02x%02x" % tuple(int(c * 255) for c in color),
             border_color=(borde or "#000000") + "ff", border_width=float(st.get("grosor_borde", 0.1)) if borde else 0.0,
             border_alpha=1.0, has_shadow=bool(st.get("sombra", True)), shadow_alpha=0.8, shadow_distance=6.0,
             alignment=1, line_max_width=float(st.get("ancho_max", 0.82)), line_spacing=0.02, bold_width=0.0,
             letter_spacing=0.0, typesetting=0, words={"start_time": [], "end_time": [], "text": []},
             current_words={"start_time": [], "end_time": [], "text": []}, recognize_task_id="", add_type=0,
             recognize_type=0, fixed_width=-1.0, fixed_height=-1.0)
    m["fonts"] = [{"id": nid(), "resource_id": f["resource_id"], "third_resource_id": "", "category_id": "preset",
                   "category_name": "Predefinidos", "source_platform": 1 if f["resource_id"] else 0, "path": f["path"],
                   "effect_id": f["resource_id"], "title": f["title"], "team_id": "", "file_uri": "", "request_id": ""}]
    M["texts"].append(m)
    extra = []
    anim = st.get("anim", "pop")
    seg = copy.deepcopy(T["text"]["seg"])
    seg.update(id=nid(), material_id=m["id"], source_timerange=None,
               target_timerange={"start": us(a), "duration": us(b) - us(a)}, keyframe_refs=[], common_keyframes=[])
    seg["clip"] = {"scale": {"x": 1.0, "y": 1.0}, "rotation": 0.0, "transform": {"x": float(st.get("x", 0)), "y": float(st.get("y", 0))},
                   "flip": {"vertical": False, "horizontal": False}, "alpha": 1.0}
    seg["uniform_scale"] = {"on": True, "value": 1.0}
    if anim == "pop":
        seg["common_keyframes"] = [kf("KFTypeScaleX", [(0.0, 0.55), (0.07, 1.15), (0.14, 1.0)])]
    elif anim == "subir":
        y0 = float(st.get("y", 0))
        seg["common_keyframes"] = [kf("KFTypePositionY", [(0.0, y0 - 0.06), (0.18, y0)])]
    elif anim and anim not in ("ninguna", "none"):
        aid = animacion_catalogo(anim, "sticker", us(b - a))
        if aid:
            extra.append(aid)
    seg["extra_material_refs"] = extra
    capa = "sub" if tx.get("_sub") else st.get("capa", "titulos")
    if capa not in pistas_txt:
        pistas_txt[capa] = nueva_pista("text")
    p = pistas_txt[capa]
    if p["segments"]:
        u = p["segments"][-1]["target_timerange"]
        if u["start"] + u["duration"] > us(a):  # solape en la misma capa: recorta el anterior
            u["duration"] = max(us(0.1), us(a) - u["start"])
    seg["render_index"] = 14000 + n
    seg["track_render_index"] = 10 + list(pistas_txt).index(capa)
    p["segments"].append(seg)
    # aviso de tamaño aproximado (16:9: ~ 0.0042 de ancho por carácter y punto de tamaño)
    k_ancho = 0.0042 if LIENZO == "16:9" else 0.0075
    larga = max(len(l) for l in texto.split("\n"))
    ancho = larga * size * k_ancho
    if ancho > 1.9 or abs(float(st.get("x", 0))) + ancho / 2 > 1.0:
        aviso("texto '%s' puede salirse del cuadro (ancho estimado %.2f del lienzo); revísalo" % (texto.replace("\n", " "), ancho / 2))


# ---------------------------------------------------------------- stickers de CapCut (solo los del catálogo)
pista_st = None
for n, sk in enumerate(PLAN.get("stickers", [])):
    rg = recortar(sk["ini"], sk["fin"])
    x = CAT.get("sticker", {}).get(sk["nombre"])
    if not rg:
        continue
    if not x:
        aviso("sticker '%s' no está en su CapCut (omitido)" % sk["nombre"])
        continue
    m = copy.deepcopy(x["material"])
    m["id"] = nid()
    M.setdefault("stickers", []).append(m)
    if pista_st is None:
        pista_st = nueva_pista("sticker")
    seg = copy.deepcopy(x["seg"])
    esc = float(sk.get("escala", 1.0))
    seg.update(id=nid(), material_id=m["id"], extra_material_refs=[], keyframe_refs=[], common_keyframes=[],
               target_timerange={"start": us(rg[0]), "duration": us(rg[1]) - us(rg[0])},
               render_index=15000 + n, track_render_index=20)
    seg["clip"]["scale"] = {"x": esc, "y": esc}
    seg["clip"]["transform"] = {"x": float(sk.get("x", 0)), "y": float(sk.get("y", 0))}
    seg["uniform_scale"] = {"on": True, "value": esc}
    pista_st["segments"].append(seg)

# ---------------------------------------------------------------- audio
def material_audio(ruta, nombre, dur_s, base=None):
    m = copy.deepcopy(base or T["audio"]["mat"])
    m.update(id=nid(), path=ruta, name=nombre, type="extract_music" if not base else m.get("type", "sound"),
             duration=us(dur_s) if dur_s else m.get("duration", 0))
    if not base:
        m.update(effect_id="", app_id=0, category_id="", category_name="local", music_id=nid().lower(), check_flag=1)
    M["audios"].append(m)
    return m["id"]


def seg_audio(pista, mid, ini, dur, desde=0.0, vol=1.0, fi=0.0, fo=0.0):
    rg = recortar(ini, ini + dur)
    if not rg:
        return
    dur = rg[1] - rg[0]
    seg = copy.deepcopy(T["audio"]["seg"])
    extra = []
    if fi or fo:
        fz = copy.deepcopy(T["audio"]["refs"]["audio_fades"])
        fz.update(id=nid(), fade_in_duration=us(min(fi, dur / 2)), fade_out_duration=us(min(fo, dur / 2)))
        M["audio_fades"].append(fz)
        extra.append(fz["id"])
    seg.update(id=nid(), material_id=mid, extra_material_refs=refs_estandar("audio", extra),
               source_timerange={"start": us(desde), "duration": us(dur)},
               target_timerange={"start": us(rg[0]), "duration": us(dur)},
               volume=float(vol), last_nonzero_volume=1.0, keyframe_refs=[], common_keyframes=[])
    pista["segments"].append(seg)


def dur_wav(ruta):
    import wave
    try:
        with wave.open(ruta) as w:
            return w.getnframes() / w.getframerate()
    except Exception:
        return 0


AU = PLAN.get("audio", {})
v = AU.get("voz")
if v:
    r = recurso(v["archivo"])
    pv = nueva_pista("audio")
    seg_audio(pv, material_audio(r["ruta"], r["archivo"], r["duracion"]), float(v.get("ini", 0)), r["duracion"],
              vol=v.get("vol", 1.0))

for mu in AU.get("musica", []):
    r = recurso(mu["archivo"])
    pm = nueva_pista("audio")
    mid = material_audio(r["ruta"], r["archivo"], r["duracion"])
    a, b = float(mu.get("ini", 0)), float(mu.get("fin", FIN))
    desde = float(mu.get("desde", 0))
    t = a
    while t < b - 0.05 and t < FIN:  # se repite si la canción es más corta
        largo = min(b - t, max(0.1, r["duracion"] - desde))
        ultimo = t + largo >= b - 0.05
        seg_audio(pm, mid, t, largo, desde, mu.get("vol", 0.15), fi=mu.get("fade_in", 0.8) if t == a else 0.3,
                  fo=mu.get("fade_out", 2.0) if ultimo else 0.3)
        t += largo
        desde = 0.0

sonidos = {}


def sonido(nombre):
    if nombre in sonidos:
        return sonidos[nombre]
    ruta_kit = os.path.join(KIT, "sonidos", nombre + ".wav")
    if os.path.isfile(ruta_kit):
        d = dur_wav(ruta_kit)
        sonidos[nombre] = (material_audio(ruta_kit, nombre + ".wav", d), d)
    elif nombre in CAT["sonido"]:
        x = CAT["sonido"][nombre]
        sonidos[nombre] = (material_audio(x["path"], x["name"], 0, base=x), x["duration"] / S)
    else:
        r = recurso(nombre)
        sonidos[nombre] = (material_audio(r["ruta"], r["archivo"], r["duracion"] or dur_wav(r["ruta"])),
                           r["duracion"] or dur_wav(r["ruta"]))
    return sonidos[nombre]


pistas_sfx, fin_carril = [], []
for c in sorted(AU.get("sfx", []), key=lambda c: float(c["t"])):
    t = float(c["t"])
    if t >= FIN:
        continue
    mid, d = sonido(c["sonido"])
    d = min(d, float(c.get("max", d)), FIN - t)
    carril = next((i for i, e in enumerate(fin_carril) if e <= t + 1e-6), None)
    if carril is None:
        pistas_sfx.append(nueva_pista("audio"))
        fin_carril.append(0.0)
        carril = len(fin_carril) - 1
    seg_audio(pistas_sfx[carril], mid, t, d, vol=c.get("vol", 0.4), fo=0.4 if c.get("max") else 0.0)
    fin_carril[carril] = t + d

# ---------------------------------------------------------------- escribir
tracks = [t for t in tracks if t["segments"]]
orden = {"video": 0, "effect": 1, "text": 2, "sticker": 2, "audio": 3}
tracks.sort(key=lambda t: (orden[t["type"]], t["flag"]))
draft["tracks"] = tracks
draft["duration"] = us(FIN)
draft["canvas_config"] = {"ratio": LIENZO, "width": W, "height": H, "background": None}

# validación básica
ids = {x["id"] for v in M.values() if isinstance(v, list) for x in v if isinstance(x, dict) and "id" in x}
for t in tracks:
    prev = -1
    for s in sorted(t["segments"], key=lambda s: s["target_timerange"]["start"]):
        assert s["material_id"] in ids, "material inexistente"
        for r_ in s["extra_material_refs"]:
            assert r_ in ids, "referencia inexistente"
        if s["target_timerange"]["start"] < prev - 1000:
            aviso("solape en una pista %s en %.2fs" % (t["type"], s["target_timerange"]["start"] / S))
        prev = s["target_timerange"]["start"] + s["target_timerange"]["duration"]
for m in M["videos"] + [x for x in M["audios"] if x.get("type") == "extract_music"]:
    if not os.path.isfile(m["path"]):
        aviso("archivo no encontrado: " + m["path"])

previa = backup_previo(NOMBRE, PDIR)
for p in [os.path.join(PDIR, "draft_content.json")] + timelines(PDIR):
    escribir_json(p, draft)
meta = leer_json(os.path.join(PDIR, "draft_meta_info.json"))
meta["tm_duration"] = us(FIN)
escribir_json(os.path.join(PDIR, "draft_meta_info.json"), meta)

print("ESCRITO:", NOMBRE, "| %s | %.2fs%s" % (LIENZO, FIN, "  (MUESTRA hasta %ss)" % HASTA if HASTA else ""))
print("PISTAS:", [(t["type"], len(t["segments"])) for t in tracks])
print("COPIA DEL ESTADO ANTERIOR:", previa)
if AVISOS:
    print("\nAVISOS (%d):" % len(AVISOS))
    for x in dict.fromkeys(AVISOS):
        print("  -", x)
else:
    print("Sin avisos.")
