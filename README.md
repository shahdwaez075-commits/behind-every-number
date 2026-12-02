# Behind Every Number, a Human
### خلف كل رقم إنسان — Palestine: The Cause in Numbers

> Every number here once had a name, a home, and a tomorrow it never reached.
> 74,702 is not a statistic — it is 74,702 worlds that ended.

DEPI (Digital Egypt Pioneers Initiative) graduation project — a Power BI dashboard that follows the Palestinian cause through open data, from the 1948 refugees to what Gaza needs today.

![Welcome page](docs/design/Welcome_Behind_Every_Number.png)

## The story (8 chapters)
| # | Chapter | Main question |
|---|---------|---------------|
| 01 | The People | Who are the Palestinians and where do they live? |
| 02 | The Land | How much was destroyed in Gaza and demolished in the West Bank? |
| 03 | Lives Lost | Who was killed — children, women, medics, journalists, people waiting for food? |
| 04 | Displacement | How many were forced from their homes, and how often? |
| 05 | Daily Life | How did food prices and hunger (IPC) change? |
| 06 | Aid | What entered Gaza, through which crossing, from which donors? |
| 07 | Economy | What happened to GDP, inflation and unemployment? |
| 08 | What Gaza Needs | A model comparing food needs with what actually arrived |

## Repository structure
```
dashboard/        Power BI file (palestine_project.pbix), page backgrounds, theme, map
model/tmdl/       TMDL scripts: 138 DAX measures + helper tables
data/             Clean combined dataset (palestine_project_all_data.xlsx)
notebooks/        Python cleaning and ML notebooks
sql/              SQL scripts
docs/design/      Full dashboard design (Arabic + English PDFs)
docs/team-guides/ Page-by-page build guides
```

## Data sources (all open)
PCBS · UNRWA · OCHA · UNOSAT · Gaza Ministry of Health · WFP · IPC · IDMC · UN2720 mechanism · World Bank · ILO

## Model
- Star schema: 37 tables, 45 relationships, 138 measures (in `_Measures`, grouped by chapter)
- ML: ARIMA price counterfactual ("what would prices be without war"), and a food need-vs-delivered gap model

## Team workflow
- Only the project lead updates `dashboard/palestine_project.pbix` (binary files cannot be merged).
- Team members upload their work as a separate file, e.g. `dashboard/team1_people_economy.pbix`.
