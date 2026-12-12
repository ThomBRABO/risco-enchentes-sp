# risco-enchentes-sp

Ferramenta em Python para estimativa probabilística de risco de inundação fluvial a partir de endereços na bacia hidrográfica do Córrego Pirajuçara (Região Metropolitana de São Paulo), combinando geoprocessamento com o modelo topográfico **HAND** (*Height Above Nearest Drainage*), distribuição de valores extremos de **Gumbel** e simulação de **Monte Carlo**.

---

## Como funciona

1. **Extração Topográfica (`le_hand_pirajucara.py`):**
   - Geocodifica o endereço informado via Nominatim (`EPSG:4674` / SIRGAS 2000) e reprojeta as coordenadas para `EPSG:31983` (SIRGAS 2000 / UTM zona 23S).
   - Consulta o pixel correspondente no raster `HAND_pirajucara.tif` — gerado previamente no QGIS via **WhiteboxTools** a partir do MDE **ANADEM** (resolução espacial de 30 m) — retornando a diferença de cota vertical entre o terreno e a drenagem mais próxima.

2. **Modelagem Probabilística (`gumbel_montecarlo.py`):**
   - Ajusta os parâmetros de posição (μ) e escala (β) da distribuição de **Gumbel** a partir de dois níveis d'água de referência associados a dois Tempos de Retorno (TR).
   - Executa uma simulação de **Monte Carlo** (n = 10.000 realizações) somando uma perturbação gaussiana (σ_MDE = 1,0m) ao valor de HAND lido no pixel para propagar a incerteza altimétrica do MDE.
   - Calcula a probabilidade anual média de excedência, a probabilidade acumulada em 10 anos e o Tempo de Retorno (TR) crítico associado ao endereço.

---

## Estrutura do Projeto

```text
risco-enchentes-sp/
├── main.py                  # Ponto de entrada: integra geocodificação e cálculo de risco
├── le_hand_pirajucara.py    # Geocodificação, reprojeção UTM e leitura do raster HAND
├── gumbel_montecarlo.py     # Calibração de Gumbel e simulação de Monte Carlo
├── HAND_pirajucara.tif      # Raster HAND da bacia do Pirajuçara (EPSG:31983)
└── README.md

---

## Como executar

Clone o repositório, crie o ambiente virtual, instale as dependências e execute o script principal:

```bash
git clone https://github.com/ThomBRABO/risco-enchentes-sp.git
cd risco-enchentes-sp/programa
python3 -m venv venv
source venv/bin/activate
pip install numpy rasterio pyproj geopy
python3 main.py
```

### Exemplo de saída

```text
digite o endereço: r padre justino 694, butanta, sao paulo
{'endereco_encontrado': 'Rua Padre Justino, Caxingui, Butantã, São Paulo, Região Sudeste, 05580-095, Brasil', 'lat': -23.5721944, 'lon': -46.7177598, 'x_utm': 324694.12, 'y_utm': 7392085.06, 'hand_m': 6.02, 'mu_calibrado': 0.992, 'beta_calibrado': 0.567, 'prob_anual_pct': 0.07, 'prob_10anos_pct': 0.7, 'tr_critico_anos': 1420.37}
```
---

## Limitações e Próximos Passos

O modelo atual estima a probabilidade de inundação por extravasamento de calha em escala de bacia, mas possui limitações conhecidas que orientam as próximas etapas do projeto:

- **Resolução espacial do terreno:** Substituir o MDE ANADEM (30 m) pelo MDT gerado por LiDAR da Prefeitura de São Paulo (2022, resolução de 2 m), aumentando a precisão altimétrica.
- **Abrangência geográfica:** Expandir o processamento do raster HAND para cobrir todo o município de São Paulo, e não apenas a bacia do Pirajuçara.
- **Calibração regionalizada:** Ajustar os parâmetros da distribuição de Gumbel localmente a partir das manchas históricas de inundação do córrego mais próximo ao endereço ao invés de um ajuste único
- **Escoamento superficial e microdrenagem:** O HAND captura a elevação relativa à rede de drenagem principal, não modelando alagamentos pontuais causados por insuficiência de galerias pluviais ou enxurradas em encostas íngremes (que podem ser atenuadas incorporando um raster de declividade).
