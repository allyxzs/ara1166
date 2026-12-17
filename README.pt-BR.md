# ARA 1166 — Guia de Cuidadores

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="logo">

> Um pulso firme de palavras claras.

## O que faz

Explica termos do cuidado diário (respiro, medicação, mobilidade, hidratação, consulta, rede de apoio) em linguagem simples em EN/PT/ES, com passos práticos e pontuação de clareza conforme a familiaridade.

![print](assets/print.png)

![grafico](assets/grafico.svg)

## Demo (fixa, offline)

```text
$ ./bin/ara1166 demo
term=respite found=true clarity=76
```

Example input (`exemplo/termo.json`): `{"term": "respite", "familiarity": 2}`

## Como rodar

```sh
./bin/ara1166 demo
./bin/ara1166 guide exemplo/termo.json
./bin/ara1166 grafico assets/grafico.svg
./bin/ara1166 serve   # http://127.0.0.1:11660
```

## API

GET /api/health, GET /api/demo, POST /api/guide com o JSON de exemplo. A interface web é completa em inglês, português e espanhol (seletor EN/PT/ES, preferência salva em localStorage, inglês padrão).

## Testes

```sh
make check  # testes + diff do gráfico determinístico + demo + exemplo
```

## Privacidade

Local e privado: escuta só em 127.0.0.1:11660, só biblioteca padrão, zero dependências, sem nuvem, sem telemetria, sem rede externa.

## Limites honestos

Limite honesto: esta ferramenta local oferece apenas organização geral e informação em linguagem simples. Não substitui profissional de saúde, diagnóstico ou tratamento. Procure atendimento qualificado em caso de sintomas, dor, sangramento, febre ou urgência.

## Licença

MIT — Copyright (c) 2026 allyxzs. See [LICENSE](LICENSE).
