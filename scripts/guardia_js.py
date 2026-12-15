"""Guardia de la portada: si un motor deja index.html con un error de JavaScript, lo repara o lo restaura.
Causa real (10-dic-2026): una edicion automatica cambio `s??""` por `s?="" ` y toda la web quedo en blanco
(la ruta de secciones nunca se ejecutaba). Se ejecuta antes de cada commit automatico."""
import re, subprocess, sys, tempfile, os
RUTA = "index.html"
ARREGLOS = [(r'\?=\s*""', '??""'), (r'\?=\s*\'\'', "??''")]

def scripts(html):
    return [m.group(1) for m in re.finditer(r'<script(?![^>]*\bsrc=)(?![^>]*ld\+json)[^>]*>(.*?)</script>', html, re.S)]

def valido(html):
    for js in scripts(html):
        with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False, encoding="utf-8") as f:
            f.write(js)
        r = subprocess.run(["node", "--check", f.name], capture_output=True, text=True)
        os.unlink(f.name)
        if r.returncode:
            print("JS invalido:", r.stderr.strip().splitlines()[:3])
            return False
    return True

def main():
    html = open(RUTA, encoding="utf-8").read()
    if valido(html):
        print("guardia_js: index.html correcto"); return 0
    for a, b in ARREGLOS:
        html = re.sub(a, b, html)
    if valido(html):
        open(RUTA, "w", encoding="utf-8").write(html)
        print("guardia_js: reparado automaticamente"); return 0
    subprocess.run(["git", "checkout", "HEAD", "--", RUTA])
    print("guardia_js: no se pudo reparar; restaurado desde el ultimo commit bueno")
    return 0

if __name__ == "__main__":
    sys.exit(main())
