#!/usr/bin/env python3
"""Generate a static SVG dashboard preview from the EV analysis dataset."""
from __future__ import annotations

import csv
from pathlib import Path

DATA = Path("data/clean/ev_market_india_gov_analysis_wide.csv")
OUT = Path("dashboards/ev-market-dashboard-preview.svg")
W, H = 1400, 900


def fmt(n: float | int) -> str:
    return f"{int(n):,}"


def rect(x, y, w, h, fill="#fff", stroke="#d9e2ec", rx=16):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" />'


def text(x, y, content, size=18, weight="400", fill="#102a43", anchor="start"):
    return f'<text x="{x}" y="{y}" font-family="Inter, Arial, sans-serif" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}">{content}</text>'


def bar_chart(rows, x, y, w, h, label_key, value_key, title, color="#0f766e", value_suffix=""):
    max_value = max(float(r[value_key]) for r in rows) or 1
    out = [rect(x, y, w, h), text(x + 20, y + 34, title, 22, "700")]
    top = y + 58
    bar_h = 22
    gap = 12
    label_w = 145
    for i, row in enumerate(rows):
        yy = top + i * (bar_h + gap)
        val = float(row[value_key])
        bw = (w - label_w - 95) * val / max_value
        out.append(text(x + 20, yy + 17, row[label_key][:18], 14, "600", "#334e68"))
        out.append(f'<rect x="{x + label_w}" y="{yy}" width="{bw:.1f}" height="{bar_h}" rx="6" fill="{color}" />')
        display = f"{val:.2f}{value_suffix}" if value_suffix else fmt(val)
        out.append(text(x + label_w + bw + 8, yy + 17, display, 13, "600", "#334e68"))
    return "\n".join(out)


def main() -> None:
    with DATA.open(newline="") as handle:
        rows = list(csv.DictReader(handle))

    total_ev = sum(int(r["total_ev_registered"]) for r in rows)
    total_vehicle = sum(int(r["total_vehicles_sold"]) for r in rows)
    ev_share = total_ev / total_vehicle * 100
    established = sum(int(r["established_highway_ev_chargers"]) for r in rows)
    planned = sum(int(r["planned_omc_highway_ev_chargers"]) for r in rows)

    top_ev = sorted(rows, key=lambda r: int(r["total_ev_registered"]), reverse=True)[:8]
    top_share = sorted(rows, key=lambda r: float(r["ev_share_percent"]), reverse=True)[:8]
    region_totals: dict[str, int] = {}
    for row in rows:
        region_totals[row["region"]] = region_totals.get(row["region"], 0) + int(row["total_ev_registered"])
    region_rows = [{"region": k, "total_ev_registered": v} for k, v in sorted(region_totals.items(), key=lambda item: item[1], reverse=True)]

    cards = [
        ("Total EV Registrations", fmt(total_ev)),
        ("Total Vehicle Sales", fmt(total_vehicle)),
        ("Overall EV Share", f"{ev_share:.2f}%"),
        ("Established Highway Chargers", fmt(established)),
        ("Planned OMC Chargers", fmt(planned)),
    ]

    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
        '<rect width="100%" height="100%" fill="#f0f7f4" />',
        text(40, 58, "Electric Vehicle Market Analytics in India", 34, "800", "#12372a"),
        text(40, 88, "Government starter data dashboard preview", 17, "500", "#486581"),
    ]

    card_w = 252
    for idx, (label, value) in enumerate(cards):
        x = 40 + idx * (card_w + 18)
        parts.append(rect(x, 120, card_w, 105, "#ffffff"))
        parts.append(text(x + 18, 153, label, 15, "700", "#486581"))
        parts.append(text(x + 18, 197, value, 28, "800", "#0f766e"))

    parts.append(bar_chart(top_ev, 40, 260, 630, 335, "state_ut", "total_ev_registered", "Top States by EV Registrations", "#0f766e"))
    parts.append(bar_chart(top_share, 730, 260, 630, 335, "state_ut", "ev_share_percent", "Top States/UTs by EV Share", "#2563eb", "%"))
    parts.append(bar_chart(region_rows, 40, 630, 630, 220, "region", "total_ev_registered", "Region-wise EV Registrations", "#16a34a"))

    parts.append(rect(730, 630, 630, 220))
    parts.append(text(750, 664, "Dashboard Notes", 22, "700"))
    notes = [
        "Uttar Pradesh leads by EV registration volume.",
        "Delhi leads major markets by EV share percentage.",
        "North India is the strongest region by total registrations.",
        "Use EVs per charger to identify infrastructure pressure.",
        "Import the wide CSV into Power BI/Tableau for interactive filters.",
    ]
    for i, note in enumerate(notes):
        parts.append(text(758, 700 + i * 28, f"• {note}", 17, "500", "#334e68"))

    parts.append(text(40, 880, "Source: Government of India, Press Information Bureau PRID 2084148 and PRID 2036276", 14, "500", "#627d98"))
    parts.append("</svg>")
    OUT.write_text("\n".join(parts))
    print(f"Wrote {OUT}")


if __name__ == "__main__":
    main()
