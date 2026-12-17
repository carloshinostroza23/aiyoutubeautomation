"""Paso 2 del motor. Uso:  python transcribir.py "NOMBRE DEL PROYECTO" "archivo_de_voz.mp3" [--modelo medium] [--idioma es]
Saca los tiempos de cada palabra de la voz en off.
  Plan A: faster-whisper (o whisper de OpenAI) en el PC del alumno.
  Plan B: los «Subtítulos automáticos» que el alumno generó en CapCut (se leen del proyecto).
Escribe palabras.json ([{w, ini, fin}]) y frases.txt (una frase por línea con su tiempo) en la carpeta del proyecto.
Si no hay ni A ni B, sale con ERROR_SIN_TRANSCRIPCION para que la skill pida los subtítulos al alumno."""
import json, os, sys, subprocess, shutil, re
from capcut_comun import buscar_proyecto, leer_json, carpeta_proyecto, S


def args():
    a = sys.argv[1:]
    if len(a) < 2:
        sys.exit('Uso: python transcribir.py "PROYECTO" "voz.mp3" [--modelo medium] [--idioma es]')
    op = {"modelo": None, "idioma": "es"}
    for k in ("modelo", "idioma"):
        if "--" + k in a:
            i = a.index("--" + k)
            op[k] = a[i + 1]
            del a[i:i + 2]
    return a[0], a[1], op


def ruta_voz(nombre, archivo):
    if os.path.isfile(archivo):
        return archivo
    inv = json.load(open(os.path.join(carpeta_proyecto(nombre), "inventario.json"), encoding="utf-8"))
    for r in inv["recursos"]:
        if r["archivo"].lower() == os.path.basename(archivo).lower() or r["ruta"] == archivo:
            return r["ruta"]
    sys.exit("ERROR_NO_EXISTE: no encuentro el audio '%s' entre los recursos del proyecto." % archivo)


def audio_pcm(path):
    import numpy as np
    out = subprocess.run(["ffmpeg", "-v", "quiet", "-i", path, "-ac", "1", "-ar", "16000", "-f", "s16le", "-"],
                         capture_output=True).stdout
    return np.frombuffer(out, np.int16).astype("float32") / 32768.0


def plan_a(path, op):
    try:
        from faster_whisper import WhisperModel
    except ImportError:
        WhisperModel = None
    if WhisperModel:
        disp = ["cpu"]
        try:
            import ctranslate2
            if ctranslate2.get_cuda_device_count() > 0:
                disp = ["cuda", "cpu"]  # si falta cuBLAS/cuDNN cae a CPU
        except Exception:
            pass
        audio = audio_pcm(path) if shutil.which("ffmpeg") else path  # evita fallos de PyAV
        ultimo = None
        for dev in disp:
            modelo = op["modelo"] or ("large-v3" if dev == "cuda" else "medium")
            try:
                m = WhisperModel(modelo, device=dev, compute_type="float16" if dev == "cuda" else "int8")
                segs, _ = m.transcribe(audio, language=op["idioma"], word_timestamps=True, vad_filter=False)
                segs = list(segs)
                return [{"w": w.word.strip(), "ini": round(w.start, 3), "fin": round(w.end, 3)}
                        for s in segs for w in s.words], "faster-whisper %s (%s)" % (modelo, dev)
            except Exception as e:
                ultimo = e
        print("AVISO: faster-whisper falló (%s); pruebo otra vía" % ultimo, file=sys.stderr)
    try:
        import whisper
        modelo = op["modelo"] or "medium"
        m = whisper.load_model(modelo)
        r = m.transcribe(path, language=op["idioma"], word_timestamps=True)
        return [{"w": w["word"].strip(), "ini": round(w["start"], 3), "fin": round(w["end"], 3)}
                for s in r["segments"] for w in s.get("words", [])], "whisper " + modelo
    except ImportError:
        return None, None


def plan_b(nombre):
    """Subtítulos automáticos de CapCut: se leen del proyecto VIVO (el alumno los acaba de generar)."""
    _, pdir = buscar_proyecto(nombre)
    d = leer_json(os.path.join(pdir, "draft_content.json"))
    ix = {m["id"]: m for m in d["materials"].get("texts", [])}
    palabras = []
    for t in d["tracks"]:
        if t["type"] != "text":
            continue
        for s in t["segments"]:
            m = ix.get(s["material_id"])
            if not m:
                continue
            w = m.get("words") or {}
            a = s["target_timerange"]["start"] / S
            b = a + s["target_timerange"]["duration"] / S
            if w.get("text"):
                for tx, ws, we in zip(w["text"], w["start_time"], w["end_time"]):
                    if tx.strip():
                        # start_time/end_time vienen en ms relativos al segmento
                        palabras.append({"w": tx.strip(), "ini": round(a + ws / 1000, 3), "fin": round(a + we / 1000, 3)})
            elif m.get("type") == "subtitle" or m.get("recognize_type"):
                try:
                    txt = json.loads(m["content"])["text"]
                except Exception:
                    txt = m.get("content", "")
                toks = txt.split()
                if not toks:
                    continue
                paso = (b - a) / len(toks)  # reparto uniforme dentro de la frase
                for i, tx in enumerate(toks):
                    palabras.append({"w": tx, "ini": round(a + i * paso, 3), "fin": round(a + (i + 1) * paso, 3)})
    palabras.sort(key=lambda x: x["ini"])
    return palabras


def frases(palabras):
    out, cur = [], []
    for p in palabras:
        cur.append(p)
        if re.search(r"[.!?…]$", p["w"]) or len(cur) >= 18:
            out.append(cur)
            cur = []
    if cur:
        out.append(cur)
    return ["[%6.2f - %6.2f] %s" % (f[0]["ini"], f[-1]["fin"], " ".join(x["w"] for x in f)) for f in out]


def main():
    nombre, archivo, op = args()
    path = ruta_voz(nombre, archivo)
    pal, fuente = plan_a(path, op)
    if not pal:
        pal = plan_b(nombre)
        fuente = "subtítulos automáticos de CapCut"
    if not pal:
        sys.exit("ERROR_SIN_TRANSCRIPCION: no hay Whisper en este PC ni subtítulos automáticos en el proyecto. "
                 "Pide al alumno: abrir el proyecto en CapCut > Texto > Subtítulos automáticos > Generar, "
                 "y cerrar CapCut por completo.")
    cp = carpeta_proyecto(nombre)
    os.makedirs(cp, exist_ok=True)
    json.dump({"fuente": fuente, "audio": path, "palabras": pal},
              open(os.path.join(cp, "palabras.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    fr = frases(pal)
    open(os.path.join(cp, "frases.txt"), "w", encoding="utf-8").write("\n".join(fr))
    print("FUENTE:", fuente, "| palabras:", len(pal), "| fin de voz: %.2fs" % pal[-1]["fin"])
    print("\n".join(fr))


if __name__ == "__main__":
    main()
