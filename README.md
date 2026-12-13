# ☀️ Solar Energy Telemetry & Photovoltaic Efficiency Analysis
### Análise de Telemetria Solar e Eficiência Fotovoltaica

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white)](https://www.python.org/)
[![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-150458?logo=pandas&logoColor=white)](https://pandas.pydata.org/)
[![NumPy](https://img.shields.io/badge/NumPy-Scientific%20Computing-013243?logo=numpy&logoColor=white)](https://numpy.org/)
[![Matplotlib](https://img.shields.io/badge/Matplotlib-Visualization-11557c)](https://matplotlib.org/)

🌐 **Idioma / Language:** [🇧🇷 Português](#português) | [🇺🇸 English](#english)


## Português

### 📌 Visão Geral do Projeto
Este projeto implementa um pipeline completo de **engenharia de dados e análise física aplicada** sobre séries temporais de telemetria de um sistema fotovoltaico (**A = 2,0 m²**) ao longo de 30 dias de operação horária.

O fluxo combina boas práticas de limpeza de dados de sensores (*data cleaning*) com modelagem física de conversão fotovoltaica, quantificando o impacto da irradiância solar (**G**) e da temperatura de operação do módulo (**T<sub>mod</sub>**) sobre a potência elétrica gerada (**P**) e a eficiência instantânea (**η**).

### ⚙️ Arquitetura e Pipeline

```text
solar-energy-data-analysis/
├── data/
│   ├── solar_telemetry_raw.csv        # Dados brutos com ruídos de sensor (726 registros)
│   └── solar_telemetry_clean.csv      # Série temporal tratada e validada (720 registros)
├── src/
│   ├── generate_sample_data.py        # Simulação de telemetria + injeção de anomalias
│   ├── clean_data.py                  # Pipeline de auditoria e limpeza física/estatística
│   └── analyze_efficiency.py          # Cálculo de eficiência, regressão térmica e gráficos
├── output/
│   ├── power_vs_irradiance.png        # Dispersão Potência vs. Irradiância por Temperatura
│   ├── thermal_efficiency_profile.png # Perfil de degradação térmica da eficiência
│   └── summary_metrics.csv            # Indicadores físicos e estatísticos consolidados
├── requirements.txt
└── README.md
```

🧹 Tratamento e Qualidade de Dados (src/clean_data.py)
Deduplicação temporal: Remoção de 6 registros duplicados para garantir continuidade horária exata (30 dias × 24 h = 720 registros).

Restrição física de não-negatividade: Correção de 10 leituras negativas noturnas de potência (ruído de offset de sensor) para 0,0 W.

Interpolação linear: Preenchimento de 16 valores ausentes (NaN) preservando a suavidade da curva diurna de irradiância e temperatura.

🔬 Modelagem Física e Resultados Obtidos (src/analyze_efficiency.py)
Para o regime ativo diurno (G > 50 W/m²), a eficiência instantânea de conversão foi calculada pela relação física:

η = [ Pelétrica / (G × A) ] × 100

| Métrica / Indicador | Valor Obtido | Interpretação Física |
| :--- | :---: | :--- |
| **Energia Total Acumulada (30 dias)** | `87.65 kWh` | Integração horária da potência ativa gerada |
| **Geração Média Diária** | `2.92 kWh/dia` | Produtividade média diária do módulo |
| **Potência Pico Registrada** | `403.33 W` | Máxima geração sob alta irradiância |
| **Eficiência Fotovoltaica Média (η)** | `20.18 %` | Rendimento médio em operação real (G > 50 W/m²) |
| **Temperatura Máxima do Módulo** | `47.9 °C` | Pico térmico atingido em horário de alta radiação |
| **Correlação Irradiância × Potência (r)** | `0.9956` | Forte dependência linear com o fluxo radiativo incidente |
| **Correlação Temp. Módulo × Eficiência (r)** | `-0.5671` | Correlação negativa confirmando perda térmica |
| **Coeficiente Térmico Empírico (γ)** | `-0.539 %/°C` | Queda relativa de eficiência acima de 25 °C (STC) |

📊 Visualizações Geradas
1. Potência Elétrica vs. Irradiância Solar (Efeito Térmico)
A dispersão evidencia a proporcionalidade direta entre irradiância e potência, enquanto o gradiente de cor mostra que, para um mesmo nível de irradiância, temperaturas mais elevadas do módulo reduzem a potência entregue.

2. Degradação Térmica da Eficiência Fotovoltaica
A regressão linear sobre os pontos diurnos quantifica o coeficiente de temperatura empírico (γ) em relação à condição padrão de teste (STC, 25 °C), comportamento característico de células de silício cristalino.

🚀 Como Executar Localmente
git clone [https://github.com/ana-victoria140/solar-energy-data-analysis.git](https://github.com/ana-victoria140/solar-energy-data-analysis.git)
cd solar-energy-data-analysis
pip install -r requirements.txt
python src/generate_sample_data.py
python src/clean_data.py
python src/analyze_efficiency.py

```

---

## English

📌 Project Overview
This project implements an end-to-end data engineering and applied physics pipeline on hourly telemetry time-series data from a photovoltaic (PV) module (A = 2.0 m²) over a 30-day operating period.

The workflow combines sensor data-cleaning best practices with physical PV conversion modeling, quantifying how solar irradiance (G) and module operating temperature (Tmod) govern electrical power output (P) and instantaneous conversion efficiency (η).

### ⚙️ Repository Structure

```text
solar-energy-data-analysis/
├── data/
│   ├── solar_telemetry_raw.csv        # Raw telemetry with injected sensor anomalies (726 rows)
│   └── solar_telemetry_clean.csv      # Cleaned and validated hourly time series (720 rows)
├── src/
│   ├── generate_sample_data.py        # Telemetry simulation + realistic anomaly injection
│   ├── clean_data.py                  # Data auditing and physical/statistical cleaning pipeline
│   └── analyze_efficiency.py          # PV efficiency modeling, thermal regression, and plots
├── output/
│   ├── power_vs_irradiance.png        # Power vs. Irradiance scatter colored by module temp
│   ├── thermal_efficiency_profile.png # Thermal efficiency degradation profile & regression
│   └── summary_metrics.csv            # Consolidated physical and statistical metrics
├── requirements.txt
└── README.md
```

🧹 Data Cleaning & Quality Pipeline (src/clean_data.py)
Timestamp deduplication: Removes 6 duplicate entries to restore strict hourly continuity (30 days × 24 h = 720 records).

Non-negativity physical constraint: Resets 10 negative nighttime power readings (sensor offset drift) to 0.0 W.

Linear interpolation: Imputes 16 isolated missing values (NaN) while preserving the physical continuity of diurnal irradiance and temperature curves.

🔬 Physical Modeling & Key Findings (src/analyze_efficiency.py)
Under active daylight conditions (G > 50 W/m²), instantaneous conversion efficiency is computed via:

η = [ Pelectrical / (G × A) ] × 100

| Metric / Indicator | Value | Physical Interpretation |
| :--- | :---: | :--- |
| **Total Accumulated Energy (30d)** | `87.65 kWh` | Hourly integration of active electrical power |
| **Average Daily Yield** | `2.92 kWh/day` | Mean daily energy output of the PV module |
| **Peak Recorded Power** | `403.33 W` | Maximum power output under peak irradiance |
| **Mean PV Efficiency (η)** | `20.18 %` | Average operating efficiency (G > 50 W/m²) |
| **Max Module Temperature** | `47.9 °C` | Thermal peak reached during high-irradiance hours |
| **Irradiance × Power Correlation (r)** | `0.9956` | Strong linear dependence on incident solar flux |
| **Module Temp × Efficiency Correlation (r)** | `-0.5671` | Negative correlation confirming thermal losses |
| **Empirical Temp. Coefficient (γ)** | `-0.539 %/°C` | Relative efficiency drop above 25 °C (STC) |

📊 Generated Visualizations
1. Electrical Power vs. Solar Irradiance (Thermal Effect)
The scatter plot highlights the direct proportionality between irradiance and output power, while the color gradient reveals that higher module temperatures reduce delivered power at any given irradiance level.

2. Thermal Degradation of Photovoltaic Efficiency
Linear regression across daylight observations estimates the empirical temperature coefficient (γ) relative to Standard Test Conditions (STC, 25 °C), matching the expected physical behavior of crystalline silicon solar cells.

git clone [https://github.com/ana-victoria140/solar-energy-data-analysis.git](https://github.com/ana-victoria140/solar-energy-data-analysis.git)
cd solar-energy-data-analysis
pip install -r requirements.txt
python src/generate_sample_data.py
python src/clean_data.py
python src/analyze_efficiency.py

## 👩‍🔬 Autora / Author
**Ana Victoria Fossa** — Engenharia Física (UNILA) | Python • Data Analysis • Applied Physics  
[LinkedIn](https://www.linkedin.com/in/victoriaf1999/) • [GitHub](https://github.com/ana-victoria140) • [Credly](https://www.credly.com/users/ana-victoria-fossa)
