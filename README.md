<div align="center">

# Behind Every Number, a Human
### Palestine: The Cause in Numbers

**ITC · DEPI (Digital Egypt Pioneers Initiative) Graduation Project 2026 · Data Analysis Track**

![Power BI](https://img.shields.io/badge/Power%20BI-Dashboard-F2C811?logo=powerbi&logoColor=black)
![Python](https://img.shields.io/badge/Python-pandas-3776AB?logo=python&logoColor=white)
![SQL Server](https://img.shields.io/badge/SQL%20Server-Star%20Schema-CC2927?logo=microsoftsqlserver&logoColor=white)
![DAX](https://img.shields.io/badge/DAX-Measures-007A3D)
![Open Data](https://img.shields.io/badge/Data-11%20open%20sources-161514)

> *Every number here once had a name, a home, and a tomorrow it never reached.*
> *74,702 is not a statistic. It is 74,702 worlds that ended.*

[🌐 Story website](https://behind-every-2d754.web.app) ·
[🎬 Video (3 min)](https://drive.google.com/file/d/1mCeBVH2htfNniG3pcSnbJ2iWJjX-wY40/view) ·
[▶️ Dashboard demo](deliverables/Power_BI_Dashboard_Demo.mp4) ·
[🖼️ Infographic](https://drive.google.com/file/d/1Vn3Xa6fGgTflwuSd5o4vsPSavMjlbz-r/view) ·
[📊 Presentation](https://drive.google.com/file/d/17OgxIUdEeU8jPU8Ej0K36ehVFkmq6Sf7/view) ·
[📘 Booklet](https://drive.google.com/file/d/1EcYjeszWSpqKEQIFLLVINv4mTi_-XUFV/view)

</div>

---

![Project infographic](deliverables/Infographic_Behind_Every_Number.png)

## About the project

Data about Palestine is published by many organisations, but it is scattered across formats, dates and place codes, and it is usually read as totals. This project collects **11 open sources covering 1960 to 2026**, cleans them with **Python and SQL Server**, and joins them in **one Power BI star-schema model**.

The result is an interactive dashboard that tells the story in **eight chapters**, from refugees and land to aid and the economy, and ends with one measurable question: **what does Gaza need?**

## The story: 8 chapters

| # | Chapter | The question it answers |
|---|---------|-------------------------|
| 01 | **The People** | Who are the Palestinians, and where do they live? |
| 02 | **The Land** | How much was destroyed in Gaza and demolished in the West Bank? |
| 03 | **Lives Lost** | Who was killed: children, women, medics, journalists, people waiting for food? |
| 04 | **Displacement** | How many were forced from their homes, and how often? |
| 05 | **Daily Life** | How did food prices and hunger (IPC) change? |
| 06 | **Aid** | What entered Gaza, through which crossing, and from which donors? |
| 07 | **Economy** | What happened to GDP, inflation and unemployment? |
| 08 | **What Gaza Needs** | Food need compared with what actually arrived, with a family calculator |

## The dashboard

The Power BI report has a welcome page, an overview and one page per chapter. Every page has filters (year, governorate, Gaza / West Bank), so the numbers change with the selection. Each number below is the value shown in the screenshot.

![Welcome page](images/00_welcome.png)

### Overview: the whole story on one page
![Overview](images/00_overview.png)
Eight headline numbers, a timeline from 1948 to November 2026, and the size of the model: **44 tables, 49 relationships, 255 measures, 11 sources, 1960–2026**.

### 01 · The People
![The People](images/01_the_people.png)
**5.88M** Palestinians in 2026 (2.41M in Gaza, 3.46M in the West Bank). Gaza has **6,607 people per km²**, and **5.91M** refugees are registered with UNRWA, 5.2× the number in 1960.

### 02 · The Land
![The Land](images/02_the_land.png)
**192,851** structures damaged in Gaza by July 2025 (UNOSAT), **102,067** of them fully destroyed (**52.9%**). **416K** homes destroyed by October 2025, plus **835** mosques. In the West Bank, **15,432** structures demolished since 2009.

### 03 · Lives Lost
![Lives Lost](images/03_lives_lost.png)
**74,702** killed in Gaza as of 16 November 2026, **21,976** of them children. Children and women are **46%** of those killed. **2,615** people were killed while waiting for aid.

### 04 · Displacement
![Displacement](images/04_displacement.png)
**2.04M** internally displaced at the end of 2025. Displaced people were **36.2%** of the population in 2024, up from about 4% before the war. There were **3.44M** displacement movements in 2023, **1.54** moves per Gaza resident.

### 05 · Daily Life
![Daily Life](images/05_daily_life.png)
A family's food cost reached **9.9×** the pre-war price in July 2025, while the West Bank stayed close to normal. **100%** of Gaza was in food crisis or worse (IPC 3+), and **30.4%** was in famine in February 2024. The machine learning model compares real prices with the price expected without the war.

### 06 · Aid
![Aid](images/06_aid.png)
**50,059** trucks entered Gaza from October 2023 to January 2025: **76.7%** food and only **3.4%** medical. **33** donor countries, with Egypt first. For **2 months**, March and April 2025, no aid entered at all.

### 07 · Economy
![Economy](images/07_economy.png)
GDP fell **22.9%** in 2024, the largest drop in the series. Life expectancy fell to **65.2** years in 2023. Youth unemployment is about **41%**.

### 08 · What Gaza Needs
![What Gaza Needs](images/08_what_gaza_needs.png)
Gaza received only **44%** of the food it needed (WFP need, 34-month average), a gap of **1.17M tonnes**, or about **81K** more food trucks. The family calculator shows the monthly food cost and needs of a family of any size: a family of six paid **285 ILS** before the war, **2,803 ILS** in July 2025 and **308 ILS** in July 2026. The model ranks what to send first: **eggs, sugar, tea**.

## Dashboard demo

A full walkthrough of the Power BI dashboard, page by page, ending with the family calculator in *What Gaza Needs*:
**[▶️ Watch the dashboard demo](deliverables/Power_BI_Dashboard_Demo.mp4)** (about 4.5 minutes)

## Key findings

| Finding | Value |
|---------|-------|
| Killed in Gaza | **74,702**, of them **21,976 children** |
| Aid trucks that entered Gaza (Oct 2023 – Jan 2025) | **50,059** |
| Food trucks / medical trucks | **38,390 (76.7%)** / **1,692 (3.4%)** |
| Months with no aid at all | **2** (March and April 2025) |
| Share of Gaza's food need delivered | **44%** |

## How it works

```
11 open sources  →  Python ETL (pandas)  →  SQL Server  →  Power BI star schema  →  8-chapter dashboard
                                              │
                                              └→  Models: ARIMA price forecast · governorate clustering · need-vs-delivered gap (DAX)
```

### Models
| Model | Method | What it shows |
|-------|--------|---------------|
| **Prices without the war** (ML) | ARIMA, ETS and Gradient Boosting on pre-war WFP prices | What food would cost if the war had not happened |
| **Governorate clusters** (ML) | K-Means and Ward, checked with the silhouette score | Governorates grouped by level of impact |
| **Need vs delivered** (DAX) | WFP daily need per person compared with food tonnes delivered | How much of Gaza's food need actually arrived |

### Tech stack
| Layer | Tools |
|-------|-------|
| Data cleaning | Python, pandas, NumPy, OpenPyXL, Jupyter |
| Storage and queries | SQL Server, SQLAlchemy |
| Machine learning | statsmodels, scikit-learn |
| Model and dashboard | Power BI, DAX, TMDL |
| Collaboration and web | GitHub, Firebase |

## Data sources (all free and open)

| Source | What we used |
|--------|--------------|
| PCBS | Population and census estimates by governorate |
| UNRWA | Registered refugees by host country |
| UNOSAT | Satellite damage assessment of Gaza |
| OCHA | West Bank demolitions, casualties, settler attacks |
| Gaza Ministry of Health | Casualties by group |
| IDMC | Internal displacement |
| WFP | Market food prices |
| IPC | Hunger phases |
| UN2720 mechanism | Aid trucks, crossings, cargo |
| World Bank | GDP, inflation, poverty |
| ILO | Unemployment |

Most files were downloaded through the [Humanitarian Data Exchange (HDX)](https://data.humdata.org).

## Repository structure

```
deliverables/                 Presentation, booklet, infographic and submission form
Palestine Project Final.pbit  Power BI template of the final dashboard
dashboard/                    Power BI team files, theme and governorate map
model/tmdl/                   TMDL scripts: DAX measures and helper tables
data/                         Clean combined dataset
notebooks/                    Python cleaning, pipeline and ML notebooks
sql/                          SQL analysis queries
backgrounds/                  Page backgrounds of the dashboard
docs/                         Design documents and team guides
images/                       Screenshots of the dashboard pages
```

### How to open the dashboard
1. Install **Power BI Desktop**.
2. Open `Palestine Project Final.pbit`.
3. If Power BI asks for the data file, choose `data/palestine_project_all_data.xlsx`.

## Team

| Name | Role |
|------|------|
| **Shahd Zakaria** | Team Leader · Data Analyst |
| **Kerolos Mansour** | Data Analyst |
| **Jana Adel** | Power BI Developer |
| **Dr. Mohamed Kharboush** | Supervisor |

## Acknowledgements

Thank you to **Dr. Mohamed Kharboush** for supervising us throughout the training, **Ayman** for helping build the story website, **Eng. Sara** for our project discussion, **Digital Egypt Pioneers (DEPI)** for this opportunity, and **ITC**.

<div align="center">

---

**Behind every number, there is a human story that deserves to be seen, understood and remembered.**

🇵🇸

</div>
