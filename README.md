# ARA 1254 — Pricing Simulator

**English** · [Português](README.pt-BR.md) · [Español](README.es.md) — [README.md](README.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="120" alt="logo">

> An amber scenario bench with margin sliders: test price changes against demand elasticity, compare revenue and profit per scenario, find the best change and the break-even volume — local and private.

Local, private, trilingual (EN/PT/ES) — part of the ARA 12xx family (Work, Business & Production).

## What it does

Given cost, price, units, fixed cost, demand elasticity and a list of price changes %, it simulates each scenario (new price, expected volume, revenue, profit, profit change %) and reports the best change plus break-even units at the current price.

## Demo (deterministic, offline)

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

Example input: [`exemplo/dados.json`](exemplo/dados.json)

```bash
./bin/ara1254 simulate exemplo/dados.json
```

## Screenshot

![print](assets/print.png)

## Chart

![grafico](assets/grafico.svg)

## Run

```bash
./bin/ara1254 serve   # http://127.0.0.1:12540
```

Then open the page: English by default, EN/PT/ES selector in the corner, preference saved in your browser (localStorage).

## API

JSON API on the same local server:

- `GET /api/health` → `{"ok":true,"agente":"ara1254","porta":12540}`
- `GET /api/demo`
- `POST /api/simulate`

## Tests

```bash
make check
```

## Privacy

Runs only on `127.0.0.1`, standard library only, zero dependencies, no cloud, no telemetry, no external network. Your numbers never leave your machine.

## Honest limits

Honest limits: a local pricing organizer based on numbers you provide. It does not replace a pricing/finance professional, market research or official tax guidance.

## License

MIT — Copyright (c) 2026 allyxzs. See [LICENSE](LICENSE).
