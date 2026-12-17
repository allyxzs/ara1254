"""ARA 1254 Pricing Simulator core: price scenarios vs elasticity."""
DEMO = {"cost": 20.0, "price": 34.9, "units": 500, "fixedCost": 4000.0,
        "elasticity": -1.4, "changesPct": [-10, -5, 0, 5, 10]}

def _num(data, key):
    v = data.get(key)
    if not isinstance(v, (int, float)) or isinstance(v, bool):
        raise ValueError(f"{key} must be a number")
    return float(v)

def simulate(data):
    if not isinstance(data, dict):
        raise ValueError("input must be a JSON object")
    cost, price = _num(data, "cost"), _num(data, "price")
    units, fixed = _num(data, "units"), _num(data, "fixedCost")
    elasticity = _num(data, "elasticity")
    changes = data.get("changesPct")
    if cost < 0 or price <= 0 or units < 0 or fixed < 0:
        raise ValueError("cost/units/fixedCost >= 0 and price > 0 required")
    if not isinstance(changes, list) or not changes:
        raise ValueError("changesPct must be a non-empty list")
    base_profit = (price - cost) * units - fixed
    scenarios = []
    for ch in changes:
        if not isinstance(ch, (int, float)) or isinstance(ch, bool) or ch <= -100:
            raise ValueError("each change must be a number > -100")
        new_price = price * (1 + ch / 100)
        volume = max(0.0, units * (1 + elasticity * ch / 100))
        revenue = new_price * volume
        profit = (new_price - cost) * volume - fixed
        scenarios.append({
            "name": f"{ch:+g}%", "changePct": round(float(ch), 2),
            "price": round(new_price, 2), "volume": round(volume, 1),
            "revenue": round(revenue, 2), "profit": round(profit, 2),
            "profitDeltaPct": round((profit - base_profit) / abs(base_profit) * 100, 2) if base_profit else 0.0,
            "marginPct": round((new_price - cost) / new_price * 100, 2) if new_price else 0.0})
    best = max(scenarios, key=lambda s: s["profit"])
    summary = {"baseProfit": round(base_profit, 2), "bestChangePct": best["changePct"],
               "bestProfit": best["profit"],
               "breakEvenUnits": round(fixed / (price - cost), 1) if price > cost else -1,
               "marginPct": round((price - cost) / price * 100, 2)}
    return {"summary": summary, "scenarios": scenarios, "items": scenarios}

def grafico_svg():
    result = simulate(DEMO)
    rows = result["scenarios"]
    peak = max(abs(r["profit"]) for r in rows) or 1
    bars = []
    for i, r in enumerate(rows):
        h = int(abs(r["profit"]) / peak * 220)
        color = "#fbbf24" if r["profit"] >= 0 else "#fb7185"
        x = 90 + i * 150
        bars.append(f'<rect x="{x}" y="{300-h}" width="90" height="{h}" rx="10" fill="{color}"/>'
                    f'<text x="{x+45}" y="330" text-anchor="middle" fill="#fff8ec" font-family="sans-serif" font-size="20">{r["name"]}</text>'
                    f'<text x="{x+45}" y="{286-h}" text-anchor="middle" fill="#fbbf24" font-family="sans-serif" font-size="18">{r["profit"]:.0f}</text>')
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 380">'
            '<rect width="900" height="380" fill="#180f02"/>'
            '<text x="40" y="48" fill="#fff8ec" font-family="sans-serif" font-size="28" font-weight="700">ARA 1254 — profit by price scenario</text>'
            + "".join(bars) + "</svg>\n")
