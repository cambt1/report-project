from dataclasses import dataclass
from typing import Optional
import pandas as pd


@dataclass
class RoundMeta:
    survey_round_id: int
    company_name: str
    unit_name: Optional[str]
    survey_round_label: str
    period_start: str
    period_end: str
    report_type_label: str


class ReportRepository:
    def get_round_meta(
        self,
        company_id: int,
        survey_round_id: int,
        unit_id: Optional[int] = None,
    ) -> RoundMeta:
        return RoundMeta(
            survey_round_id=survey_round_id,
            company_name="(주)회사",
            unit_name="Bukgyeonggi" if unit_id else None,
            survey_round_label=f"2024년 {survey_round_id}회차",
            period_start="2024-01-01",
            period_end="2024-01-31",
            report_type_label="통합검사(직무스트레스, 스트레스반응)",
        )

    def get_round_dataframe(
        self,
        company_id: int,
        survey_round_id: int,
        unit_id: Optional[int] = None,
    ) -> pd.DataFrame:
        rows: list[dict] = []

        for i in range(1, 201):
            row = {
                "employee_id": i,
                "gender": "male" if i % 9 != 0 else "female",
                "age": 24 + (i % 37),
                "unit_name": "Bukgyeonggi" if i % 3 == 0 else "Gangseo",
                "is_excluded": i % 17 == 0,
                "q1": 2, "q2": 3, "q3": 2,
                "q4": 2, "q5": 2, "q6": 2, "q7": 2, "q8": 3, "q9": 2, "q10": 2, "q11": 3,
                "q12": 3, "q13": 2, "q14": 3, "q15": 3, "q16": 3,
            }
            rows.append(row)

        df = pd.DataFrame(rows)

        if unit_id is not None:
            df = df[df["unit_name"] == "Bukgyeonggi"].copy()

        return df.reset_index(drop=True)