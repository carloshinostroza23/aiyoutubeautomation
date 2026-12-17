"""Paso 1 del motor. Uso:  python inventario.py "NOMBRE DEL PROYECTO"
- Comprueba que CapCut está cerrado y que el proyecto es JSON legible (no cifrado).
- Hace la copia ORIGINAL limpia (solo la primera vez) en Documents/edicion-capcut/proyectos/<nombre>/original.
- Lista los recursos importados (imágenes, vídeos, audios) con duración y tamaño.
- Detecta si ya hay subtítulos automáticos en la línea de tiempo.
- Cataloga lo que el CapCut del alumno YA tiene descargado (animaciones, transiciones, efectos, sonidos, fuentes).
- Comprueba qué herramientas hay para transcribir (faster-whisper / whisper / ffmpeg).
Escribe inventario.json y catalogo.json en la carpeta del proyecto e imprime un resumen."""
import json, os, sys, shutil, importlib.util
from capcut_comun import (buscar_proyecto, leer_json, exigir_capcut_cerrado, backup_original, carpeta_proyecto,
                          cache_capcut, S)

EXT_IMG = {".jpg", ".jpeg", ".png", ".webp", ".bmp", ".heic"}
EXT_VID = {".mp4", ".mov", ".mkv", ".avi", ".webm", ".m4v"}
EXT_AUD = {".mp3", ".wav", ".m4a", ".aac", ".ogg", ".flac"}


def tipo_por_ext(p):
    e = os.path.splitext(p)[1].lower()
    return "imagen" if e in EXT_IMG else "video" if e in EXT_VID else "audio" if e in EXT_AUD else "otro"


def recursos(meta, draft):
    out, vistos = [], set()
    for grupo in meta.get("draft_materials", []):
        for v in grupo.get("value", []):
            p = v.get("file_Path") or ""
            if not p or p in vistos:
                continue
            vistos.add(p)
            out.append({"archivo": os.path.basename(p), "ruta": p, "tipo": tipo_por_ext(p),
                        "duracion": round(v.get("duration", 0) / S, 3), "ancho": v.get("width", 0),
                        "alto": v.get("height", 0), "existe": os.path.isfile(p), "meta_id": v.get("id", "")})
    # lo que ya esté en la línea de tiempo pero no en el panel de medios
    for k in ("videos", "audios"):
        for m in draft["materials"].get(k, []):
            p = m.get("path") or ""
            if p and p not in vistos and os.path.isfile(p) and "Cache" not in p:
                vistos.add(p)
                out.append({"archivo": os.path.basename(p), "ruta": p, "tipo": tipo_por_ext(p),
                            "duracion": round(m.get("duration", 0) / S, 3), "ancho": m.get("width", 0),
                            "alto": m.get("height", 0), "existe": True, "meta_id": m.get("local_material_id", "")})
    out.sort(key=lambda r: (r["tipo"], r["archivo"].lower()))
    return out


def subtitulos(draft):
    ix = {m["id"]: m for m in draft["materials"].get("texts", [])}
    n = 0
    for t in draft["tracks"]:
        if t["type"] != "text":
            continue
        for s in t["segments"]:
            m = ix.get(s["material_id"])
            if m and (m.get("type") == "subtitle" or m.get("recognize_type") or (m.get("words") or {}).get("text")):
                n += 1
    return n


def catalogo(root):
    """Recursos con nombre que existen en disco, sacados de TODOS los proyectos del alumno."""
    cat = {"animacion_imagen": {}, "animacion_texto": {}, "transicion": {}, "efecto": {}, "sonido": {}, "fuente": {}, "sticker": {}}
    for d in os.listdir(root):
        f = os.path.join(root, d, "draft_content.json")
        if not os.path.isfile(f):
            continue
        try:
            j = json.loads(open(f, "rb").read().decode("utf-8-sig"))
        except Exception:
            continue
        M = j.get("materials", {})
        for a in M.get("material_animations", []):
            for x in a.get("animations", []):
                if not x.get("name") or not os.path.exists(x.get("path", "")):
                    continue
                if x.get("material_type") == "video" and x.get("type") in ("group", "in", "out"):
                    cat["animacion_imagen"].setdefault(x["name"], x)
                elif x.get("material_type") == "sticker" and x.get("type") in ("in", "out", "loop"):
                    cat["animacion_texto"].setdefault(x["name"], x)
        for x in M.get("transitions", []):
            if x.get("name") and os.path.exists(x.get("path", "")):
                cat["transicion"].setdefault(x["name"], x)
        for x in M.get("video_effects", []):
            if x.get("name") and os.path.exists(x.get("path", "")) and x.get("type") == "video_effect":
                cat["efecto"].setdefault(x["name"], x)
        for x in M.get("audios", []):
            if x.get("name") and os.path.exists(x.get("path", "")) and x.get("type") in ("sound", "music") \
                    and "Cache" in x.get("path", ""):
                cat["sonido"].setdefault(x["name"], x)
        segs = {sg.get("material_id"): sg for t in j.get("tracks", []) if t.get("type") == "sticker"
                for sg in t.get("segments", [])}
        for x in M.get("stickers", []):
            if x.get("name") and os.path.exists(x.get("path", "")) and x.get("id") in segs:
                cat["sticker"].setdefault(x["name"], {"material": x, "seg": segs[x["id"]]})
        for x in M.get("texts", []):
            fp = x.get("font_path", "")
            if fp and os.path.exists(fp):
                cat["fuente"].setdefault(os.path.splitext(os.path.basename(fp))[0],
                                         {"path": fp, "resource_id": x.get("font_resource_id", "")})
    return cat


def herramientas():
    h = {"faster_whisper": importlib.util.find_spec("faster_whisper") is not None,
         "whisper": importlib.util.find_spec("whisper") is not None,
         "ffmpeg": shutil.which("ffmpeg") is not None}
    h["puede_transcribir"] = h["faster_whisper"] or h["whisper"]
    return h


def main():
    if len(sys.argv) < 2:
        sys.exit('Uso: python inventario.py "NOMBRE DEL PROYECTO"')
    nombre = sys.argv[1]
    root, pdir = buscar_proyecto(nombre)
    exigir_capcut_cerrado()
    draft = leer_json(os.path.join(pdir, "draft_content.json"))
    meta = leer_json(os.path.join(pdir, "draft_meta_info.json"))
    orig, nueva = backup_original(nombre, pdir)
    # si el original ya existía, los recursos se leen del original (base limpia) + los nuevos del vivo
    if not nueva:
        meta_o = leer_json(os.path.join(orig, "draft_meta_info.json"))
        rs = {r["ruta"]: r for r in recursos(meta_o, leer_json(os.path.join(orig, "draft_content.json")))}
        for r in recursos(meta, draft):
            rs.setdefault(r["ruta"], r)
        rec = sorted(rs.values(), key=lambda r: (r["tipo"], r["archivo"].lower()))
    else:
        rec = recursos(meta, draft)
    cat = catalogo(root)
    inv = {"proyecto": nombre, "carpeta": pdir, "raiz": root, "cache": cache_capcut(root),
           "version_draft": draft.get("new_version"), "lienzo": draft.get("canvas_config"),
           "pistas_actuales": [(t["type"], len(t["segments"])) for t in draft["tracks"]],
           "subtitulos_automaticos": subtitulos(draft), "original_limpio": orig, "original_recien_creado": nueva,
           "recursos": rec, "herramientas": herramientas(),
           "catalogo_resumen": {k: sorted(v) for k, v in cat.items()}}
    cp = carpeta_proyecto(nombre)
    os.makedirs(cp, exist_ok=True)
    json.dump(inv, open(os.path.join(cp, "inventario.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    json.dump(cat, open(os.path.join(cp, "catalogo.json"), "w", encoding="utf-8"), ensure_ascii=False)

    print("PROYECTO:", nombre, "| draft", inv["version_draft"], "| lienzo", inv["lienzo"])
    print("ORIGINAL LIMPIO:", orig, "(nuevo)" if nueva else "(ya existía; se construye siempre desde aquí)")
    print("PISTAS ACTUALES:", inv["pistas_actuales"], "| subtítulos automáticos:", inv["subtitulos_automaticos"])
    for t in ("audio", "imagen", "video", "otro"):
        rr = [r for r in rec if r["tipo"] == t]
        if rr:
            print("\n%s (%d):" % (t.upper(), len(rr)))
            for r in rr:
                extra = "" if r["existe"] else "  <-- NO EXISTE EN DISCO"
                dim = " %dx%d" % (r["ancho"], r["alto"]) if r["ancho"] else ""
                dur = " %.2fs" % r["duracion"] if t in ("audio", "video") else ""
                print("  -", r["archivo"] + dur + dim + extra)
    print("\nHERRAMIENTAS:", inv["herramientas"])
    print("CATÁLOGO DE SU CAPCUT:", {k: len(v) for k, v in cat.items()})
    print("\nInventario completo:", os.path.join(cp, "inventario.json"))


if __name__ == "__main__":
    main()
