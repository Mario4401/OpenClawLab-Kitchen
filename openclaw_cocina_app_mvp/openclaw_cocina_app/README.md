# OpenClaw Cocina App - MVP local

Primera app sencilla para tablet de cocina.

## Estructura

- `backend/`: API local con FastAPI + SQLite.
- `frontend/`: web sencilla para abrir desde la tablet o desde Linux.

## Instalación en Linux Mint

```bash
cd openclaw_cocina_app/backend
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --host 0.0.0.0 --port 8000
```

La API quedará activa en:

```text
http://IP_DE_TU_LINUX:8000
```

Para saber la IP:

```bash
hostname -I
```

## Abrir la interfaz

En Linux, abre:

```text
openclaw_cocina_app/frontend/index.html
```

En la tablet, cambia la API desde la consola del navegador o deja configurado:

```javascript
localStorage.setItem("OPENCLAW_COCINA_API", "http://IP_DE_TU_LINUX:8000")
```

Después recarga la página.

## Probar API

```bash
curl http://localhost:8000/health
```

## Base de datos

Se crea sola en:

```text
backend/cocina.sqlite
```
