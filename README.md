# GreenPulse-NP

Predviđanje koncentracije sitnih čestica **PM2.5** (µg/m³) na stanicama za merenje kvaliteta vazduha u državi São Paulo (Brazil), na osnovu drugih zagađivača (NO2, CO, SO2, O3), vremenskih uslova (temperatura, vlažnost, kiša, vetar), stanice i meseca.

## Podaci

- **Kvalitet vazduha:** [SP Air Quality](https://www.kaggle.com/datasets/amandalk/sp-air-quality) (Kaggle). Ima 3.445.260 satnih merenja sa 62 stanice iz perioda 2013–2020.
- **Vreme:** [Open-Meteo Historical Weather API](https://open-meteo.com/en/docs/historical-weather-api), model `era5_seamless`. Skida ga `02_klima.ipynb`.
- **Koordinate stanica:** R paket [qualR](https://docs.ropensci.org/qualR/reference/cetesb_aqs.html) (CETESB QUALAR).

Podaci se ne nalaze u repozitorijumu (folder `data/` je u `.gitignore`), nego se skidaju prema uputstvu ispod.

## Pokretanje

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

python preuzmi_podatke.py   # dataset -> data/raw/sp_air_quality.csv
jupyter lab
```

Notebook-ove pokrenuti **redom** iz foldera `notebooks/`:

| Notebook | Šta radi |
|---|---|
| `01_EDA.ipynb` | Istraživanje podataka: prazna polja, raspodela PM2.5, mesec i stanica, korelacije |
| `02_klima.ipynb` | Skida vremenske podatke i spaja ih sa merenjima. Pravi `data/processed/sp_air_quality_klima.csv` |
| `03_preprocessing.ipynb` | Popunjavanje praznih polja, One-Hot, skaliranje, Pipeline i ColumnTransformer |
| `04_modeli.ipynb` | Linearna regresija, stablo odlučivanja i Random Forest |
| `05_boosting_stacking.ipynb` | Boosting, tuning (RandomizedSearchCV) i stacking |
| `06_redukcija_dimenzionalnosti.ipynb` | PCA i selekcija kolona |
| `07_evaluacija.ipynb` | Intervali poverenja, analiza grešaka, važnost kolona i završni zaključak |

`02_klima` mora da se pokrene pre `03`–`07`, a `05` pre `07`. Prvo skidanje vremena traje oko 10 minuta, jer Open-Meteo ograničava broj zahteva. Posle toga se koriste sačuvani fajlovi iz `data/raw/klima/`.

## Rezultati

Trening su merenja pre 2019, a test merenja od 2019. MAE i RMSE su u µg/m³ (manje je bolje), a R² je deo razlika u PM2.5 koji model objašnjava (više je bolje).

| Model | MAE | RMSE | R² |
|---|---|---|---|
| Glupi pogađač (prosek iz treninga) | 11,13 | 14,07 | −0,03 |
| Stablo odlučivanja | 9,44 | 13,34 | 0,08 |
| Linearna regresija | 7,44 | 9,63 | 0,52 |
| Random Forest | 6,93 | 9,29 | 0,55 |
| Boosting (posle tuninga) | 6,60 | 8,84 | 0,60 |
| **Stacking** | **6,34** | **8,62** | **0,62** |

Stacking je pouzdano bolji od boostinga: razlika u MAE je 0,25, a 95% interval poverenja je od 0,21 do 0,29 (bootstrap po danima, `07_evaluacija`). Model potcenjuje najjače zagađenje i više greši na stanicama koje nije video u treningu. Detalji i ograničenja su u završnom zaključku u `07_evaluacija.ipynb`.

## Autorke

- **Lamija Nićević**: EDA (`01`), preprocessing (`03`), tuning i stacking (`05`)
- **Džejlana Dupljak**: klima (`02`), modeli (`04`), baseline i boosting (`05`), redukcija dimenzionalnosti (`06`)
