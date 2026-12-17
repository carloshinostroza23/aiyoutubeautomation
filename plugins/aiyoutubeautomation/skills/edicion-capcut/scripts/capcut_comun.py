"""Utilidades compartidas: localizar proyectos de CapCut, detectar cifrado, CapCut abierto y copias de seguridad.
Solo biblioteca estándar de Python."""
import json, os, sys, shutil, subprocess, platform, time, uuid

try:
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
except Exception:
    pass

S = 1_000_000  # CapCut usa microsegundos
SKILL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TRABAJO = os.path.join(os.path.expanduser("~"), "Documents", "edicion-capcut")  # backups, kit, planes


def us(t):
    return int(round(float(t) * S))


def nid():
    u = str(uuid.uuid4()).upper()
    return u[:19] + u[19:].lower()


def raices_capcut():
    """Carpetas posibles donde CapCut guarda los proyectos (Windows y Mac)."""
    h = os.path.expanduser("~")
    cands = []
    la = os.environ.get("LOCALAPPDATA", os.path.join(h, "AppData", "Local"))
    cands.append(os.path.join(la, "CapCut", "User Data", "Projects", "com.lveditor.draft"))
    cands.append(os.path.join(h, "Movies", "CapCut", "User Data", "Projects", "com.lveditor.draft"))
    cands.append(os.path.join(h, "Library", "Containers", "com.lemon.lvoverseas", "Data", "Movies", "CapCut",
                              "User Data", "Projects", "com.lveditor.draft"))
    # carpeta personalizada (Ajustes > Ubicación del borrador)
    extra = os.environ.get("CAPCUT_DRAFTS")
    if extra:
        cands.insert(0, extra)
    return [c for c in cands if os.path.isdir(c)]


def cache_capcut(root):
    """root = .../User Data/Projects/com.lveditor.draft -> .../User Data/Cache"""
    return os.path.join(os.path.dirname(os.path.dirname(root)), "Cache")


def buscar_proyecto(nombre):
    raices = raices_capcut()
    if not raices:
        sys.exit("ERROR_SIN_CAPCUT: no encontré la carpeta de proyectos de CapCut. "
                 "Si la cambiaste en Ajustes, define CAPCUT_DRAFTS con esa ruta.")
    for r in raices:
        for d in os.listdir(r):
            if d.strip().lower() == nombre.strip().lower() and os.path.isfile(os.path.join(r, d, "draft_content.json")):
                return r, os.path.join(r, d)
    todos = sorted(d for r in raices for d in os.listdir(r) if os.path.isfile(os.path.join(r, d, "draft_content.json")))
    sys.exit("ERROR_NO_EXISTE: no hay un proyecto llamado '%s'. Proyectos encontrados: %s" % (nombre, ", ".join(todos)))


def leer_json(path):
    raw = open(path, "rb").read()
    try:
        return json.loads(raw.decode("utf-8-sig"))
    except Exception:
        sys.exit("ERROR_CIFRADO: %s no es JSON legible. Esta versión de CapCut cifra los proyectos y la skill "
                 "no puede editarlos escribiendo archivos." % path)


def escribir_json(path, obj, compacto=True):
    txt = json.dumps(obj, ensure_ascii=False, separators=(",", ":")) if compacto else json.dumps(obj, ensure_ascii=False, indent=1)
    tmp = path + ".tmp"
    open(tmp, "w", encoding="utf-8").write(txt)
    os.replace(tmp, path)


def capcut_abierto():
    try:
        if platform.system() == "Windows":
            out = subprocess.run(["tasklist"], capture_output=True, text=True).stdout.lower()
            return "capcut.exe" in out
        out = subprocess.run(["ps", "-ax"], capture_output=True, text=True).stdout.lower()
        return "/capcut" in out
    except Exception:
        return False


def exigir_capcut_cerrado():
    if os.environ.get("CAPCUT_DRAFTS") and os.environ.get("CAPCUT_PRUEBA"):  # pruebas sobre copias fuera de CapCut
        return
    if capcut_abierto():
        sys.exit("ERROR_CAPCUT_ABIERTO: cierra CapCut por completo (también desde la bandeja del sistema) y vuelve a intentarlo.")


def timelines(pdir):
    """Copias idénticas del draft que CapCut 9.x guarda en Timelines/<id>/draft_content.json"""
    out = []
    t = os.path.join(pdir, "Timelines")
    if os.path.isdir(t):
        for d in os.listdir(t):
            f = os.path.join(t, d, "draft_content.json")
            if os.path.isfile(f):
                out.append(f)
    return out


def carpeta_proyecto(nombre):
    """Documents/edicion-capcut/proyectos/<nombre>: original limpio, inventario, palabras, plan, copias previas."""
    return os.path.join(TRABAJO, "proyectos", nombre)


def backup_original(nombre, pdir):
    """Copia el proyecto la PRIMERA vez (base limpia). Si ya existe, no la pisa: siempre se construye desde ella."""
    dst = os.path.join(carpeta_proyecto(nombre), "original")
    if not os.path.isdir(dst):
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.copytree(pdir, dst, ignore=shutil.ignore_patterns("*.tmp"))
        return dst, True
    return dst, False


def backup_previo(nombre, pdir):
    """Copia del estado actual antes de sobrescribir (por si el alumno había retocado algo a mano)."""
    base = os.path.join(carpeta_proyecto(nombre), "antes_" + time.strftime("%Y%m%d_%H%M%S"))
    dst, n = base, 1
    while os.path.exists(dst):
        n += 1
        dst = "%s_%d" % (base, n)
    shutil.copytree(pdir, dst, ignore=shutil.ignore_patterns("*.tmp"))
    # conserva solo las 5 copias previas más recientes
    cp = carpeta_proyecto(nombre)
    previas = sorted(d for d in os.listdir(cp) if d.startswith("antes_"))
    for d in previas[:-5]:
        shutil.rmtree(os.path.join(cp, d), ignore_errors=True)
    return dst
