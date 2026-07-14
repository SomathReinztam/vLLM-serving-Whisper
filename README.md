# vLLM-serving-Whisper

Servicio de transcripción de audio (ASR) con [vLLM](https://docs.vllm.ai),
sirviendo **`neuralmagic/whisper-large-v3-turbo-FP8-Dynamic`** con la API
OpenAI-compatible en el **puerto 8003**.

Réplica del servicio de gemma (`vLLM-serving`, puerto 8002) pero para whisper.

## Endpoints

Una vez arriba (`http://10.8.0.11:8003`):

- `GET  /health` — healthcheck
- `GET  /v1/models` — modelos servidos
- `POST /v1/audio/transcriptions` — transcribe audio → texto (mismo idioma)
- `POST /v1/audio/translations` — traduce audio → texto en inglés

## Arrancar

```bash
cp .env.example .env   # y rellena HF_TOKEN
docker compose up -d --build
./wait-ready.sh        # espera a que cargue el modelo
```

## Probar

```bash
python test.py                 # descarga un audio de ejemplo y lo transcribe
python test.py ruta/audio.mp3  # transcribe tu propio archivo
```

O directo con curl:

```bash
curl http://10.8.0.11:8003/v1/audio/transcriptions \
  -H "Authorization: Bearer EMPTY" \
  -F model=whisper-large-v3-turbo \
  -F file=@audio.mp3
```

## Notas de configuración

- **GPU:** config "solo whisper por ahora" — usa la GPU 0 con
  `--gpu-memory-utilization 0.5`, asumiendo que gemma no corre a la vez.
  Para convivir con gemma (que reserva 0.93 de las GPUs 0 y 1): baja este valor
  a ~0.12, o mueve whisper a otra `device_ids` libre en `docker-compose.yaml`.
- **`--max-model-len 448`:** límite arquitectónico del decoder de whisper (30 s
  de audio por chunk). No tiene sentido subirlo.
- **Modelo pequeño** (~1 GB en FP8): no necesita tensor-parallel.
