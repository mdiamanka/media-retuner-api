"""Point d'entrée minimal pour l'API media-retuner-api."""
from fastapi import FastAPI

app = FastAPI(title="media-retuner-api", version="0.1.0")

@app.get("/")
def health_check():
    return {"status": "ok", "service": "media-retuner-api"}

@app.get("/presets")
def list_presets():
    return {
        "presets": [
            {"name": "432Hz", "ratio": round(432 / 440, 6)},
            {"name": "528Hz", "ratio": round(528 / 440, 6)},
        ]
    }
