"""Kit propio (no depende de la librería de CapCut). Uso:  python generar_kit.py
Genera una vez, en Documents/edicion-capcut/kit/:
  sonidos/  whoosh, whoosh_suave, swish, impacto, golpe_grave, clic, pop, ding, riser, glitch, tic, papel (WAV 44.1 kHz)
  overlays/ vineta_16x9.png, vineta_9x16.png, flash_16x9.png, flash_9x16.png, negro_16x9.png, negro_9x16.png
  fuentes/  copia de las fuentes de la skill (rutas estables para CapCut)
Solo biblioteca estándar (wave, zlib, struct, math, random)."""
import math, os, random, shutil, struct, wave, zlib
from capcut_comun import TRABAJO, SKILL

SR = 44100
KIT = os.path.join(TRABAJO, "kit")
random.seed(7)


# ---------------- audio ----------------
def guardar_wav(nombre, muestras):
    pico = max(1e-9, max(abs(x) for x in muestras))
    g = 0.89 / pico
    os.makedirs(os.path.join(KIT, "sonidos"), exist_ok=True)
    with wave.open(os.path.join(KIT, "sonidos", nombre + ".wav"), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(b"".join(struct.pack("<h", int(max(-1, min(1, x * g)) * 32767)) for x in muestras))


def ruido(n):
    return [random.uniform(-1, 1) for _ in range(n)]


def pasabajos_var(x, cortes):
    """filtro de un polo con frecuencia de corte variable (lista por muestra)"""
    y, prev = [], 0.0
    for v, fc in zip(x, cortes):
        a = 1 - math.exp(-2 * math.pi * fc / SR)
        prev += a * (v - prev)
        y.append(prev)
    return y


def pasaaltos(x, fc):
    a = math.exp(-2 * math.pi * fc / SR)
    y, px, py = [], 0.0, 0.0
    for v in x:
        py = a * (py + v - px)
        px = v
        y.append(py)
    return y


def env(n, ataque, caida, forma=2.0):
    out = []
    for i in range(n):
        t = i / n
        out.append((t / ataque) ** forma if t < ataque else max(0.0, 1 - (t - ataque) / max(1e-6, caida)) ** forma)
    return out


def whoosh(dur=0.7, f0=300, f1=4500, suave=False):
    n = int(SR * dur)
    cortes = [f0 + (f1 - f0) * math.sin(math.pi * i / n) ** 2 for i in range(n)]
    x = pasabajos_var(pasabajos_var(ruido(n), cortes), cortes)
    e = env(n, 0.55, 0.45, 1.6 if suave else 2.4)
    return [a * b for a, b in zip(x, e)]


def impacto(dur=1.6, grave=False):
    n = int(SR * dur)
    out = []
    ph = 0.0
    for i in range(n):
        t = i / SR
        f = (55 if grave else 70) * (1 + 1.8 * math.exp(-t * 18))
        ph += 2 * math.pi * f / SR
        out.append(math.sin(ph) * math.exp(-t * (3.2 if grave else 4.5)))
    cr = pasabajos_var(ruido(n), [2500 * math.exp(-i / SR * 30) + 120 for i in range(n)])
    return [a + 0.6 * b * math.exp(-i / SR * 14) for i, (a, b) in enumerate(zip(out, cr))]


def clic(dur=0.06):
    n = int(SR * dur)
    x = pasaaltos(ruido(n), 2000)
    return [v * math.exp(-i / SR * 120) for i, v in enumerate(x)]


def pop(dur=0.18):
    n = int(SR * dur)
    out, ph = [], 0.0
    for i in range(n):
        t = i / SR
        ph += 2 * math.pi * (900 * math.exp(-t * 30) + 250) / SR
        out.append(math.sin(ph) * math.exp(-t * 28))
    return out


def ding(dur=1.4, f=1318.5):
    n = int(SR * dur)
    return [(math.sin(2 * math.pi * f * i / SR) + 0.4 * math.sin(2 * math.pi * f * 2.76 * i / SR) * math.exp(-i / SR * 6))
            * math.exp(-i / SR * 3.5) * min(1, i / 60) for i in range(n)]


def riser(dur=3.0):
    n = int(SR * dur)
    cortes = [200 + 7000 * (i / n) ** 2.2 for i in range(n)]
    x = pasabajos_var(ruido(n), cortes)
    out, ph = [], 0.0
    for i in range(n):
        t = i / n
        ph += 2 * math.pi * (110 + 660 * t ** 2) / SR
        out.append((0.8 * x[i] + 0.35 * math.sin(ph)) * t ** 1.8 * (1 if t < 0.97 else (1 - t) / 0.03))
    return out


def glitch(dur=0.35):
    n = int(SR * dur)
    out, i = [], 0
    while i < n:
        k = random.randint(200, 1400)
        f = random.choice([180, 440, 1200, 2400, 0])
        for j in range(min(k, n - i)):
            out.append((math.copysign(1, math.sin(2 * math.pi * f * j / SR)) if f else random.uniform(-1, 1)) * 0.7)
        i += k
    return out


def tic(dur=0.04):
    n = int(SR * dur)
    return [math.sin(2 * math.pi * 3000 * i / SR) * math.exp(-i / SR * 180) for i in range(n)]


def papel(dur=0.45):
    n = int(SR * dur)
    x = pasaaltos(ruido(n), 1500)
    e = [abs(math.sin(math.pi * i / n)) * (0.5 + 0.5 * random.random()) for i in range(n)]
    return [a * b for a, b in zip(x, pasabajos_var(e, [60] * n))]


# ---------------- PNG ----------------
def guardar_png(nombre, w, h, pixel):
    """pixel(x, y) -> (r, g, b, a)"""
    filas = bytearray()
    for y in range(h):
        filas.append(0)
        for x in range(w):
            filas.extend(pixel(x, y))

    def chunk(t, d):
        c = struct.pack(">I", len(d)) + t + d
        return c + struct.pack(">I", zlib.crc32(t + d) & 0xffffffff)
    png = b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 6, 0, 0, 0)) + \
        chunk(b"IDAT", zlib.compress(bytes(filas), 9)) + chunk(b"IEND", b"")
    os.makedirs(os.path.join(KIT, "overlays"), exist_ok=True)
    open(os.path.join(KIT, "overlays", nombre + ".png"), "wb").write(png)


def vineta(w, h):
    cx, cy = w / 2, h / 2
    rmax = math.hypot(cx, cy)

    def px(x, y):
        r = math.hypot((x - cx) / cx, (y - cy) / cy) / math.sqrt(2)
        a = max(0.0, (r - 0.45) / 0.55) ** 1.7
        return (0, 0, 0, int(min(1, a) * 235))
    return px


def main():
    sonidos = {
        "whoosh": whoosh(), "whoosh_suave": whoosh(1.0, 200, 2500, True), "swish": whoosh(0.35, 800, 7000),
        "impacto": impacto(), "golpe_grave": impacto(2.4, True), "clic": clic(), "pop": pop(), "ding": ding(),
        "riser": riser(), "glitch": glitch(), "tic": tic(), "papel": papel(),
    }
    for k, v in sonidos.items():
        guardar_wav(k, v)
    # overlays a resolución reducida (CapCut los escala al lienzo)
    for tag, (w, h) in {"16x9": (960, 540), "9x16": (540, 960)}.items():
        guardar_png("vineta_" + tag, w, h, vineta(w, h))
        guardar_png("flash_" + tag, w // 8, h // 8, lambda x, y: (255, 255, 255, 255))
        guardar_png("negro_" + tag, w // 8, h // 8, lambda x, y: (0, 0, 0, 255))
    dst = os.path.join(KIT, "fuentes")
    os.makedirs(dst, exist_ok=True)
    src = os.path.join(SKILL, "assets", "fuentes")
    for f in os.listdir(src):
        shutil.copy2(os.path.join(src, f), os.path.join(dst, f))
    print("KIT listo en", KIT)
    print("sonidos:", ", ".join(sorted(sonidos)))
    print("overlays: vineta_*, flash_*, negro_*  | fuentes:", ", ".join(sorted(os.listdir(dst))))


if __name__ == "__main__":
    main()
