# Bot Aliens Eye para Ivan (sin PC ni Termux)

Le mandas `/buscar <usuario>` por Telegram y te regresa las cuentas
públicas encontradas en 840+ plataformas. Solo responde a Ivan.
Solo búsqueda por nombre de usuario; nada de reconocimiento facial.
Úsalo con permiso o para tu propia huella digital.

## Pasos desde tu teléfono

1. En GitHub crea un repo vacío llamado `aliens-eye-bot` y avísale a
   Dronker para que suba este código.
2. En Telegram abre @BotFather, manda `/newbot`, ponle nombre y guarda
   el token. Nunca lo pegues en el chat con Dronker.
3. En Railway crea un servicio nuevo desde ese repo (detecta el
   Dockerfile solo).
4. En Railway > Variables pon solo esta:
   - `TELEGRAM_TOKEN` = el token de BotFather
5. Despliega y en Telegram abre tu bot: `/buscar tu_usuario`.

## Notas

- El escaneo tarda unos minutos; el bot avisa al empezar y manda la
  lista en partes si es larga.
- ✅ = encontrado, ❓ = posible, verifica a mano.
- Comando usado (README oficial de arxhr007/Aliens_eye):
  `aliens_eye <usuario> --json-stdout --only-found --no-nsfw --plain`
