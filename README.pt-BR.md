# ARA 1254 — Simulador de Preços

**English** · [Português](README.pt-BR.md) · [Español](README.es.md) — [README.md](README.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="120" alt="logo">

> Uma bancada âmbar de cenários com sliders de margem: testa mudanças de preço contra a elasticidade da demanda, compara receita e lucro por cenário, encontra a melhor mudança e o volume de equilíbrio — local e privado.

Local, privado e trilíngue (EN/PT/ES) — parte da família ARA 12xx (Trabalho, Negócios & Produção).

## O que faz

Dados custo, preço, unidades, custo fixo, elasticidade da demanda e uma lista de mudanças de preço %, simula cada cenário (novo preço, volume esperado, receita, lucro, variação do lucro %) e informa a melhor mudança e as unidades de equilíbrio no preço atual.

## Demo (determinística, offline)

```bash
./bin/ara1254 demo
```

```json
{
  "summary": {
    "baseProfit": 3450.0,
    "bestChangePct": 10.0,
    "bestProfit": 3907.7,
    "breakEvenUnits": 268.5,
    "marginPct": 42.69
  },
  "scenarios": [
    {
      "name": "-10%",
      "changePct": -10.0,
      "price": 31.41,
      "volume": 570.0,
      "revenue": 17903.7,
      "profit": 2503.7,
      "profitDeltaPct": -27.43,
      "marginPct": 36.33
    },
    {
      "name": "-5%",
      "changePct": -5.0,
      "price": 33.15,
      "volume": 535.0,
      "revenue": 17737.92,
      "profit": 3037.92,
      "profitDeltaPct": -11.94,
      "marginPct": 39.68
    },
    {
      "name": "+0%",
      "changePct": 0.0,
      "price": 34.9,
      "volume": 500.0,
      "revenue": 17450.0,
      "profit": 3450.0,
      "profitDeltaPct": 0.0,
      "marginPct": 42.69
    },
    {
      "name": "+5%",
      "changePct": 5.0,
      "price": 36.65,
      "volume": 465.0,
      "revenue": 17039.92,
      "profit": 3739.93,
      "profitDeltaPct": 8.4,
      "marginPct": 45.42
    },
    {
      "name": "+10%",
      "changePct": 10.0,
      "price": 38.39,
      "volume": 430.0,
      "revenue": 16507.7,
      "profit": 3907.7,
      "profitDeltaPct": 13.27,
      "marginPct": 47.9
    }
  ],
  "items": [
    {
      "name": "-10%",
      "changePct": -10.0,
      "price": 31.41,
      "volume": 570.0,
      "revenue": 17903.7,
      "profit": 2503.7,
      "profitDeltaPct": -27.43,
      "marginPct": 36.33
    },
    {
      "name": "-5%",
      "changePct": -5.0,
      "price": 33.15,
      "volume": 535.0,
      "revenue": 17737.92,
      "profit": 3037.92,
      "profitDeltaPct": -11.94,
      "marginPct": 39.68
    },
    {
      "name": "+0%",
      "changePct": 0.0,
      "price": 34.9,
      "volume": 500.0,
      "revenue": 17450.0,
      "profit": 3450.0,
      "profitDeltaPct": 0.0,
      "marginPct": 42.69
    },
    {
      "name": "+5%",
      "changePct": 5.0,
      "price": 36.65,
      "volume": 465.0,
      "revenue": 17039.92,
      "profit": 3739.93,
      "profitDeltaPct": 8.4,
      "marginPct": 45.42
    },
    {
      "name": "+10%",
      "changePct": 10.0,
      "price": 38.39,
      "volume": 430.0,
      "revenue": 16507.7,
      "profit": 3907.7,
      "profitDeltaPct": 13.27,
      "marginPct": 47.9
    }
  ]
}
```

Entrada de exemplo: [`exemplo/dados.json`](exemplo/dados.json)

```bash
./bin/ara1254 simulate exemplo/dados.json
```

## Print da tela

![print](assets/print.png)

## Gráfico

![grafico](assets/grafico.svg)

## Como rodar

```bash
./bin/ara1254 serve   # http://127.0.0.1:12540
```

Depois abra a página: inglês por padrão, seletor EN/PT/ES no canto e preferência salva no navegador (localStorage).

## API

API JSON no mesmo servidor local:

- `GET /api/health` → `{"ok":true,"agente":"ara1254","porta":12540}`
- `GET /api/demo`
- `POST /api/simulate`

## Testes

```bash
make check
```

## Privacidade

Roda só em `127.0.0.1`, só biblioteca padrão, zero dependências, sem nuvem, sem telemetria, sem rede externa. Seus números nunca saem da sua máquina.

## Limites honestos

Limites honestos: organizador local de preços a partir dos números que você fornece. Não substitui profissional de precificação/finanças, pesquisa de mercado nem orientação tributária oficial.

## Licença

MIT — Copyright (c) 2026 allyxzs. Veja [LICENSE](LICENSE).
