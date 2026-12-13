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

🧹 Tratamento e Qualidade de Dados (src/clean_data.py)
Deduplicação temporal: Remoção de 6 registros duplicados para garantir continuidade horária exata (30 dias × 24 h = 720 registros).

Restrição física de não-negatividade: Correção de 10 leituras negativas noturnas de potência (ruído de offset de sensor) para 0,0 W.

Interpolação linear: Preenchimento de 16 valores ausentes (NaN) preservando a suavidade da curva diurna de irradiância e temperatura.

🔬 Modelagem Física e Resultados Obtidos (src/analyze_efficiency.py)
Para o regime ativo diurno (G > 50 W/m²), a eficiência instantânea de conversão foi calculada pela relação física:

η = [ Pelétrica / (G × A) ] × 100

Métrica / Indicador,Valor Obtido,Interpretação Física
Energia Total Acumulada (30 dias),87.65 kWh,Integração horária da potência ativa gerada
Geração Média Diária,2.92 kWh/dia,Produtividade média diária do módulo
Potência Pico Registrada,403.33 W,Máxima geração sob alta irradiância
Eficiência Fotovoltaica Média (η),20.18 %,Rendimento médio em operação real (G > 50 W/m²)
Temperatura Máxima do Módulo,47.9 °C,Pico térmico atingido em horário de alta radiação
Correlação Irradiância × Potência (r),0.9956,Forte dependência linear com o fluxo radiativo incidente
Correlação Temp. Módulo × Eficiência (r),-0.5671,Correlação negativa confirmando perda térmica
Coeficiente Térmico Empírico (γ),-0.539 %/°C,Queda relativa de eficiência acima de 25 °C (STC)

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
