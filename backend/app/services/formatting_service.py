from datetime import datetime


class FormattingService:
    @staticmethod
    def format_count(count: int, dash_if_zero: bool = False) -> str:
        if dash_if_zero and count == 0:
            return "-"
        return f"{count:,}명"

    @staticmethod
    def format_ratio(ratio: float, dash_if_zero: bool = False) -> str:
        if dash_if_zero and ratio == 0:
            return "-"
        return f"{ratio:.1f}%"

    @staticmethod
    def format_score(score: float) -> str:
        return f"{score:.1f}"

    @staticmethod
    def format_mean(score: float) -> str:
        return f"{score:.2f}"

    @staticmethod
    def format_period(start: str, end: str) -> str:
        return f"{start.replace('-', '.')}~{end.replace('-', '.')}"

    @staticmethod
    def current_year_month() -> str:
        return datetime.now().strftime("%Y.%m")