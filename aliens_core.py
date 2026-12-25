"""Núcleo puro del bot Aliens Eye: validación y formateo. Sin red.
Solo búsqueda por nombre de usuario; nada de reconocimiento facial."""
import re

IVAN_ID = 5229854859
_USUARIO = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{1,63}$")

def es_ivan(uid):
    return uid == IVAN_ID

def validar_usuario(texto):
    u = (texto or "").strip().lstrip("@")
    if not _USUARIO.match(u):
        return {"ok": False, "motivo": "Nombre inválido: solo letras, números, punto, guion y guion bajo, sin espacios."}
    return {"ok": True, "usuario": u}

def comando_scan(usuario):
    # Comando verificado en README oficial de arxhr007/Aliens_eye:
    # aliens_eye <username> --json-stdout --only-found (JSON en stdout)
    return ["aliens_eye", usuario, "--json-stdout", "--only-found", "--no-nsfw", "--plain"]

def extraer_cuentas(reporte):
    cuentas, vistos = [], set()
    for var in (reporte or {}).get("variations", []):
        for sitio, datos in (var.get("sites") or {}).items():
            estado = datos.get("status")
            url = datos.get("url") or ""
            if estado in ("Found", "Maybe") and url and url not in vistos:
                vistos.add(url)
                cuentas.append((sitio, url, estado))
    cuentas.sort(key=lambda c: (c[2] != "Found", c[0].lower()))
    return cuentas

def formatear_resultados(usuario, cuentas):
    if not cuentas:
        return f"👽 Aliens Eye: Sin cuentas públicas para @{usuario}."
    lineas = [f"👽 Aliens Eye — @{usuario}: {len(cuentas)} cuenta(s) pública(s)"]
    for sitio, url, estado in cuentas:
        marca = "✅" if estado == "Found" else "❓"
        lineas.append(f"{marca} {sitio}: {url}")
    lineas.append("✅ encontrado · ❓ posible (verifica a mano). Solo información pública.")
    return "\n".join(lineas)

def partir(texto, limite=4000):
    partes, actual = [], ""
    for linea in texto.split("\n"):
        if len(actual) + len(linea) + 1 > limite and actual:
            partes.append(actual); actual = linea
        else:
            actual = actual + "\n" + linea if actual else linea
    if actual:
        partes.append(actual)
    return partes
