from __future__ import annotations

from typing import Optional
import pandas as pd

from app.core.enums import LevelCode, FactorCategory
from app.domain.threshold_tables import THRESHOLD_TABLES
from app.domain.factor_definitions import FactorDefinition
from app.schemas.report import (
    CountRatio,
    GenderAgeCell,
    GenderAgeTotal,
    DonutChartDatum,
    PopulationSummaryData,
    UnitDistributionItem,
    UnitDistributionLayout,
    UnitDistributionData,
    ComparisonPoint,
    MedianComparison,
    LevelThresholdRow,
    LevelThresholdTable,
    GroupStat,
    GroupDistribution,
    ItemAnalysis,
    BarChartDatum,
    StackedChartDatum,
    FactorCharts,
    FactorDetailData,
)
from app.services.formatting_service import FormattingService


AGE_BANDS = ["19-24", "25-29", "30-34", "35-39", "40-44", "45-49", "50-54", "55-59", "60+"]

LEVEL_ORDER = {
    LevelCode.LOWER_25: 1,
    LevelCode.LOWER_50: 2,
    LevelCode.UPPER_50: 3,
    LevelCode.UPPER_25: 4,
}

LEVEL_LABELS = {
    LevelCode.LOWER_25: "하위25%",
    LevelCode.LOWER_50: "하위50%",
    LevelCode.UPPER_50: "상위50%",
    LevelCode.UPPER_25: "상위25%",
}

ITEM_TEXTS = {
    1: "근무 장소가 깨끗하고 쾌적하다.",
    2: "내 일은 위험하며 사고를 당할 가능성이 있다.",
    3: "내 업무는 불편한 자세로 오랫동안 일을 해야 한다.",
    4: "나는 일이 많아 항상 시간에 쫓기며 일한다.",
    5: "현재 하던 일을 끝내기 전에 다른 일을 하도록 지시 받는다.",
    6: "업무량이 현저하게 증가하였다.",
    7: "나는 동료나 부하직원을 돌보고 책임져야 할 부담을 안고 있다.",
    8: "내 업무는 장시간 동안 집중력이 요구된다.",
    9: "업무 수행 중에 충분한 휴식(짬)이 주어진다.",
    10: "일이 많아서 직장과 가정에 다 잘하기가 힘들다.",
    11: "여러 가지 일을 동시에 해야 한다.",
    12: "내 업무는 창의력을 필요로 한다.",
    13: "업무관련 사항이 예고 없이 갑작스럽게 정해지거나 바뀐다.",
    14: "내 업무를 수행하기 위해서는 높은 수준의 기술이나 지식이 필요하다.",
    15: "업무수행 과정에서 나에게 결정할 권한이 주어진다.",
    16: "나의 업무량과 작업스케줄을 스스로 조절할 수 있다.",
}


class PandasReportAnalysisService:
    def __init__(self) -> None:
        self.formatter = FormattingService()

    def get_analyzed_df(self, df: pd.DataFrame) -> pd.DataFrame:
        return df.loc[~df["is_excluded"]].copy().reset_index(drop=True)

    def _to_count_ratio(self, count: int, base: int, dash_if_zero: bool = False) -> CountRatio:
        ratio = round((count / base) * 100, 1) if base else 0.0
        return CountRatio(
            count=count,
            ratio=ratio,
            display_count=self.formatter.format_count(count, dash_if_zero=dash_if_zero),
            display_ratio=self.formatter.format_ratio(ratio, dash_if_zero=dash_if_zero),
        )

    def build_population_summary(self, df: pd.DataFrame) -> PopulationSummaryData:
        examined_count = len(df)
        excluded_count = int(df["is_excluded"].sum())
        analyzed = self.get_analyzed_df(df)
        analyzed_count = len(analyzed)

        bins = [19, 25, 30, 35, 40, 45, 50, 55, 60, 200]
        analyzed["age_band"] = pd.cut(
            analyzed["age"],
            bins=bins,
            right=False,
            labels=AGE_BANDS,
        )

        pivot = (
            analyzed.groupby(["age_band", "gender"], observed=False)
            .size()
            .unstack(fill_value=0)
            .reindex(AGE_BANDS, fill_value=0)
        )

        male_series = pivot["male"] if "male" in pivot.columns else pd.Series(0, index=AGE_BANDS)
        female_series = pivot["female"] if "female" in pivot.columns else pd.Series(0, index=AGE_BANDS)

        gender_age_distribution: list[GenderAgeCell] = []
        for band in AGE_BANDS:
            male_count = int(male_series.loc[band])
            female_count = int(female_series.loc[band])

            male_ratio = round((male_count / analyzed_count) * 100, 1) if analyzed_count else 0.0
            female_ratio = round((female_count / analyzed_count) * 100, 1) if analyzed_count else 0.0

            gender_age_distribution.append(
                GenderAgeCell(
                    age_band=band,
                    male_count=male_count,
                    female_count=female_count,
                    male_ratio=male_ratio,
                    female_ratio=female_ratio,
                    display_male_count=self.formatter.format_count(male_count, dash_if_zero=True),
                    display_female_count=self.formatter.format_count(female_count, dash_if_zero=True),
                    display_male_ratio=self.formatter.format_ratio(male_ratio, dash_if_zero=True),
                    display_female_ratio=self.formatter.format_ratio(female_ratio, dash_if_zero=True),
                )
            )

        male_total = int(male_series.sum())
        female_total = int(female_series.sum())
        male_total_ratio = round((male_total / analyzed_count) * 100, 1) if analyzed_count else 0.0
        female_total_ratio = round((female_total / analyzed_count) * 100, 1) if analyzed_count else 0.0

        return PopulationSummaryData(
            examined=self._to_count_ratio(examined_count, examined_count),
            excluded=self._to_count_ratio(excluded_count, examined_count, dash_if_zero=True),
            analyzed=self._to_count_ratio(analyzed_count, examined_count),
            donut_chart=[
                DonutChartDatum(label="분석인원", value=analyzed_count),
                DonutChartDatum(label="제외인원", value=excluded_count),
            ],
            gender_age_distribution=gender_age_distribution,
            gender_age_total=GenderAgeTotal(
                male_count=male_total,
                female_count=female_total,
                male_ratio=male_total_ratio,
                female_ratio=female_total_ratio,
                display_male_count=self.formatter.format_count(male_total),
                display_female_count=self.formatter.format_count(female_total),
                display_male_ratio=self.formatter.format_ratio(male_total_ratio),
                display_female_ratio=self.formatter.format_ratio(female_total_ratio),
            ),
        )

    def build_unit_distribution(self, df: pd.DataFrame) -> UnitDistributionData:
        analyzed = self.get_analyzed_df(df)
        analyzed_count = len(analyzed)

        grouped = (
            analyzed.groupby("unit_name", dropna=False)
            .size()
            .reset_index(name="count")
            .fillna({"unit_name": "미지정"})
            .sort_values("unit_name")
            .reset_index(drop=True)
        )

        if analyzed_count:
            grouped["ratio"] = (grouped["count"] / analyzed_count * 100).round(1)
        else:
            grouped["ratio"] = 0.0

        grouped.insert(0, "order_no", range(1, len(grouped) + 1))

        items = [
            UnitDistributionItem(
                order_no=int(row["order_no"]),
                unit_name=str(row["unit_name"]),
                count=int(row["count"]),
                ratio=float(row["ratio"]),
                display_count=self.formatter.format_count(int(row["count"])),
                display_ratio=self.formatter.format_ratio(float(row["ratio"])),
            )
            for _, row in grouped.iterrows()
        ]

        item_count = len(items)
        if item_count <= 25:
            block_count = 1
        elif item_count <= 50:
            block_count = 2
        elif item_count <= 75:
            block_count = 3
        else:
            block_count = 4

        return UnitDistributionData(
            items=items,
            layout=UnitDistributionLayout(block_count=block_count),
        )

    def calculate_factor_scores(self, df: pd.DataFrame, item_numbers: list[int]) -> pd.Series:
        analyzed = self.get_analyzed_df(df)
        cols = [f"q{i}" for i in item_numbers]
        item_count = len(item_numbers)

        if analyzed.empty:
            return pd.Series(dtype=float)

        raw_sum = analyzed[cols].sum(axis=1)
        scores = ((raw_sum - item_count) * 100 / (3 * item_count)).round(1)
        return scores

    def judge_level(self, score: float, threshold: dict) -> LevelCode:
        if score <= threshold["lower_25_max"]:
            return LevelCode.LOWER_25
        if threshold["lower_50_min"] <= score <= threshold["lower_50_max"]:
            return LevelCode.LOWER_50
        if threshold["upper_50_min"] <= score <= threshold["upper_50_max"]:
            return LevelCode.UPPER_50
        return LevelCode.UPPER_25

    def compare_level(self, current: LevelCode, previous: LevelCode) -> str:
        if LEVEL_ORDER[current] < LEVEL_ORDER[previous]:
            return "better"
        if LEVEL_ORDER[current] > LEVEL_ORDER[previous]:
            return "worse"
        return "same"

    def compare_diff_sign(self, current_score: float, previous_score: float) -> str:
        diff = round(current_score - previous_score, 1)
        if diff > 0:
            return "up"
        if diff < 0:
            return "down"
        return "same"

    def build_threshold_table(self, threshold_key: str) -> LevelThresholdTable:
        table = THRESHOLD_TABLES[threshold_key]
        return LevelThresholdTable(
            rows=[
                LevelThresholdRow(subject="male", **table["male"]),
                LevelThresholdRow(subject="female", **table["female"]),
                LevelThresholdRow(subject="gender_average", **table["gender_average"]),
            ]
        )

    def classify_personal_levels(self, df: pd.DataFrame, factor_def: FactorDefinition, scores: pd.Series) -> pd.Series:
        analyzed = self.get_analyzed_df(df)[["gender"]].copy()
        analyzed["score"] = scores.values
        threshold_table = THRESHOLD_TABLES[factor_def.threshold_key]

        def _classify(row) -> LevelCode:
            gender_key = "male" if row["gender"] == "male" else "female"
            return self.judge_level(float(row["score"]), threshold_table[gender_key])

        return analyzed.apply(_classify, axis=1)

    def build_group_distribution(self, personal_levels: pd.Series, analyzed_count: int) -> GroupDistribution:
        counts = personal_levels.value_counts().to_dict()

        lower_25_count = int(counts.get(LevelCode.LOWER_25, 0))
        lower_50_count = int(counts.get(LevelCode.LOWER_50, 0))
        upper_50_count = int(counts.get(LevelCode.UPPER_50, 0))
        upper_25_count = int(counts.get(LevelCode.UPPER_25, 0))

        healthy_total = lower_25_count + lower_50_count
        care_total = upper_50_count + upper_25_count

        def _stat(count: int) -> GroupStat:
            ratio = round((count / analyzed_count) * 100, 1) if analyzed_count else 0.0
            return GroupStat(
                count=count,
                ratio=ratio,
                display_count=self.formatter.format_count(count, dash_if_zero=True),
                display_ratio=self.formatter.format_ratio(ratio, dash_if_zero=True),
            )

        return GroupDistribution(
            lower_25=_stat(lower_25_count),
            lower_50=_stat(lower_50_count),
            healthy_total=_stat(healthy_total),
            upper_50=_stat(upper_50_count),
            upper_25=_stat(upper_25_count),
            care_total=_stat(care_total),
        )

    def build_item_analysis(self, df: pd.DataFrame, item_numbers: list[int]) -> list[ItemAnalysis]:
        analyzed = self.get_analyzed_df(df)
        analyzed_count = len(analyzed)

        rows: list[ItemAnalysis] = []
        for item_no in item_numbers:
            col = f"q{item_no}"
            mean_score = round(float(analyzed[col].mean()), 2) if analyzed_count else 0.0
            high_ratio = round(float(analyzed[col].isin([3, 4]).mean() * 100), 1) if analyzed_count else 0.0

            rows.append(
                ItemAnalysis(
                    item_no=item_no,
                    item_text=ITEM_TEXTS.get(item_no, f"{item_no}번 문항"),
                    mean_score=mean_score,
                    high_ratio=high_ratio,
                    display_mean_score=self.formatter.format_mean(mean_score),
                    display_high_ratio=self.formatter.format_ratio(high_ratio, dash_if_zero=True),
                )
            )

        if rows:
            max_mean = max(row.mean_score for row in rows)
            max_high = max(row.high_ratio for row in rows)

            for row in rows:
                row.is_max_mean = row.mean_score == max_mean
                row.is_max_high_ratio = row.high_ratio == max_high

        return rows

    def build_factor_detail(
        self,
        factor_def: FactorDefinition,
        current_round_label: str,
        current_round_id: int,
        current_df: pd.DataFrame,
        compare_rounds: list[tuple[int, str, pd.DataFrame]],
    ) -> FactorDetailData:
        analyzed_current = self.get_analyzed_df(current_df)
        current_scores = self.calculate_factor_scores(current_df, factor_def.item_numbers)
        current_median = round(float(current_scores.median()), 1) if not current_scores.empty else 0.0

        threshold_table = THRESHOLD_TABLES[factor_def.threshold_key]
        current_level = self.judge_level(current_median, threshold_table["gender_average"])

        current_point = ComparisonPoint(
            round_id=current_round_id,
            round_label=current_round_label,
            analyzed_count=len(analyzed_current),
            median_score=current_median,
            level_code=current_level,
            level_label=LEVEL_LABELS[current_level],
        )

        compare_points: list[ComparisonPoint] = []
        diff_values: list[float] = []
        diff_signs: list[str] = []
        level_diffs: list[str] = []

        for round_id, round_label, compare_df in compare_rounds[:2]:
            analyzed_compare = self.get_analyzed_df(compare_df)
            compare_scores = self.calculate_factor_scores(compare_df, factor_def.item_numbers)
            compare_median = round(float(compare_scores.median()), 1) if not compare_scores.empty else 0.0
            compare_level = self.judge_level(compare_median, threshold_table["gender_average"])

            point = ComparisonPoint(
                round_id=round_id,
                round_label=round_label,
                analyzed_count=len(analyzed_compare),
                median_score=compare_median,
                level_code=compare_level,
                level_label=LEVEL_LABELS[compare_level],
            )
            compare_points.append(point)

            diff_values.append(round(current_median - compare_median, 1))
            diff_signs.append(self.compare_diff_sign(current_median, compare_median))
            level_diffs.append(self.compare_level(current_level, compare_level))

        personal_levels = self.classify_personal_levels(current_df, factor_def, current_scores)
        group_distribution = self.build_group_distribution(personal_levels, len(analyzed_current))
        items = self.build_item_analysis(current_df, factor_def.item_numbers)

        median_chart = [BarChartDatum(label=current_round_label, value=current_median)]
        for point in compare_points:
            median_chart.append(BarChartDatum(label=point.round_label, value=point.median_score))

        care_chart = [
            StackedChartDatum(
                label=factor_def.name,
                lower_value=group_distribution.upper_25.ratio,
                upper_value=group_distribution.upper_50.ratio,
                line_value=group_distribution.care_total.ratio,
            )
        ]

        item_high_ratio_chart = [
            BarChartDatum(label=f"{item.item_no}번", value=item.high_ratio) for item in items
        ]

        median_comparison = MedianComparison(
            current=current_point,
            compare_1=compare_points[0] if len(compare_points) > 0 else None,
            compare_2=compare_points[1] if len(compare_points) > 1 else None,
            diff_with_compare_1=diff_values[0] if len(diff_values) > 0 else None,
            diff_with_compare_2=diff_values[1] if len(diff_values) > 1 else None,
            diff_sign_with_compare_1=diff_signs[0] if len(diff_signs) > 0 else None,
            diff_sign_with_compare_2=diff_signs[1] if len(diff_signs) > 1 else None,
            level_diff_with_compare_1=level_diffs[0] if len(level_diffs) > 0 else None,
            level_diff_with_compare_2=level_diffs[1] if len(level_diffs) > 1 else None,
        )

        return FactorDetailData(
            factor_code=factor_def.code,
            factor_name=factor_def.name,
            factor_category=factor_def.category,
            description_text=factor_def.description_text,
            item_numbers=factor_def.item_numbers,
            median_comparison=median_comparison,
            level_threshold_table=self.build_threshold_table(factor_def.threshold_key),
            group_distribution=group_distribution,
            items=items,
            charts=FactorCharts(
                median_chart=median_chart,
                care_chart=care_chart,
                item_high_ratio_chart=item_high_ratio_chart,
            ),
        )