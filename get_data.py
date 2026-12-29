from pathlib import Path

import pandas as pd

URL = (
    "https://github.com/StackExchange/Survey/raw/refs/heads/main/"
    "packages/archive/2026/survey_results_public.csv"
)
COLUMNS = [
    "ResponseId", "CodeMain", "Employment", "Country", "Currency", "Compensation",
    "WorkExp", "Role", "OrgSize", "WorkSetting", "Education",
]


def main():
    out = Path(__file__).parent / "data"
    out.mkdir(exist_ok=True)
    survey = pd.read_csv(URL, usecols=COLUMNS)
    india = survey.loc[survey["Country"] == "India", COLUMNS]
    india.to_csv(out / "india_2026.csv", index=False)
    print(f"{len(survey):,} answers worldwide, {len(india):,} from India saved")


if __name__ == "__main__":
    main()
