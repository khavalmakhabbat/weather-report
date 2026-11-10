# weather-report
# Climate change in four cities, 1991-2025

[YOUR WORDS: 2-3 sentences. Why you chose this topic and these four cities (Milan, Astana, Lisbon, Dubai), and the question you wanted to answer.]

**Question:** how much have the four cities warmed since 1991, in which season or kind of weather is the change largest, and do rainfall and the contrast between summer and winter change too?

## Data

Daily maximum and minimum temperature and precipitation for 1991-2025, downloaded from the [Open-Meteo Historical Weather API](https://open-meteo.com/en/docs/historical-weather-api) (no API key needed). The data are reanalysis values on a grid, not measurements of a weather station.

## Project structure

```
weather-report/
├── app.py                  # Streamlit dashboard
├── notebooks/
│   └── 01_explore.ipynb    # step-by-step analysis, findings and conclusions
├── weather_report/         # the package with all the logic
│   ├── data.py             # download, cache (CSV) and prepare the data
│   ├── analysis.py         # yearly and seasonal statistics, trends
│   └── plots.py            # functions that return matplotlib figures
├── results/
│   └── summary.csv         # one row per city, one column per indicator
├── data/                   # downloaded CSV files (not in the repository)
└── requirements.txt
```

## Installation

Requires Python 3.10 or newer.

```bash
git clone https://github.com/khavalmakhabbat/weather-report.git
cd weather-report
python -m venv .venv
source .venv/bin/activate        # on Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Usage

**Notebook:**

```bash
jupyter lab
```

Open `notebooks/01_explore.ipynb` and run all cells.

**Dashboard:**

```bash
streamlit run app.py
```

The first run downloads the data of each city and saves it in `data/` (internet connection needed); later runs read the files from disk.

## Methods

- **Daily mean temperature** is approximated as the average of the daily maximum and minimum.
- **Anomaly** of a year = its mean temperature minus the average of 1991-2020 in the same city.
- **Trend** = slope of a linear fit (`scipy.stats.linregress`), shown in units per decade, with its p-value.
- **Seasons:** winter is December-February, and December belongs to the winter of the following year.
- **Extreme days:** hot days (maximum above 30 °C), frost days (minimum below 0 °C), heavy rain days (at least 20 mm), dry days (below 1 mm).
- **Continentality:** mean temperature of the warmest month minus the coldest month of each year.

## Main findings

| City | Warming per decade | Hot days per year (>30 °C), 1991-2000 to 2016-2025 |
|---|---|---|
| Milan | +0.71 °C | 20 to 36 |
| Astana | +0.43 °C | 15 to 16 |
| Lisbon | +0.39 °C | 9 to 30 |
| Dubai | +0.31 °C | 233 to 236 |

- All four cities warmed significantly. Milan warms fastest.
- Winters do not warm faster than summers: Milan and Lisbon warm most in summer and autumn. In Astana, spring warms most, and the winter trend is not significant because winters vary a lot between years.
- Heavy rain days did not change in any city, but Milan became wetter (more rainy days).
- Continentality did not change in any city.

[YOUR WORDS: 2-3 sentences about what surprised you, or which hypothesis did not hold and why.]

## Limitations

- Reanalysis data on a grid is not the same as station data.
- A linear trend depends on the chosen period, and many comparisons were made, so p-values close to 0.05 are weak evidence.
- The fixed 30 °C threshold does not suit Dubai (more than 230 hot days a year).

## Use of an LLM

[YOUR WORDS: say honestly how you used an LLM (Claude) and what you did yourself. Example: "I used an LLM as an assistant for explanations, for the project structure and for drafts of parts of the code. I ran and checked all the code, I simplified it so it matches what we saw in the lectures, and I can explain it. The choice of cities, thresholds and hypotheses, and the interpretation of the results, are mine."]
