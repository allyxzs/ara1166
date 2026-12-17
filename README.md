# ARA 1166 — Caregiver Guide

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="logo">

> A steady pulse of clear words.

## What it does

Explains everyday caregiving terms (respite, medication, mobility, hydration, appointment, support network) in plain language in EN/PT/ES, with practical steps and a clarity score based on familiarity.

![print](assets/print.png)

![grafico](assets/grafico.svg)

## Demo (fixed, offline)

```text
$ ./bin/ara1166 demo
term=respite found=true clarity=76
```

Example input (`exemplo/termo.json`): `{"term": "respite", "familiarity": 2}`

## Run

```sh
./bin/ara1166 demo
./bin/ara1166 guide exemplo/termo.json
./bin/ara1166 grafico assets/grafico.svg
./bin/ara1166 serve   # http://127.0.0.1:11660
```

## API

GET /api/health, GET /api/demo, POST /api/guide with the example JSON. The web UI is complete in English, Portuguese and Spanish (EN/PT/ES selector, preference saved in localStorage, English by default).

## Tests

```sh
make check  # tests + deterministic chart diff + demo + example
```

## Privacy

Local and private: binds only to 127.0.0.1:11660, standard library only, zero dependencies, no cloud, no telemetry, no external network.

## Honest limits

Honest limit: this local tool offers general organization and plain-language information only. It does not replace a health professional, diagnosis, or treatment. Seek qualified care for symptoms, pain, bleeding, fever, or urgent concerns.

## License

MIT — Copyright (c) 2026 allyxzs. See [LICENSE](LICENSE).
