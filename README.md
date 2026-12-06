# Sesotho Voice Bridge

A research-led project to build a real-time **Sesotho ↔ English** speech translation system, with a focus on Southern Sesotho (Lesotho).

## Project status

**Early development — scaffolding only.** The repository currently contains the project structure, documentation, and a small Streamlit interface. Translation, speech recognition, speech synthesis, and real-time streaming are not implemented yet.

## Goals

1. Build and evaluate a text translation baseline.
2. Investigate suitable Sesotho speech-recognition data and models.
3. Connect speech recognition to the translation pipeline.
4. Add English and Sesotho speech output where reliable voices are available.
5. Explore low-latency, streaming interaction.

## Development principles

- Prefer measurable quality over impressive demos.
- Record dataset provenance, licences, and limitations before using data or models.
- Keep research prototypes distinct from production-ready components.
- Do not commit API keys, credentials, private recordings, or personally identifying data.
- Obtain informed permission before collecting or publishing anyone's voice recordings.

## Quick start (Windows PowerShell)

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -e ".[dev]"
pytest
streamlit run src/sesotho_voice_bridge/app.py
```

## Repository layout

```text
src/sesotho_voice_bridge/  Application package
tests/                     Automated tests
docs/                      Research notes and architecture
data/                      Dataset instructions (not datasets)
```

## Current milestone

**Milestone 0 — project foundation.** Next: inspect candidate bilingual datasets and establish a reproducible text-translation evaluation baseline.

## Licence

No project licence has been selected yet. Until one is added, do not assume that others have permission to reuse this repository's contents.
