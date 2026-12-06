import os
import socket

from fastapi import FastAPI


app = FastAPI(title="Cloud Task Backend")


@app.get("/")
def root() -> dict[str, str]:
    return {
        "service": "backend",
        "message": "Backend works",
        "pod": os.getenv("HOSTNAME", socket.gethostname()),
    }


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}
