# ARA 1166 — Guía de Cuidadores

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="logo">

> Un pulso firme de palabras claras.

## Qué hace

Explica términos del cuidado diario (respiro, medicación, movilidad, hidratación, cita, red de apoyo) en lenguaje sencillo en EN/PT/ES, con pasos prácticos y puntuación de claridad según la familiaridad.

![print](assets/print.png)

![grafico](assets/grafico.svg)

## Demo (fija, sin conexión)

```text
$ ./bin/ara1166 demo
term=respite found=true clarity=76
```

Example input (`exemplo/termo.json`): `{"term": "respite", "familiarity": 2}`

## Cómo ejecutar

```sh
./bin/ara1166 demo
./bin/ara1166 guide exemplo/termo.json
./bin/ara1166 grafico assets/grafico.svg
./bin/ara1166 serve   # http://127.0.0.1:11660
```

## API

GET /api/health, GET /api/demo, POST /api/guide con el JSON de ejemplo. La interfaz web es completa en inglés, portugués y español (selector EN/PT/ES, preferencia guardada en localStorage, inglés por defecto).

## Pruebas

```sh
make check  # pruebas + diff del gráfico determinístico + demo + ejemplo
```

## Privacidad

Local y privado: escucha solo en 127.0.0.1:11660, solo biblioteca estándar, cero dependencias, sin nube, sin telemetría, sin red externa.

## Límites honestos

Límite honesto: esta herramienta local ofrece solo organización general e información en lenguaje sencillo. No sustituye a un profesional de salud, diagnóstico ni tratamiento. Busque atención cualificada ante síntomas, dolor, sangrado, fiebre o urgencia.

## Licencia

MIT — Copyright (c) 2026 allyxzs. See [LICENSE](LICENSE).
