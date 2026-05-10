from __future__ import annotations

from app.core.enums import SectionType, FactorCategory
from app.domain.factor_definitions import FACTOR_DEFINITIONS
from app.domain.report_layouts import REPORT_LAYOUTS
from app.repositories.report_repository import ReportRepository
from app.schemas.report import (
    ReportGenerateRequest,
    ReportResponse,
    ReportMeta,
    ReportHeaderData,
    IssuerInfo,
    ReportSection,
    OverallFactorSummary,
    OverallSummaryData,
    FactorDetailData,
)
from app.services.formatting_service import FormattingService
from app.services.pandas_report_service import PandasReportAnalysisService


class ReportService:
    def __init__(self) -> None:
        self.repository = ReportRepository()
        self.formatter = FormattingService()
        self.analysis_service = PandasReportAnalysisService()

    def generate_report(self, request: ReportGenerateRequest) -> ReportResponse:
        current_meta = self.repository.get_round_meta(
            company_id=request.company_id,
            survey_round_id=request.survey_round_id,
            unit_id=request.unit_id,
        )
        current_df = self.repository.get_round_dataframe(
            company_id=request.company_id,
            survey_round_id=request.survey_round_id,
            unit_id=request.unit_id,
        )

        compare_rounds: list[tuple[int, str, object]] = []
        for compare_round_id in request.compare_round_ids[:2]:
            compare_meta = self.repository.get_round_meta(
                company_id=request.company_id,
                survey_round_id=compare_round_id,
                unit_id=request.unit_id,
            )
            compare_df = self.repository.get_round_dataframe(
                company_id=request.company_id,
                survey_round_id=compare_round_id,
                unit_id=request.unit_id,
            )
            compare_rounds.append(
                (
                    compare_meta.survey_round_id,
                    compare_meta.survey_round_label,
                    compare_df,
                )
            )

        sections: list[ReportSection] = []

        header = self._build_header(request, current_meta, current_df)
        sections.append(
            ReportSection(
                section_type=SectionType.HEADER,
                key="header",
                title="보고서 헤더",
                data=header.model_dump(),
            )
        )

        population = self.analysis_service.build_population_summary(current_df)
        sections.append(
            ReportSection(
                section_type=SectionType.POPULATION_SUMMARY,
                key="population_summary",
                title="분석인원 현황",
                data=population.model_dump(),
            )
        )

        layout_config = REPORT_LAYOUTS[request.report_type]
        if layout_config["include_unit_distribution"]:
            unit_distribution = self.analysis_service.build_unit_distribution(current_df)
            sections.append(
                ReportSection(
                    section_type=SectionType.UNIT_DISTRIBUTION,
                    key="unit_distribution",
                    title="단위(부서)별 분포",
                    data=unit_distribution.model_dump(),
                )
            )

        factor_results: list[FactorDetailData] = []
        filtered_factors = self._filter_factors_by_report_type(request.report_type.value)

        for factor_def in filtered_factors:
            factor_detail = self.analysis_service.build_factor_detail(
                factor_def=factor_def,
                current_round_label=current_meta.survey_round_label,
                current_round_id=current_meta.survey_round_id,
                current_df=current_df,
                compare_rounds=compare_rounds,
            )
            factor_results.append(factor_detail)

            sections.append(
                ReportSection(
                    section_type=SectionType.FACTOR_DETAIL,
                    key=factor_def.code,
                    title=factor_def.name,
                    data=factor_detail.model_dump(),
                )
            )

        if layout_config["include_overall_summary"]:
            overall_summary = self._build_overall_summary(factor_results)
            sections.append(
                ReportSection(
                    section_type=SectionType.OVERALL_SUMMARY,
                    key="overall_summary",
                    title="종합 요약",
                    data=overall_summary.model_dump(),
                )
            )

        return ReportResponse(
            meta=ReportMeta(
                company_id=request.company_id,
                survey_round_id=request.survey_round_id,
                report_type=request.report_type,
                scope_type=request.scope_type,
                unit_id=request.unit_id,
            ),
            sections=sections,
        )

    def _build_header(self, request: ReportGenerateRequest, round_meta, df) -> ReportHeaderData:
        examined_count = len(df)
        excluded_count = int(df["is_excluded"].sum())
        analyzed_count = examined_count - excluded_count

        period_label = self.formatter.format_period(round_meta.period_start, round_meta.period_end)

        display_name = (
            f"{round_meta.unit_name} | {round_meta.unit_name}({round_meta.company_name})"
            if request.scope_type.value == "unit" and round_meta.unit_name
            else round_meta.company_name
        )

        title = f"{round_meta.report_type_label} 종합 보고서"
        footer_text = (
            f"{round_meta.company_name} | "
            f"{round_meta.survey_round_label}({period_label}) | "
            f"{title} | 분석인원 : 총 {analyzed_count:,}명"
        )

        return ReportHeaderData(
            title=title,
            company_name=round_meta.company_name,
            unit_name=round_meta.unit_name,
            display_name=display_name,
            survey_round_label=round_meta.survey_round_label,
            period_start=round_meta.period_start,
            period_end=round_meta.period_end,
            period_label=period_label,
            report_type_label=round_meta.report_type_label,
            examined_count=examined_count,
            excluded_count=excluded_count,
            analyzed_count=analyzed_count,
            footer_text=footer_text,
            logo_url=None,
            issuer_info=IssuerInfo(
                organization_name="test회사",
                published_year_month=self.formatter.current_year_month(),
                department_name="기업분석팀",
                contact_phone="02-0000-0000",
            ),
        )

    def _filter_factors_by_report_type(self, report_type: str):
        if report_type == "stress_response_only":
            return []
        return [f for f in FACTOR_DEFINITIONS if f.category == FactorCategory.JOB_STRESS]

    def _build_overall_summary(self, factor_results: list[FactorDetailData]) -> OverallSummaryData:
        summaries: list[OverallFactorSummary] = []

        job_stress_factors = [f for f in factor_results if f.factor_category == FactorCategory.JOB_STRESS]
        if job_stress_factors:
            healthy_count = len([f for f in job_stress_factors if f.group_distribution.healthy_total.ratio >= 50.0])
            care_count = len(job_stress_factors) - healthy_count

            summaries.append(
                OverallFactorSummary(
                    category=FactorCategory.JOB_STRESS,
                    total_factor_count=len(job_stress_factors),
                    healthy_factor_count=healthy_count,
                    care_factor_count=care_count,
                    summary_text=f"직무스트레스 {len(job_stress_factors)}개 요인 중 건강군 {healthy_count}개, 케어군 {care_count}개",
                )
            )

        final_comment = "전반적으로 양호하나 일부 요인에 대한 관리가 필요합니다."
        if any(summary.care_factor_count > 0 for summary in summaries):
            final_comment = "케어군 비중이 확인되는 요인이 있어 우선순위 기반 관리가 필요합니다."

        return OverallSummaryData(
            summaries=summaries,
            final_comment=final_comment,
        )