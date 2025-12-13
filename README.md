# Proyecto IA - Normalización GPT

Opción elegida: A (normalización con GPT).

## Instalación
- Crear venv: `python -m venv venv`
- Activar (Windows): `venv\Scripts\activate`
- Instalar: `pip install -r requirements.txt`

## .env local
- Crear archivo `.env` con: `OPENAI_API_KEY=...`

## Ejecución
- `uvicorn main:app --reload`

## Endpoints
- `POST /api/normalize`
- `POST /api/process`

### Ejemplo body
{
  "text": "Juan Perez, nació 12/5/90, vive en Av. Siempre Viva 742"
}
