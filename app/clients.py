# app/clients.py
from fastapi import APIRouter
from pydantic import BaseModel, EmailStr
from supabase import create_client, Client as SupabaseClient
import os

# --- Supabase setup ---
SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_SERVICE_KEY = os.getenv("SUPABASE_SERVICE_KEY")

supabase: SupabaseClient = create_client(SUPABASE_URL, SUPABASE_SERVICE_KEY)

# --- FastAPI router ---
clients_router = APIRouter(
    prefix="/client",
    tags=["Clients"]
)

# --- Schemas ---
class ClientCreate(BaseModel):
    name: str
    email: EmailStr


# --- Endpoints ---
@clients_router.post("/")
def create_client_endpoint(client: ClientCreate):
    data = client.dict()
    try:
        response = supabase.table("client").insert(data).execute()
        if response.data:
            return {"message": "Client créé avec succès", "client": response.data}
        else:
            return {"error": "Impossible de créer le client", "details": response.error}
    except Exception as e:
        return {"error": "Erreur lors de l'insertion", "details": str(e)}


@clients_router.get("/")
def list_clients():
    try:
        response = supabase.table("client").select("*").execute()
        return {"clients": response.data}
    except Exception as e:
        return {"error": "Erreur lors de la récupération des clients", "details": str(e)}
