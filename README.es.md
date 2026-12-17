# ARA 1254 — Simulador de Precios

**English** · [Português](README.pt-BR.md) · [Español](README.es.md) — [README.md](README.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="120" alt="logo">

> Un banco ámbar de escenarios con deslizadores de margen: prueba cambios de precio contra la elasticidad de la demanda, compara ingresos y beneficio por escenario, encuentra el mejor cambio y el volumen de equilibrio — local y privado.

Local, privado y trilingüe (EN/PT/ES) — parte de la familia ARA 12xx (Trabajo, Negocios y Producción).

## Qué hace

Dados costo, precio, unidades, costo fijo, elasticidad de la demanda y una lista de cambios de precio %, simula cada escenario (nuevo precio, volumen esperado, ingresos, beneficio, variación del beneficio %) e informa el mejor cambio y las unidades de equilibrio al precio actual.

## Demo (determinista, sin conexión)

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

Entrada de ejemplo: [`exemplo/dados.json`](exemplo/dados.json)

```bash
./bin/ara1254 simulate exemplo/dados.json
```

## Captura

![print](assets/print.png)

## Gráfico

![grafico](assets/grafico.svg)

## Cómo ejecutar

```bash
./bin/ara1254 serve   # http://127.0.0.1:12540
```

Luego abre la página: inglés por defecto, selector EN/PT/ES en la esquina y preferencia guardada en el navegador (localStorage).

## API

API JSON en el mismo servidor local:

- `GET /api/health` → `{"ok":true,"agente":"ara1254","porta":12540}`
- `GET /api/demo`
- `POST /api/simulate`

## Pruebas

```bash
make check
```

## Privacidad

Funciona solo en `127.0.0.1`, solo biblioteca estándar, cero dependencias, sin nube, sin telemetría, sin red externa. Tus números nunca salen de tu máquina.

## Límites honestos

Límites honestos: organizador local de precios a partir de los números que aportas. No sustituye a un profesional de precios/finanzas, investigación de mercado ni orientación tributaria oficial.

## Licencia

MIT — Copyright (c) 2026 allyxzs. Ver [LICENSE](LICENSE).
