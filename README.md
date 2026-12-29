# What moves a developer's pay in India?

An analysis of 1,314 developers in India from the Stack Overflow Developer Survey 2024: SQL for joins and medians, pandas for cleaning, and a regression model tested against simple guesses.

## What came out

### Experience

Median pay goes from **₹6.2 lakh** at 0 to 1 year to **₹32 lakh** at 10 to 14 years.

<p align="center">
  <img src="charts/pay_by_experience.png" alt="Median pay and middle half of each group by years of experience, rising from 6.2 lakh at 0 to 1 year to 40 lakh at 15 or more" width="600">
</p>

### Company size

Bigger companies pay more: **₹8.4 lakh** at 1 to 19 people, **₹24 lakh** at 10,000 or more (medians).

<p align="center">
  <img src="charts/pay_by_company_size.png" alt="Median pay by company size, from 8.4 lakh at 1 to 19 people to about 25 lakh at 1,000 people or more" width="600">
</p>

### Role

Alike in the other details, data scientists and ML specialists report about **70% more** than full-stack developers. Only 30 people are behind that, so the range is 36% to 118%. The chart shows plain medians, which don't adjust for experience or anything else.

<p align="center">
  <img src="charts/pay_by_role.png" alt="Median pay by role with 95% intervals, from 12 lakh for full-stack developers to 51.5 lakh for engineering managers" width="600">
</p>

### Guessing pay

Pay is hard to predict. On 263 people the models had never seen:

| Model | R² (log pay) | Typical miss |
|---|---|---|
| Same median guess for everyone | -0.03 | 60% |
| Experience only | 0.31 | 45% |
| Experience, company size, role, work mode, education | 0.40 | 41% |

<p align="center">
  <img src="charts/guess_vs_real.png" alt="Scatter plot of the full model's guess against real pay for 263 people, widely spread around the perfect-guess line" width="500">
</p>

## How it works

1. `get_data.py` fetches the survey and keeps the answers from India. The result is already in `data/`.
2. `analysis.ipynb` loads it into SQLite, joins the codes to their labels, cleans pay, draws the charts and tests the models.

The cleaning decision that matters most: 36 people typed yearly pay between 1 and 99, probably meaning lakhs. They were dropped, because the data can't prove what they meant. Other cleaning limits give almost the same model results (section 7).

## Run it

```
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
jupyter lab analysis.ipynb
```

Tested on Python 3.13. Then choose Run > Run All Cells.

## Limits

Self-reported pay before tax, from May 2024, from people who visit Stack Overflow and chose to answer. The results show what goes together, not what causes what. City and employer are not in the file.

## Data and credit

Data: *Stack Overflow Developer Survey 2024*, Stack Exchange Inc., under the [Open Database License 1.0](https://opendatacommons.org/licenses/odbl/1-0/). `data/india_2024.csv` is an extract of it, under the same licence. It was taken from the smaller copy curated by Havisha Khurana for [TidyTuesday](https://github.com/rfordatascience/tidytuesday/tree/main/data/2024/2024-09-03).

Maintained by Subhojit Sarkar.
