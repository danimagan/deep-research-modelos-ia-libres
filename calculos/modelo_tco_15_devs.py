#!/usr/bin/env python3
"""
Modelo reproducible de Coste Total de Propiedad (TCO) para 15 desarrolladores (2026).
Verifica aritméticamente todos los escenarios del informe comparativo:
  - APIs comerciales (con prompt caching y tokens de razonamiento)
  - Planes comerciales por asiento
  - APIs serverless open-weight
  - GPU cloud dedicada europea / horario laboral
  - Hardware on-premise (amortización 3 y 4 años, España/UE)

Uso:
  python3 calculos/modelo_tco_15_devs.py
"""

from dataclasses import dataclass

FX_USD_TO_EUR = 1.0 / 1.0711  # BCE 17 dic 2026: 1 EUR = 1,0711 USD
NUM_DEVS = 15
MONTHS = 12
DEV_MONTHS = NUM_DEVS * MONTHS


@dataclass(frozen=True)
class TokenScenario:
    name: str
    input_m: float          # Millones de tokens de entrada / dev / mes
    cache_read_pct: float   # Proporción de entrada servida desde caché
    cache_write_pct: float  # Proporción de entrada escrita a caché
    output_m: float         # Millones de tokens de salida (incl. razonamiento) / dev / mes


@dataclass(frozen=True)
class ApiTariff:
    name: str
    input_usd: float
    output_usd: float
    cache_read_usd: float
    cache_write_usd: float


SCENARIOS = [
    TokenScenario("Escenario 1: Moderado", 30.0, 0.80, 0.10, 1.5),
    TokenScenario("Escenario 2: Intensivo", 150.0, 0.90, 0.04, 10.0),
    TokenScenario("Escenario 3: Agéntico pesado", 450.0, 0.92, 0.03, 30.0),
]

TARIFFS = [
    ApiTariff("Claude Sonnet 5.5", 2.00, 10.00, 0.10, 2.50),
    ApiTariff("Claude Opus 5.5", 4.00, 20.00, 0.20, 5.00),
    ApiTariff("OpenAI o3", 2.00, 8.00, 0.50, 2.00),
    ApiTariff("Fireworks Qwen3-Coder-480B (serverless)", 0.45, 1.80, 0.225, 0.45),
]


def annual_api_cost_eur(tariff: ApiTariff, sc: TokenScenario) -> float:
    uncached_pct = max(0.0, 1.0 - sc.cache_read_pct - sc.cache_write_pct)
    monthly_usd_per_dev = (
        sc.input_m * sc.cache_read_pct * tariff.cache_read_usd
        + sc.input_m * sc.cache_write_pct * tariff.cache_write_usd
        + sc.input_m * uncached_pct * tariff.input_usd
        + sc.output_m * tariff.output_usd
    )
    return monthly_usd_per_dev * DEV_MONTHS * FX_USD_TO_EUR


@dataclass(frozen=True)
class OnPremConfig:
    name: str
    capex_eur: float
    colo_power_yr: float
    oem_support_pct: float
    mlops_yr: float
    nvaie_gpus: int = 0  # Opcional: NVIDIA AI Enterprise ($4.500/GPU/año)


ONPREM_CONFIGS = [
    OnPremConfig("A. 4x RTX 5090 (128 GB, oficina)", 15_000, 2_400, 0.10, 21_250, 0),
    OnPremConfig("B1. 4x RTX PRO 6000 (384 GB, colo)", 79_360, 18_000, 0.12, 29_750, 4),
    OnPremConfig("B2. 8x RTX PRO 6000 (768 GB, colo)", 149_380, 28_800, 0.12, 42_500, 8),
    OnPremConfig("C1. 8x MI300X (1.536 GB, colo)", 130_707, 28_800, 0.12, 57_000, 0),
    OnPremConfig("C2. 8x H200 HGX (1.128 GB, colo)", 345_440, 42_000, 0.12, 47_500, 8),
]


def annual_onprem_eur(cfg: OnPremConfig, amort_years: int = 3, include_nvaie: bool = False) -> float:
    amort = cfg.capex_eur / amort_years
    support = cfg.capex_eur * cfg.oem_support_pct
    nvaie = (cfg.nvaie_gpus * 4_500 * FX_USD_TO_EUR) if include_nvaie else 0.0
    return amort + cfg.colo_power_yr + support + cfg.mlops_yr + nvaie


def main() -> None:
    print(f"=== MODELO TCO 15 DESARROLLADORES (FX: 1 EUR = 1,0711 USD -> 1 USD = {FX_USD_TO_EUR:.4f} EUR) ===\n")

    print("--- 1. APIs Comerciales y Serverless Open-Weight (EUR/año y EUR/dev/mes) ---")
    for t in TARIFFS:
        vals = [annual_api_cost_eur(t, s) for s in SCENARIOS]
        print(
            f"{t.name:42s} | "
            + " | ".join(f"€{v:9,.0f} (€{v/DEV_MONTHS:5.0f}/d/m)" for v in vals)
        )

    mix_vals = [
        0.5 * annual_api_cost_eur(TARIFFS[0], s) + 0.5 * annual_api_cost_eur(TARIFFS[1], s)
        for s in SCENARIOS
    ]
    print(
        f"{'Mix 50% Sonnet 5.5 / 50% Opus 5.5':42s} | "
        + " | ".join(f"€{v:9,.0f} (€{v/DEV_MONTHS:5.0f}/d/m)" for v in mix_vals)
    )

    print("\n--- 2. Planes por Asiento (EUR/año para 15 devs) ---")
    seats = [
        ("GitHub Copilot Business ($19)", 19),
        ("GitHub Copilot Enterprise ($39)", 39),
        ("Cursor Teams Super / Claude Team Prem ($100)", 100),
        ("Cursor Teams Ultra ($200)", 200),
    ]
    for label, usd_seat in seats:
        eur_yr = usd_seat * DEV_MONTHS * FX_USD_TO_EUR
        print(f"{label:48s}: €{eur_yr:8,.0f}/año (€{eur_yr/DEV_MONTHS:5.0f}/dev/mes)")

    print("\n--- 3. Alternativas Intermedias (GPU Dedicada UE / Horario Laboral) ---")
    hetzner_2x = (2 * 1_499 * 12) + 21_250  # 2x GEX131 (96 GB c/u) + 0,25 FTE MLOps
    runpod_4x_office = (4 * 2.69 * 220 * 12 * FX_USD_TO_EUR) + 21_250  # 220 h/mes horario oficina
    ovh_2x_h100_office = (2 * 2.90 * 220 * 12) + 21_250  # 2x H100 PCIe OVHcloud 220 h/mes
    print(f"{'2x Hetzner GEX131 (192 GB UE) + 0,25 FTE':48s}: €{hetzner_2x:8,.0f}/año (€{hetzner_2x/DEV_MONTHS:5.0f}/dev/mes)")
    print(f"{'4x RTX PRO 6000 RunPod (220h/m) + 0,25 FTE':48s}: €{runpod_4x_office:8,.0f}/año (€{runpod_4x_office/DEV_MONTHS:5.0f}/dev/mes)")
    print(f"{'2x H100 PCIe OVHcloud UE (220h/m) + 0,25 FTE':48s}: €{ovh_2x_h100_office:8,.0f}/año (€{ovh_2x_h100_office/DEV_MONTHS:5.0f}/dev/mes)")

    print("\n--- 4. Hardware On-Premise (Amort. 3 años vs. 4 años, OSS y con NVAIE) ---")
    for cfg in ONPREM_CONFIGS:
        t3 = annual_onprem_eur(cfg, 3, False)
        t4 = annual_onprem_eur(cfg, 4, False)
        t3_nv = annual_onprem_eur(cfg, 3, True)
        print(
            f"{cfg.name:38s} | 3a OSS: €{t3:9,.0f} (€{t3/DEV_MONTHS:5.0f}/d/m) | "
            f"4a OSS: €{t4:9,.0f} | 3a c/NVAIE: €{t3_nv:9,.0f}"
        )

    print("\n--- 5. Punto de equilibrio (nº devs agénticos a €600/dev/mes) ---")
    for cfg in ONPREM_CONFIGS[1:]:
        t3 = annual_onprem_eur(cfg, 3, False)
        devs_be = t3 / (600 * 12)
        print(f"{cfg.name:38s}: {devs_be:5.1f} desarrolladores agénticos (€600/dev/mes)")


if __name__ == "__main__":
    main()
