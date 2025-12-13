import os
import json
from typing import Any, Dict

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

SYSTEM_PROMPT = """
Sos un servicio que normaliza texto.

Reglas:
- Unificar fechas a formato YYYY-MM-DD.
  - Si solo hay mes y año, usar día "01".
  - Si solo hay año, usar "01-01".
- Separar nombre y apellido si aparecen juntos.
- Estandarizar direcciones en una sola línea.
- Si un dato no se puede inferir bien, poner null.

Devolvé SIEMPRE un JSON con esta estructura exacta:
{
  "first_name": "string or null",
  "last_name": "string or null",
  "address": "string or null",
  "birth_date": "YYYY-MM-DD or null",
  "join_date": "YYYY-MM-DD or null",
  "metadata": {
    "confidence": "high | medium | low",
    "notes": "string"
  }
}
No devuelvas nada fuera del JSON.
"""

def _client() -> OpenAI:
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise RuntimeError("OPENAI_API_KEY is not set (create a .env file locally).")
    return OpenAI(api_key=api_key)

async def normalize_text(raw_text: str) -> Dict[str, Any]:
    if not raw_text or not raw_text.strip():
        raise ValueError("Field 'text' cannot be empty.")

    client = _client()

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        response_format={"type": "json_object"},
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": raw_text},
        ],
        temperature=0,
    )

    content = response.choices[0].message.content
    try:
        return json.loads(content)
    except Exception:
        return {
            "first_name": None,
            "last_name": None,
            "address": None,
            "birth_date": None,
            "join_date": None,
            "metadata": {
                "confidence": "low",
                "notes": "Could not parse JSON returned by the model."
            },
        }
