"""Cliente de prueba para el server de Whisper en vLLM (API OpenAI-compatible).

Uso:
    python test.py                 # usa un audio de ejemplo (lo descarga)
    python test.py ruta/audio.mp3  # transcribe tu propio archivo
"""
from openai import OpenAI
from dotenv import load_dotenv
import os
import sys
import urllib.request

load_dotenv()

AI_TEAM_SERVER = os.getenv("AI_TEAM_SERVER")
VLLM_MODEL = "whisper-large-v3-turbo"

# vLLM ignora la api_key pero el cliente de OpenAI exige una no vacía.
client = OpenAI(base_url=AI_TEAM_SERVER, api_key="EMPTY")


def get_audio_path() -> str:
    if len(sys.argv) > 1:
        return sys.argv[1]
    # Audio de ejemplo de la propia librería vLLM (voz en inglés).
    sample = "sample.mp3"
    if not os.path.exists(sample):
        url = "https://github.com/vllm-project/vllm/raw/main/vllm/assets/media/mary_had_lamb.ogg"
        print(f"Descargando audio de ejemplo -> {sample}")
        urllib.request.urlretrieve(url, sample)
    return sample


audio_path = get_audio_path()
print(f"Transcribiendo: {audio_path}\n")

with open(audio_path, "rb") as f:
    transcript = client.audio.transcriptions.create(
        model=VLLM_MODEL,
        file=f,
        # language="es",   # descomenta para forzar idioma; si no, autodetecta
        temperature=0.0,
    )

print("========== TRANSCRIPCIÓN ==========")
print(transcript.text)
print("===================================\n")
