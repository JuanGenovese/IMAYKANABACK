from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from src.api.productos import router as productos_router
from src.api.errors import setup_exception_handlers

app = FastAPI(
    title="IMAYKANA",
    description="IMAYKANA Backend API",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

setup_exception_handlers(app)

app.include_router(productos_router)

@app.get("/health")
async def health_check():
    return {"status": "ok"}
