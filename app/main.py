# app/main.py
from fastapi import FastAPI
from app.clients import clients_router

app = FastAPI(
    title="Supabase FastAPI API",
    description="API de test pour créer des clients avec Supabase",
    version="1.0.0"
)

# --- Ajouter le router ---
app.include_router(clients_router)

# --- Endpoint test simple ---
@app.get("/")
def read_root():
    return {"message": "API fonctionne !"}
