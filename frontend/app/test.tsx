import Image from "next/image";
import { apiGet } from "@/lib/api";
type HealthResponse = {
  status: string;
};

export default async function Home() {
  const health = await apiGet<HealthResponse>("/health");

  return (
    <main className="p-8 space-y-4">
      <h1 className="text-2xl font-bold">Survey Report Platform</h1>
      <p>FastAPI 연결 테스트</p>
      <div className="rounded-xl border p-4">
        <div className="text-sm text-gray-500">백엔드 상태</div>
        <div className="text-lg font-semibold">{health.status}</div>
      </div>
    </main>
  );
}
