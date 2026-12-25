import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from aliens_core import es_ivan, validar_usuario, comando_scan, extraer_cuentas, formatear_resultados, partir

def test_solo_ivan():
    assert es_ivan(5229854859) and not es_ivan(123) and not es_ivan(None)

def test_usuario_valido():
    assert validar_usuario("@rominayamile251") == {"ok": True, "usuario": "rominayamile251"}
    assert validar_usuario("ivan.tafoya_1")["ok"]

def test_usuario_inyeccion_rechazado():
    for malo in ["a b", "x;rm -rf", "$(id)", "../etc", "-l", "--tor", "", "a/b", "ñandú"]:
        assert not validar_usuario(malo)["ok"], malo

def test_comando_scan_sin_shell():
    cmd = comando_scan("rominayamile251")
    assert cmd[0] == "aliens_eye" and "rominayamile251" in cmd
    assert "--json-stdout" in cmd and "--only-found" in cmd and "--no-nsfw" in cmd

def test_extraer_cuentas():
    rep = {"variations": [{"sites": {
        "GitHub": {"status": "Found", "url": "https://github.com/x"},
        "Reddit": {"status": "Maybe", "url": "https://reddit.com/u/x"},
        "X": {"status": "NotFound", "url": "https://x.com/x"}}}]}
    cuentas = extraer_cuentas(rep)
    assert ("GitHub", "https://github.com/x", "Found") in cuentas
    assert all(c[2] != "NotFound" for c in cuentas)

def test_formatear_y_partir():
    cuentas = [("GitHub", "https://github.com/x", "Found")] * 100
    texto = formatear_resultados("x", cuentas)
    assert "x" in texto and "github.com/x" in texto
    partes = partir(texto, limite=500)
    assert len(partes) > 1 and all(len(p) <= 500 for p in partes)
    assert "Sin cuentas" in formatear_resultados("x", [])
