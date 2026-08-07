#!/usr/bin/env python3
"""Create an analysis-ready wide EV market dataset from government starter CSVs."""
from __future__ import annotations

import csv
from pathlib import Path

RAW = Path("data/raw")
CLEAN = Path("data/clean")

REGIONS = {
    "NORTH": {"DELHI", "HARYANA", "HIMACHAL PRADESH", "JAMMU & KASHMIR", "LADAKH", "PUNJAB", "RAJASTHAN", "UTTAR PRADESH", "UTTARAKHAND", "CHANDIGARH"},
    "SOUTH": {"ANDHRA PRADESH", "KARNATAKA", "KERALA", "TAMIL NADU", "TELANGANA", "PUDUCHERRY", "PONDICHERRY", "LAKSHADWEEP", "ANDAMAN & NICOBAR", "ANDAMAN & NICOBAR ISLAND"},
    "WEST": {"GOA", "GUJARAT", "MAHARASHTRA", "UT OF DNH & DD", "UT OF DNH AND DD", "DADRA AND NAGAR HAVELI AND DAMAN AND DIU"},
    "EAST": {"BIHAR", "JHARKHAND", "ODISHA", "WEST BENGAL"},
    "CENTRAL": {"MADHYA PRADESH", "CHHATTISGARH"},
    "NORTHEAST": {"ARUNACHAL PRADESH", "ASSAM", "MANIPUR", "MEGHALAYA", "MIZORAM", "NAGALAND", "SIKKIM", "TRIPURA"},
}

ALIASES = {
    "ANDAMAN & NICOBAR ISLAND": "ANDAMAN & NICOBAR",
    "PONDICHERRY": "PUDUCHERRY",
}


def norm_state(value: str) -> str:
    cleaned = " ".join(value.strip().upper().replace(" AND ", " & ").split())
    return ALIASES.get(cleaned, cleaned)


def region_for(state: str) -> str:
    for region, states in REGIONS.items():
        if state in states:
            return region.title()
    return "Unmapped"


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="") as handle:
        return list(csv.DictReader(handle))


def main() -> None:
    registrations = read_csv(RAW / "gov_ev_registrations_2019_2024_pib_2084148.csv")
    chargers_a = read_csv(RAW / "gov_ev_charging_highways_annexure_a_pib_2036276.csv")
    chargers_b = read_csv(RAW / "gov_ev_charging_highways_annexure_b_pib_2036276.csv")

    established = {norm_state(row["state_ut"]): int(row["ev_charging_stations_on_national_highways"]) for row in chargers_a}
    planned = {norm_state(row["state_ut"]): int(row["planned_omc_ev_chargers_on_highways"]) for row in chargers_b}

    output_rows: list[dict[str, object]] = []
    for row in registrations:
        state = norm_state(row["state_ut"])
        total_ev = int(row["total_ev"])
        total_vehicles = int(row["total_vehicles_sold"])
        established_chargers = established.get(state, 0)
        planned_chargers = planned.get(state, 0)
        charger_gap = max(total_ev / established_chargers, 0) if established_chargers else None
        output_rows.append(
            {
                "state_ut": state.title(),
                "region": region_for(state),
                "total_ev_registered": total_ev,
                "total_vehicles_sold": total_vehicles,
                "ev_share_percent": float(row["ev_share_percent"]),
                "established_highway_ev_chargers": established_chargers,
                "planned_omc_highway_ev_chargers": planned_chargers,
                "evs_per_established_highway_charger": round(charger_gap, 2) if charger_gap is not None else "",
                "registration_period": row["period"],
                "registration_source_url": row["source_url"],
                "charging_source_url": "https://www.pib.gov.in/PressReleasePage.aspx?PRID=2036276",
            }
        )

    output_rows.sort(key=lambda item: int(item["total_ev_registered"]), reverse=True)
    out_path = CLEAN / "ev_market_india_gov_analysis_wide.csv"
    with out_path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(output_rows[0].keys()))
        writer.writeheader()
        writer.writerows(output_rows)

    print(f"Wrote {len(output_rows)} rows to {out_path}")


if __name__ == "__main__":
    main()
