from app.core.enums import ReportType

REPORT_LAYOUTS = {
    ReportType.OTOM_INTEGRATED: {
        "include_unit_distribution": True,
        "include_overall_summary": True,
    },
    ReportType.JOB_STRESS_ONLY: {
        "include_unit_distribution": True,
        "include_overall_summary": True,
    },
    ReportType.STRESS_RESPONSE_ONLY: {
        "include_unit_distribution": True,
        "include_overall_summary": True,
    },
}