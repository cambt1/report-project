from __future__ import annotations

from typing import Optional, Literal, Any
from pydantic import BaseModel, Field

from app.core.enums import (
    ReportType,
    ScopeType,
    FactorCategory,
    SectionType,
    LevelCode,
)


class ReportGenerateRequest(BaseModel):
    company_id: int
    survey_round_id: int
    report_type: ReportType
    scope_type: ScopeType = ScopeType.COMPANY
    unit_id: Optional[int] = None
    compare_round_ids: list[int] = Field(default_factory=list)


class IssuerInfo(BaseModel):
    organization_name: str
    published_year_month: str
    department_name: str
    contact_phone: str


class ReportMeta(BaseModel):
    company_id: int
    survey_round_id: int
    report_type: ReportType
    scope_type: ScopeType
    unit_id: Optional[int] = None


class ReportHeaderData(BaseModel):
    title: str
    company_name: str
    unit_name: Optional[str] = None
    display_name: str
    survey_round_label: str
    period_start: str
    period_end: str
    period_label: str
    report_type_label: str
    examined_count: int
    excluded_count: int
    analyzed_count: int
    footer_text: str
    logo_url: Optional[str] = None
    issuer_info: IssuerInfo


class CountRatio(BaseModel):
    count: int
    ratio: float
    display_count: str
    display_ratio: str


class GenderAgeCell(BaseModel):
    age_band: str
    male_count: int
    female_count: int
    male_ratio: float
    female_ratio: float
    display_male_count: str
    display_female_count: str
    display_male_ratio: str
    display_female_ratio: str


class GenderAgeTotal(BaseModel):
    male_count: int
    female_count: int
    male_ratio: float
    female_ratio: float
    display_male_count: str
    display_female_count: str
    display_male_ratio: str
    display_female_ratio: str


class DonutChartDatum(BaseModel):
    label: str
    value: int


class PopulationSummaryData(BaseModel):
    examined: CountRatio
    excluded: CountRatio
    analyzed: CountRatio
    donut_chart: list[DonutChartDatum]
    gender_age_distribution: list[GenderAgeCell]
    gender_age_total: GenderAgeTotal


class UnitDistributionItem(BaseModel):
    order_no: int
    unit_name: str
    count: int
    ratio: float
    display_count: str
    display_ratio: str


class UnitDistributionLayout(BaseModel):
    block_count: int
    max_rows_per_block: int = 25


class UnitDistributionData(BaseModel):
    items: list[UnitDistributionItem]
    layout: UnitDistributionLayout


class ComparisonPoint(BaseModel):
    round_id: Optional[int] = None
    round_label: str
    analyzed_count: int
    median_score: float
    level_code: LevelCode
    level_label: str


class MedianComparison(BaseModel):
    current: ComparisonPoint
    compare_1: Optional[ComparisonPoint] = None
    compare_2: Optional[ComparisonPoint] = None
    diff_with_compare_1: Optional[float] = None
    diff_with_compare_2: Optional[float] = None
    diff_sign_with_compare_1: Optional[Literal["up", "down", "same"]] = None
    diff_sign_with_compare_2: Optional[Literal["up", "down", "same"]] = None
    level_diff_with_compare_1: Optional[Literal["better", "worse", "same"]] = None
    level_diff_with_compare_2: Optional[Literal["better", "worse", "same"]] = None


class LevelThresholdRow(BaseModel):
    subject: Literal["male", "female", "gender_average"]
    lower_25_max: float
    lower_50_min: float
    lower_50_max: float
    upper_50_min: float
    upper_50_max: float
    upper_25_min: float


class LevelThresholdTable(BaseModel):
    rows: list[LevelThresholdRow]


class GroupStat(BaseModel):
    count: int
    ratio: float
    display_count: str
    display_ratio: str


class GroupDistribution(BaseModel):
    lower_25: GroupStat
    lower_50: GroupStat
    healthy_total: GroupStat
    upper_50: GroupStat
    upper_25: GroupStat
    care_total: GroupStat


class ItemAnalysis(BaseModel):
    item_no: int
    item_text: str
    mean_score: float
    high_ratio: float
    display_mean_score: str
    display_high_ratio: str
    is_max_mean: bool = False
    is_max_high_ratio: bool = False


class BarChartDatum(BaseModel):
    label: str
    value: float


class StackedChartDatum(BaseModel):
    label: str
    lower_value: float
    upper_value: float
    line_value: float


class FactorCharts(BaseModel):
    median_chart: list[BarChartDatum]
    care_chart: list[StackedChartDatum]
    item_high_ratio_chart: list[BarChartDatum]


class FactorDetailData(BaseModel):
    factor_code: str
    factor_name: str
    factor_category: FactorCategory
    description_text: str
    item_numbers: list[int]
    median_comparison: MedianComparison
    level_threshold_table: LevelThresholdTable
    group_distribution: GroupDistribution
    items: list[ItemAnalysis]
    charts: FactorCharts


class OverallFactorSummary(BaseModel):
    category: FactorCategory
    total_factor_count: int
    healthy_factor_count: int
    care_factor_count: int
    summary_text: str


class OverallSummaryData(BaseModel):
    summaries: list[OverallFactorSummary]
    final_comment: str


class ReportSection(BaseModel):
    section_type: SectionType
    key: str
    title: str
    data: dict[str, Any]


class ReportResponse(BaseModel):
    meta: ReportMeta
    sections: list[ReportSection]