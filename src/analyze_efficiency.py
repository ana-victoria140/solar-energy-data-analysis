from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


def analyze_pv_performance(
    clean_path: Path,
    output_dir: Path,
    panel_area_m2: float = 2.0,
) -> dict:
    """Calcula métricas físicas fotovoltaicas, correlaciones y genera gráficos."""
    df = pd.read_csv(clean_path, parse_dates=["timestamp"])
    output_dir.mkdir(parents=True, exist_ok=True)

    # 1. Energía horaria (Wh -> kWh, asumiendo muestreo de 1 hora)
    df["energy_kwh"] = df["power_w"] / 1000.0
    df["hour"] = df["timestamp"].dt.hour
    df["date"] = df["timestamp"].dt.date

    # 2. Filtrar régimen activo diurno (irradiancia > 50 W/m^2)
    daylight = df[df["irradiance_wm2"] > 50.0].copy()
    daylight["efficiency_pct"] = (
        daylight["power_w"] / (daylight["irradiance_wm2"] * panel_area_m2)
    ) * 100.0

    # 3. Correlaciones y ajuste lineal térmico (T_modulo vs Eficiencia)
    corr_irr_power = daylight["irradiance_wm2"].corr(daylight["power_w"])
    corr_temp_eff = daylight["module_temp_c"].corr(daylight["efficiency_pct"])

    slope, intercept = np.polyfit(daylight["module_temp_c"], daylight["efficiency_pct"], 1)
    eff_at_25c = slope * 25.0 + intercept
    rel_temp_coeff_pct = (slope / eff_at_25c) * 100.0

    metrics = {
        "total_energy_30d_kwh": round(float(df["energy_kwh"].sum()), 2),
        "daily_avg_energy_kwh": round(float(df.groupby("date")["energy_kwh"].sum().mean()), 2),
        "peak_power_w": round(float(df["power_w"].max()), 2),
        "mean_pv_efficiency_pct": round(float(daylight["efficiency_pct"].mean()), 2),
        "max_module_temp_c": round(float(df["module_temp_c"].max()), 2),
        "pearson_irradiance_vs_power": round(float(corr_irr_power), 4),
        "pearson_module_temp_vs_efficiency": round(float(corr_temp_eff), 4),
        "empirical_temp_coeff_pct_per_c": round(float(rel_temp_coeff_pct), 4),
    }

    pd.DataFrame(list(metrics.items()), columns=["metric", "value"]).to_csv(
        output_dir / "summary_metrics.csv", index=False
    )

    # 4. Gráfico 1: Potencia vs Irradiancia coloreada por Temperatura del Módulo
    plt.figure(figsize=(8.5, 5.2))
    scatter = plt.scatter(
        daylight["irradiance_wm2"],
        daylight["power_w"],
        c=daylight["module_temp_c"],
        cmap="inferno",
        alpha=0.8,
        edgecolors="none",
        s=32,
    )
    cbar = plt.colorbar(scatter)
    cbar.set_label("Temperatura del módulo (°C)", fontsize=10)
    plt.title("Potencia Fotovoltaica vs. Irradiancia Solar (Efecto Térmico)", fontsize=12, fontweight="bold")
    plt.xlabel("Irradiancia Solar $G$ (W/m²)", fontsize=10)
    plt.ylabel("Potencia Eléctrica Generada $P$ (W)", fontsize=10)
    plt.grid(True, linestyle="--", alpha=0.35)
    plt.tight_layout()
    plt.savefig(output_dir / "power_vs_irradiance.png", dpi=180)
    plt.close()

    # 5. Gráfico 2: Eficiencia Fotovoltaica vs. Temperatura del Módulo
    plt.figure(figsize=(8.5, 5.2))
    plt.scatter(
        daylight["module_temp_c"],
        daylight["efficiency_pct"],
        alpha=0.55,
        color="#1f77b4",
        label="Mediciones horarias (G > 50 W/m²)",
        s=28,
    )
    t_range = np.linspace(daylight["module_temp_c"].min(), daylight["module_temp_c"].max(), 100)
    plt.plot(
        t_range,
        slope * t_range + intercept,
        color="#d62728",
        linewidth=2.2,
        label=f"Ajuste lineal (γ ≈ {rel_temp_coeff_pct:.2f} %/°C)",
    )
    plt.axvline(25.0, color="gray", linestyle=":", linewidth=1.2, label="Referencia STC (25 °C)")
    plt.title("Degradación Térmica de la Eficiencia Fotovoltaica", fontsize=12, fontweight="bold")
    plt.xlabel("Temperatura del Módulo $T_{mod}$ (°C)", fontsize=10)
    plt.ylabel("Eficiencia Instantánea $\\eta$ (%)", fontsize=10)
    plt.legend(frameon=True)
    plt.grid(True, linestyle="--", alpha=0.35)
    plt.tight_layout()
    plt.savefig(output_dir / "thermal_efficiency_profile.png", dpi=180)
    plt.close()

    print("=" * 60)
    print("ANÁLISIS FÍSICO Y ESTADÍSTICO - TELEMETRÍA FOTOVOLTAICA")
    print("=" * 60)
    for k, v in metrics.items():
        print(f"  {k:<36}: {v}")
    print("-" * 60)
    print(f"Gráficos y métricas guardados en: {output_dir.resolve()}")
    print("=" * 60)

    return metrics


if __name__ == "__main__":
    analyze_pv_performance(Path("data/solar_telemetry_clean.csv"), Path("output"))
