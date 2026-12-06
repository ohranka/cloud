import os

import httpx
from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import HTMLResponse, JSONResponse


app = FastAPI(title="Cloud Task Frontend")
BACKEND_URL = os.getenv("BACKEND_URL", "http://backend:8080")


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return """<!doctype html>
<html lang="ru">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Kubernetes application</title>
  <style>
    body { font-family: Arial, sans-serif; max-width: 720px; margin: 70px auto; padding: 20px; background: #f3f4f6; }
    main { padding: 36px; background: white; border-radius: 12px; box-shadow: 0 4px 18px #0002; }
    h1 { color: #2563eb; }
    code { padding: 3px 6px; background: #e5e7eb; border-radius: 4px; }
  </style>
</head>
<body>
  <main>
    <h1>Frontend works</h1>
    <p>Frontend написан на FastAPI и запущен в Kubernetes.</p>
    <p>Backend доступен через внутренний Service <code>backend</code>.</p>
    <p>Проверить backend можно по адресу <a href="/api">/api</a>.</p>
  </main>
</body>
</html>"""


@app.get("/api")
async def backend_proxy() -> JSONResponse:
    try:
        async with httpx.AsyncClient(timeout=5) as client:
            response = await client.get(f"{BACKEND_URL}/")
            response.raise_for_status()
            return JSONResponse(content=response.json())
    except (httpx.HTTPError, ValueError) as error:
        raise HTTPException(status_code=502, detail="Backend is unavailable") from error


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}
