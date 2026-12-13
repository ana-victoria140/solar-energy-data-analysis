from pathlib import Path
import pandas as pd


def clean_solar_telemetry(raw_path: Path, clean_path: Path) -> pd.DataFrame:
    """Limpia los datos crudos de telemetría solar y genera un reporte de filtrado."""
    df = pd.read_csv(raw_path)
    initial_rows = len(df)

    # 1. Convertir timestamp a datetime y ordenar cronológicamente
    df["timestamp"] = pd.to_datetime(df["timestamp"], errors="coerce")
    invalid_ts = df["timestamp"].isna().sum()
    df = df.dropna(subset=["timestamp"]).sort_values("timestamp").reset_index(drop=True)

    # 2. Eliminar filas duplicadas (misma marca de tiempo y mediciones)
    before_dedup = len(df)
    df = df.drop_duplicates(subset=["timestamp"], keep="first").reset_index(drop=True)
    duplicates_removed = before_dedup - len(df)

    # 3. Corregir o filtrar lecturas físicamente imposibles
    # La potencia eléctrica generada (power_w) y la irradiancia no pueden ser negativas.
    # Las lecturas negativas nocturnas representan ruido de sensor (offset) y se corrigen a 0.0 W,
    # o se registran antes de corregirlas.
    negative_power_count = (df["power_w"] < 0).sum()
    negative_irr_count = (df["irradiance_wm2"] < 0).sum()

    df.loc[df["power_w"] < 0, "power_w"] = 0.0
    df.loc[df["irradiance_wm2"] < 0, "irradiance_wm2"] = 0.0

    # 4. Manejo de valores nulos (NaN)
    # Para series temporales horarias con pocos huecos aislados, la interpolación lineal
    # preserva la continuidad física de la curva solar mejor que eliminar filas completas.
    nulls_before = df[["irradiance_wm2", "ambient_temp_c", "module_temp_c", "power_w"]].isna().sum().to_dict()
    numeric_cols = ["irradiance_wm2", "ambient_temp_c", "module_temp_c", "power_w"]
    df[numeric_cols] = df[numeric_cols].interpolate(method="linear", limit_direction="both").round(2)

    # 5. Guardar dataset limpio
    clean_path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(clean_path, index=False)

    # 6. Reporte resumen en terminal
    print("=" * 55)
    print("REPORTE DE LIMPIEZA - TELEMETRÍA SOLAR")
    print("=" * 55)
    print(f"Filas iniciales en archivo crudo : {initial_rows}")
    print(f"Timestamps inválidos eliminados  : {invalid_ts}")
    print(f"Filas duplicadas eliminadas      : {duplicates_removed}")
    print(f"Lecturas negativas corregidas    : {negative_power_count} (power_w), {negative_irr_count} (irradiance)")
    print("Valores nulos interpolados       :")
    for col, count in nulls_before.items():
        print(f"  - {col:<18}: {count}")
    print("-" * 55)
    print(f"Filas finales en dataset limpio  : {len(df)}")
    print(f"Archivo guardado en              : {clean_path}")
    print("=" * 55)

    return df


if __name__ == "__main__":
    RAW_FILE = Path("data/solar_telemetry_raw.csv")
    CLEAN_FILE = Path("data/solar_telemetry_clean.csv")
    clean_solar_telemetry(RAW_FILE, CLEAN_FILE)
