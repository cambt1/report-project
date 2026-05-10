from dataclasses import dataclass
from app.core.enums import FactorCategory


@dataclass(frozen=True)
class FactorDefinition:
    code: str
    name: str
    category: FactorCategory
    item_numbers: list[int]
    description_text: str
    threshold_key: str


FACTOR_DEFINITIONS: list[FactorDefinition] = [
    FactorDefinition(
        code="physical_environment",
        name="물리적환경",
        category=FactorCategory.JOB_STRESS,
        item_numbers=[1, 2, 3],
        description_text="공기오염, 작업방식의 위험성, 신체부담 등",
        threshold_key="physical_environment",
    ),
    FactorDefinition(
        code="job_demand",
        name="직무요구",
        category=FactorCategory.JOB_STRESS,
        item_numbers=[4, 5, 6, 7, 8, 9, 10, 11],
        description_text="시간적 압박, 업무량 증가, 책임감, 과도한 직무 부담, 직장 가정 양립 등",
        threshold_key="job_demand",
    ),
    FactorDefinition(
        code="job_autonomy",
        name="직무자율",
        category=FactorCategory.JOB_STRESS,
        item_numbers=[12, 13, 14, 15, 16],
        description_text="기술적 재량 및 자율성, 업무 예측 가능성, 직무수행 권한 등",
        threshold_key="job_autonomy",
    ),
]