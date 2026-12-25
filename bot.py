"""Bot de Telegram: Aliens Eye sin PC ni Termux. Solo Ivan.
Variable (Railway): TELEGRAM_TOKEN. Responde al instante; el escaneo
corre en hilo aparte como subproceso (sin shell) y no bloquea el bot."""
import json, os, subprocess, threading, time, urllib.request
from aliens_core import es_ivan, validar_usuario, comando_scan, extraer_cuentas, formatear_resultados, partir

TOKEN = os.environ["TELEGRAM_TOKEN"]
TG = "https://api.telegram.org/bot" + TOKEN

def tg(metodo, datos):
    req = urllib.request.Request(TG + "/" + metodo,
        data=json.dumps(datos).encode(), headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)

def enviar(chat, texto):
    for parte in partir(texto):
        tg("sendMessage", {"chat_id": chat, "text": parte, "disable_web_page_preview": True})

def buscar(chat, usuario):
    enviar(chat, f"👽 Buscando @{usuario} en 840+ plataformas… puede tardar unos minutos.")
    try:
        proc = subprocess.run(comando_scan(usuario), capture_output=True,
                              text=True, timeout=1800)
        linea = next((l for l in proc.stdout.splitlines() if l.strip().startswith("{")), "")
        if not linea:
            enviar(chat, "❌ Aliens Eye no devolvió resultados. " + proc.stderr[-300:])
            return
        cuentas = extraer_cuentas(json.loads(linea))
        enviar(chat, formatear_resultados(usuario, cuentas))
    except subprocess.TimeoutExpired:
        enviar(chat, "❌ La búsqueda tardó demasiado y se cortó. Intenta de nuevo.")
    except Exception as e:
        enviar(chat, "❌ Error: " + str(e)[:200])

def atender(chat, texto):
    partes = texto.split()
    if not partes or partes[0] not in ("/buscar", "/start", "/ayuda"):
        enviar(chat, "Uso: /buscar <usuario>\nEjemplo: /buscar rominayamile251")
        return
    if partes[0] in ("/start", "/ayuda"):
        enviar(chat, "👽 Aliens Eye sin PC. /buscar <usuario> busca cuentas públicas en 840+ plataformas.\nSolo con permiso o para tu propia huella digital.")
        return
    if len(partes) != 2:
        enviar(chat, "Uso: /buscar <usuario> (un solo nombre, sin espacios)")
        return
    v = validar_usuario(partes[1])
    if not v["ok"]:
        enviar(chat, "⛔ " + v["motivo"]); return
    threading.Thread(target=buscar, args=(chat, v["usuario"]), daemon=True).start()

def main():
    offset = 0
    while True:
        try:
            resp = tg("getUpdates", {"offset": offset, "timeout": 50})
            for up in resp.get("result", []):
                offset = up["update_id"] + 1
                msg = up.get("message") or {}
                if not es_ivan((msg.get("from") or {}).get("id")):
                    continue  # silencio para desconocidos
                threading.Thread(target=atender,
                    args=(msg["chat"]["id"], msg.get("text", "")), daemon=True).start()
        except Exception:
            time.sleep(5)

if __name__ == "__main__":
    main()
