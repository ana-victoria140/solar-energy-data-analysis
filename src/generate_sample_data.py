from pathlib import Path
import numpy as np
import pandas as pd

rng = np.random.default_rng(42)

# 30 días de mediciones horarias (720 registros)
timestamps = pd.date_range("2026-11-01 00:00:00", periods=30 * 24, freq="h")
hours = timestamps.hour.to_numpy()

# Curva diurna de irradiancia (W/m^2) entre 6:00 y 18:00
solar_profile = np.where(
    (hours >= 6) & (hours <= 18),
    np.maximum(0, np.sin(((hours - 6) / 12) * np.pi) * 950 + rng.normal(0, 45, size=len(timestamps))),
    0.0,
)
irradiance = np.round(np.maximum(0, solar_profile), 2)

ambient_temp = np.round(22 + 6 * np.sin(((hours - 9) / 24) * 2 * np.pi) + rng.normal(0, 1.5, size=len(timestamps)), 1)
module_temp = np.round(ambient_temp + (irradiance / 1000) * 18 + rng.normal(0, 1.2, size=len(timestamps)), 1)

# Potencia aproximada (W) con algo de ruido
power_w = np.round(np.maximum(0, irradiance * 0.42 * (1 - 0.004 * np.maximum(0, module_temp - 25)) + rng.normal(0, 8, size=len(timestamps))), 2)

df = pd.DataFrame({
    "timestamp": timestamps,
    "irradiance_wm2": irradiance,
    "ambient_temp_c": ambient_temp,
    "module_temp_c": module_temp,
    "power_w": power_w,
})

# 1) Inyectar valores nulos puntuales
null_idx_irr = rng.choice(df.index, size=8, replace=False)
null_idx_pow = rng.choice(df.index, size=8, replace=False)
df.loc[null_idx_irr, "irradiance_wm2"] = np.nan
df.loc[null_idx_pow, "power_w"] = np.nan

# 2) Inyectar lecturas negativas de noche en potencia
night_indices = df.index[(hours < 6) | (hours > 18)]
neg_idx = rng.choice(night_indices, size=10, replace=False)
df.loc[neg_idx, "power_w"] = np.round(rng.uniform(-14.5, -1.2, size=len(neg_idx)), 2)

# 3) Inyectar filas duplicadas
dup_rows = df.sample(n=6, random_state=42)
df = pd.concat([df, dup_rows], ignore_index=True)

output_path = Path("data/solar_telemetry_raw.csv")
output_path.parent.mkdir(parents=True, exist_ok=True)
df.to_csv(output_path, index=False)
print(f"Archivo generado en {output_path} con {len(df)} filas.")
