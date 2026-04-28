import random
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from datetime import datetime
from typing import List

# Inicialización de la API con metadatos profesionales
app = FastAPI(
    title="SentinelLog API v1.1",
    description="Sistema de monitorización de eventos de seguridad para el SOC de aDvens",
    version="1.1.0"
)

# CONFIGURACIÓN DE CORS: El "puente" de seguridad entre Python y Angular
# Permitimos ambos dominios locales por compatibilidad del navegador
origins = [
    "http://localhost:4200",
    "http://127.0.0.1:4200",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# MODELO DE DATOS: Define la estructura estricta de un Log de Seguridad
class SecurityLog(BaseModel):
    id: int
    timestamp: datetime
    source_ip: str
    event_type: str
    severity: str

# SIMULACIÓN DE DATOS: Diccionarios para generar amenazas realistas
IPS = [
    "192.168.1.50", "45.33.21.112", "10.0.0.5", 
    "185.22.14.7", "8.8.8.8", "172.16.254.1"
]

EVENTS = [
    "Brute Force Attempt", 
    "SQL Injection detected", 
    "Port Scan", 
    "Successful Login", 
    "Unauthorized Access",
    "DDoS Source Detected"
]

SEVERITIES = ["low", "medium", "high", "critical"]

# ENDPOINTS
@app.get("/")
async def root():
    """Endpoint de salud del sistema"""
    return {
        "status": "online",
        "system": "SentinelLog Kernel",
        "version": "1.1"
    }

@app.get("/api/v1/logs", response_model=List[SecurityLog])
async def get_logs():
    """
    GENERADOR DE AMENAZAS: 
    Crea 10 eventos aleatorios cada vez que Angular solicita datos.
    Esto simula un flujo real de red en un entorno SOC.
    """
    dynamic_logs = []
    for i in range(1, 11):
        log = SecurityLog(
            id=i,
            timestamp=datetime.now(),
            source_ip=random.choice(IPS),
            event_type=random.choice(EVENTS),
            severity=random.choice(SEVERITIES)
        )
        dynamic_logs.append(log)
    
    return dynamic_logs