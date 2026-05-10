from enum import Enum


class ReportType(str, Enum):
    OTOM_INTEGRATED = "otom_integrated"
    JOB_STRESS_ONLY = "job_stress_only"
    STRESS_RESPONSE_ONLY = "stress_response_only"


class ScopeType(str, Enum):
    COMPANY = "company"
    UNIT = "unit"


class FactorCategory(str, Enum):
    JOB_STRESS = "job_stress"
    STRESS_RESPONSE = "stress_response"


class SectionType(str, Enum):
    HEADER = "header"
    POPULATION_SUMMARY = "population_summary"
    UNIT_DISTRIBUTION = "unit_distribution"
    FACTOR_DETAIL = "factor_detail"
    OVERALL_SUMMARY = "overall_summary"


class LevelCode(str, Enum):
    LOWER_25 = "lower_25"
    LOWER_50 = "lower_50"
    UPPER_50 = "upper_50"
    UPPER_25 = "upper_25"