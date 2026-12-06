# Architecture

## Target pipeline

```text
Microphone / typed text
        |
        v
Input handling
        |
        +---- typed text --------------------------+
        |                                          |
        v                                          v
Sesotho or English speech recognition       Text input
        |                                          |
        +------------------+-----------------------+
                           |
                           v
                 Language identification
                           |
                           v
                  Translation component
                           |
                           v
                  Quality / confidence UI
                           |
                +----------+----------+
                |                     |
                v                     v
          Text display          Speech synthesis
                                      |
                                      v
                                Audio output
```

## Build sequence

1. Text-only translation baseline and evaluation.
2. Speech recognition research and offline prototype.
3. End-to-end speech-to-text translation flow.
4. Speech synthesis and playback.
5. Streaming, latency measurement, and user testing.

## Engineering constraints

- Components should have explicit interfaces so models can be replaced.
- Keep model loading separate from the user interface.
- Track latency, translation quality, and failure cases.
- Treat low-confidence or unsupported language input transparently.
- Do not describe a research model as production-ready without evidence.
