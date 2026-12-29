"""Download the survey file and save the India answers to data/.

You only need this to rebuild the data: the India extract is already in data/.
Source: Stack Overflow Developer Survey 2024 (ODbL 1.0), in the smaller copy
published by the TidyTuesday project. The commit is fixed so the file can't change.
"""
from pathlib import Path

import pandas as pd

COMMIT = "16d1730d725ebda7d60573a4732284675c8b2447"
BASE = (
    "https://raw.githubusercontent.com/rfordatascience/tidytuesday/"
    f"{COMMIT}/data/2024/2024-09-03/"
)
COLUMNS = [
    "response_id", "main_branch", "country", "currency", "comp_total",
    "years_code_pro", "dev_type", "org_size", "remote_work", "ed_level",
]


def main():
    out = Path(__file__).parent / "data"
    out.mkdir(exist_ok=True)
    survey = pd.read_csv(
        BASE + "stackoverflow_survey_single_response.csv", usecols=COLUMNS
    )
    india = survey.loc[survey["country"] == "India", COLUMNS]
    india.to_csv(out / "india_2024.csv", index=False)
    labels = pd.read_csv(BASE + "qname_levels_single_response_crosswalk.csv")
    labels = labels[labels["qname"].isin(COLUMNS)]
    labels.to_csv(out / "labels.csv", index=False)
    print(f"{len(survey):,} answers worldwide, {len(india):,} from India saved")


if __name__ == "__main__":
    main()
