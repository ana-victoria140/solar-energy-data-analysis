# ☀️ Solar Energy Telemetry & Photovoltaic Efficiency Analysis
### Análise de Telemetria Solar e Eficiência Fotovoltaica

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white)](https://www.python.org/)
[![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-150458?logo=pandas&logoColor=white)](https://pandas.pydata.org/)
[![NumPy](https://img.shields.io/badge/NumPy-Scientific%20Computing-013243?logo=numpy&logoColor=white)](https://numpy.org/)
[![Matplotlib](https://img.shields.io/badge/Matplotlib-Visualization-11557c)](https://matplotlib.org/)

🌐 **Idioma / Language:** [🇧🇷 Português](#português) | [🇺🇸 English](#english)

---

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
