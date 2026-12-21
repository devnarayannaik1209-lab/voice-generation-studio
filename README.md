# Voice Generation Studio

A project foundation for text-to-speech and responsible voice-cloning experiments.

## Features

- Text-to-speech API scaffold
- Extensible voice provider interface
- Consent-aware voice cloning workflow
- REST API with FastAPI
- Docker-ready project layout

## Ethics and consent

Only clone a voice with the recorded speaker's informed consent. Do not use generated audio to impersonate people, evade verification, or deceive audiences. Store consent records and label synthetic audio clearly.

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Open `http://127.0.0.1:8000/docs` for the API documentation.

## API

- `GET /health` — service status
- `POST /voices/clone` — register a consented voice from an uploaded reference recording
- `POST /speech/synthesize` — synthesize speech for a registered voice

These endpoints are scaffolds; provider integrations and audio storage must be configured before production use.

## Project layout

```text
app/
  main.py
  providers/
    base.py
  routes/
    voices.py
    speech.py
 tests/
```

## Development

```bash
pytest
```
