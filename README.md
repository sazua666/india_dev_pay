# What moves a developer's pay in India?

An analysis of 365 developers in India from the Stack Overflow Developer Survey 2026: SQL for filtering and medians, pandas for cleaning, and a regression model tested against simple guesses.

## What came out

### Experience

Median pay goes from **₹8 lakh** at 1 year of work to **₹29 lakh** at 10 to 14 years.

<p align="center">
  <img src="charts/pay_by_experience.png" alt="Median pay and middle half of each group by years of experience, rising from 8 lakh at 1 year to 33 lakh at 15 or more" width="600">
</p>

### Company size

Bigger companies tend to pay more: **₹10 lakh** at 1 to 19 people, **₹29 lakh** at 1,000 to 9,999 and **₹22 lakh** at 10,000 or more (medians).

<p align="center">
  <img src="charts/pay_by_company_size.png" alt="Median pay by company size, from 10 lakh at 1 to 19 people to 29 lakh at 1,000 to 9,999 and 22 lakh at 10,000 or more" width="600">
</p>

### Role

Software architects report the most, **₹36 lakh**, but they also have a median of 14 years of experience. Alike in the other details, no role is clearly different from full-stack developers. The chart shows plain medians, which don't adjust for experience or anything else. Roles with fewer than 20 people, data scientists among them, are grouped as other roles.

<p align="center">
  <img src="charts/pay_by_role.png" alt="Median pay by role with 95% intervals, from 8 lakh for front-end developers to 36 lakh for software architects" width="600">
</p>

### Guessing pay

Pay is hard to predict. On 73 people the models had never seen:

| Model | R² (log pay) | Typical miss |
|---|---|---|
| Same median guess for everyone | -0.01 | 60% |
| Experience only | 0.18 | 48% |
| Experience, company size, role, work mode, education | 0.37 | 39% |

<p align="center">
  <img src="charts/guess_vs_real.png" alt="Scatter plot of the full model's guess against real pay for 73 people, widely spread around the perfect-guess line" width="500">
</p>

## How it works

1. `get_data.py` fetches the survey and keeps the answers from India. The result is already in `data/`.
2. `analysis.ipynb` loads it into SQLite, picks the working developers paid in rupees, cleans pay, draws the charts and tests the models.

The cleaning decision that matters most: 30 people typed yearly pay between 1 and 99, probably meaning lakhs. They were dropped, because the data can't prove what they meant. Other cleaning limits give similar model results (section 7).

## Run it

```
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
jupyter lab analysis.ipynb
```

Tested on Python 3.13. Then choose Run > Run All Cells.

## Limits

Self-reported pay before tax, from 2026, from people who visit Stack Overflow and chose to answer. The results show what goes together, not what causes what. City and employer are not in the file. With 365 people the ranges are wide, and 73 test people is a small test: cross-validation puts the full model's R² nearer 0.30.

## Data and credit

Data: *Stack Overflow Developer Survey 2026*, Stack Exchange Inc., under the [Open Database License 1.0](https://opendatacommons.org/licenses/odbl/1-0/). `data/india_2026.csv` is an extract of it, under the same licence, taken from the [official survey files](https://github.com/StackExchange/Survey/tree/main/packages/archive/2026).

Maintained by Subhojit Sarkar.
