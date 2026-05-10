import { apiGet } from "@/lib/api";

type DashboardSummary = {
  totalResponses: number;
  avgStressScore: number;
  riskGroupRate: number;
  latestRoundName: string;
};

export default async function DashboardPage() {
  const summary = await apiGet<DashboardSummary>("/api/dashboard/summary");

  return (
    <main className="p-8 space-y-6">
      <h1 className="text-2xl font-bold">설문 대시보드</h1>

      <div className="grid grid-cols-1 gap-4 md:grid-cols-4">
        <div className="rounded-2xl border p-4">
          <div className="text-sm text-gray-500">전체 응답 수</div>
          <div className="text-2xl font-semibold">{summary.totalResponses}</div>
        </div>
        <div className="rounded-2xl border p-4">
          <div className="text-sm text-gray-500">평균 스트레스 점수</div>
          <div className="text-2xl font-semibold">{summary.avgStressScore}</div>
        </div>
        <div className="rounded-2xl border p-4">
          <div className="text-sm text-gray-500">고위험군 비율</div>
          <div className="text-2xl font-semibold">{summary.riskGroupRate}%</div>
        </div>
        <div className="rounded-2xl border p-4">
          <div className="text-sm text-gray-500">최근 회차</div>
          <div className="text-2xl font-semibold">{summary.latestRoundName}</div>
        </div>
      </div>
    </main>
  );
}