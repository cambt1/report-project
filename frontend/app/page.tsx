"use client";

import React from "react";
import {
  ResponsiveContainer,
  PieChart,
  Pie,
  Cell,
  Tooltip,
  Legend,
  BarChart,
  Bar,
  XAxis,
  YAxis,
  CartesianGrid,
  LineChart,
  Line,
  ComposedChart,
} from "recharts";
import { Card, CardContent, CardHeader, CardTitle, CardDescription } from "@/components/ui/card";
import { Badge } from "@/components/ui/badge";
import { Separator } from "@/components/ui/separator";
import { Tabs, TabsContent, TabsList, TabsTrigger } from "@/components/ui/tabs";
import { Building2, CalendarRange, Phone, Users, FileBarChart2, ShieldCheck, AlertTriangle } from "lucide-react";

/**
 * 조직 보고서 스타일의 Next.js 화면 예시
 * - app/page.tsx 에 바로 붙여도 되고
 * - components/report/ReportPage.tsx 로 분리해도 됩니다.
 * - 실제 운영 시에는 mockData 대신 API 응답값을 주입하세요.
 */

type SummaryStats = {
  testedCount: number;
  excludedCount: number;
  analyzedCount: number;
};

type AgeGroupRow = {
  age: string;
  maleCount: number;
  femaleCount: number;
  maleRatio: number;
  femaleRatio: number;
};

type DepartmentRow = {
  rank: number;
  name: string;
  count: number;
  ratio: number;
};

type RoundMedian = {
  label: string;
  value: number;
  people: number;
  level: string;
};

type CareGroupRow = {
  label: string;
  count: number;
  ratio: number;
  group: "건강군" | "케어군";
};

type QuestionRow = {
  no: string;
  label: string;
  avg: number;
  highRatio: number;
};

type FactorSection = {
  id: string;
  title: string;
  description: string;
  currentLevel: string;
  compareRounds: RoundMedian[];
  careGroups: CareGroupRow[];
  questions: QuestionRow[];
};

const reportMeta = {
  companyName: "(주)test회사",
  unitName: "Bukgyeonggi",
  roundLabel: "2024년 1회차",
  periodLabel: "2024.01.01 ~ 2024.01.31",
  reportType: "통합검사(직무스트레스, 스트레스반응) 종합 보고서",
  issuer: "리포트센터",
  publishedAt: "2026.04",
  department: "기업분석팀",
  phone: "02-1234-5678",
};

const summaryStats: SummaryStats = {
  testedCount: 2028,
  excludedCount: 300,
  analyzedCount: 1728,
};

const populationDonut = [
  { name: "분석인원", value: 1728 },
  { name: "제외인원", value: 300 },
];

const ageGroups: AgeGroupRow[] = [
  { age: "19-24", maleCount: 35, femaleCount: 8, maleRatio: 2.0, femaleRatio: 0.5 },
  { age: "25-29", maleCount: 147, femaleCount: 15, maleRatio: 8.5, femaleRatio: 0.9 },
  { age: "30-34", maleCount: 351, femaleCount: 24, maleRatio: 20.3, femaleRatio: 1.4 },
  { age: "35-39", maleCount: 355, femaleCount: 13, maleRatio: 20.5, femaleRatio: 0.8 },
  { age: "40-44", maleCount: 357, femaleCount: 23, maleRatio: 20.7, femaleRatio: 1.3 },
  { age: "45-49", maleCount: 175, femaleCount: 3, maleRatio: 10.1, femaleRatio: 0.2 },
  { age: "50-54", maleCount: 138, femaleCount: 10, maleRatio: 8.0, femaleRatio: 0.6 },
  { age: "55-59", maleCount: 67, femaleCount: 2, maleRatio: 3.9, femaleRatio: 0.1 },
  { age: "60+", maleCount: 5, femaleCount: 0, maleRatio: 0.3, femaleRatio: 0.0 },
];

const departments: DepartmentRow[] = [
  { rank: 1, name: "Bukgyeonggi", count: 142, ratio: 8.3 },
  { rank: 2, name: "DaeGu", count: 171, ratio: 10.0 },
  { rank: 3, name: "DaeJeon", count: 118, ratio: 6.9 },
  { rank: 4, name: "EastBuSan", count: 203, ratio: 11.8 },
  { rank: 5, name: "EastIncheon", count: 94, ratio: 5.5 },
  { rank: 6, name: "GangBuk", count: 82, ratio: 4.8 },
  { rank: 7, name: "GangNam", count: 104, ratio: 6.1 },
  { rank: 8, name: "Gangseo", count: 124, ratio: 7.2 },
  { rank: 9, name: "Gimpo", count: 91, ratio: 5.3 },
  { rank: 10, name: "Goyang", count: 94, ratio: 5.5 },
  { rank: 11, name: "Gwangju", count: 112, ratio: 6.5 },
  { rank: 12, name: "NamGyeonggi", count: 105, ratio: 6.1 },
  { rank: 13, name: "SeoGyeonggi", count: 69, ratio: 4.0 },
  { rank: 14, name: "WestBuSan", count: 136, ratio: 7.9 },
  { rank: 15, name: "WestIncheon", count: 73, ratio: 4.2 },
];

const factorSections: FactorSection[] = [
  {
    id: "physical-env",
    title: "1. 물리적환경",
    description:
      "공기오염, 작업방식의 위험성, 신체부담 등과 관련된 직무스트레스 요인입니다. 현재 회차와 비교 회차의 중앙값, 케어군 비율, 문항별 위험 신호를 함께 보여줍니다.",
    currentLevel: "하위50%",
    compareRounds: [
      { label: "2024년 1회차 (a)", value: 44.4, people: 1259, level: "하위50%" },
      { label: "2023년 2회차 (b)", value: 46.3, people: 1254, level: "상위50%" },
      { label: "2023년 1회차 (c)", value: 33.3, people: 1254, level: "하위25%" },
    ],
    careGroups: [
      { label: "하위25%", count: 561, ratio: 32.5, group: "건강군" },
      { label: "하위50%", count: 444, ratio: 25.7, group: "건강군" },
      { label: "상위50%", count: 334, ratio: 19.3, group: "케어군" },
      { label: "상위25%", count: 389, ratio: 22.5, group: "케어군" },
    ],
    questions: [
      { no: "1", label: "근무 장소가 깨끗하고 쾌적하다.", avg: 2.25, highRatio: 31.5 },
      { no: "2", label: "내 일은 위험하며 사고를 당할 가능성이 있다.", avg: 2.74, highRatio: 66.2 },
      { no: "3", label: "내 업무는 불편한 자세로 오랫동안 일을 해야 한다.", avg: 2.26, highRatio: 33.5 },
    ],
  },
  {
    id: "job-demand",
    title: "2. 직무요구",
    description:
      "시간 압박, 업무량 증가, 책임감, 과도한 직무 부담, 직장-가정 양립 부담을 중심으로 보는 구간입니다.",
    currentLevel: "하위50%",
    compareRounds: [
      { label: "2024년 1회차 (a)", value: 50.0, people: 1259, level: "하위50%" },
      { label: "2023년 2회차 (b)", value: 55.2, people: 1254, level: "상위50%" },
      { label: "2023년 1회차 (c)", value: 45.8, people: 1254, level: "하위50%" },
    ],
    careGroups: [
      { label: "하위25%", count: 886, ratio: 51.3, group: "건강군" },
      { label: "하위50%", count: 479, ratio: 27.7, group: "건강군" },
      { label: "상위50%", count: 159, ratio: 9.2, group: "케어군" },
      { label: "상위25%", count: 204, ratio: 11.8, group: "케어군" },
    ],
    questions: [
      { no: "4", label: "나는 일이 많아 항상 시간에 쫓기며 일한다.", avg: 2.22, highRatio: 29.2 },
      { no: "5", label: "현재 하던 일을 끝내기 전에 다른 일을 하도록 지시 받는다.", avg: 2.02, highRatio: 19.5 },
      { no: "6", label: "업무량이 현저하게 증가하였다.", avg: 2.25, highRatio: 29.4 },
      { no: "7", label: "나는 동료나 부하직원을 돌보고 책임져야 할 부담을 안고 있다.", avg: 2.04, highRatio: 22.3 },
      { no: "8", label: "내 업무는 장시간 동안 집중력이 요구된다.", avg: 2.72, highRatio: 62.9 },
      { no: "9", label: "업무 수행 중에 충분한 휴식(짬)이 주어진다.", avg: 2.17, highRatio: 24.1 },
      { no: "10", label: "일이 많아서 직장과 가정에 다 잘하기가 힘들다.", avg: 2.05, highRatio: 19.6 },
      { no: "11", label: "여러 가지 일을 동시에 해야 한다.", avg: 2.28, highRatio: 35.0 },
    ],
  },
  {
    id: "job-autonomy",
    title: "3. 직무자율",
    description:
      "기술적 재량, 자율성, 업무 예측 가능성, 직무수행 권한과 관련된 구간입니다.",
    currentLevel: "상위25%",
    compareRounds: [
      { label: "2024년 1회차 (a)", value: 76.5, people: 1259, level: "상위25%" },
      { label: "2023년 2회차 (b)", value: 53.3, people: 1254, level: "하위50%" },
      { label: "2023년 1회차 (c)", value: 77.7, people: 1254, level: "상위25%" },
    ],
    careGroups: [
      { label: "하위25%", count: 199, ratio: 11.5, group: "건강군" },
      { label: "하위50%", count: 472, ratio: 27.3, group: "건강군" },
      { label: "상위50%", count: 393, ratio: 22.7, group: "케어군" },
      { label: "상위25%", count: 664, ratio: 38.4, group: "케어군" },
    ],
    questions: [
      { no: "12", label: "내 업무는 창의력을 필요로 한다.", avg: 3.0, highRatio: 79.3 },
      { no: "13", label: "업무관련 사항이 예고 없이 갑작스럽게 정해지거나 바뀐다.", avg: 2.39, highRatio: 41.3 },
      { no: "14", label: "내 업무 수행에는 높은 수준의 기술이나 지식이 필요하다.", avg: 3.1, highRatio: 87.6 },
      { no: "15", label: "작업시간과 업무과정에서 나에게 결정 권한이 주어진다.", avg: 2.8, highRatio: 64.6 },
      { no: "16", label: "나의 업무량과 작업스케줄을 스스로 조절할 수 있다.", avg: 2.82, highRatio: 66.1 },
    ],
  },
];

function formatPeople(value: number) {
  return `${value.toLocaleString()}명`;
}

function formatPercent(value: number) {
  return `${value.toFixed(1)}%`;
}

function getLevelVariant(level: string) {
  if (level.includes("상위25")) return "destructive" as const;
  if (level.includes("상위50")) return "secondary" as const;
  if (level.includes("하위25")) return "default" as const;
  return "outline" as const;
}

function CoverSection() {
  return (
    <section className="overflow-hidden rounded-[32px] border bg-white shadow-sm">
      <div className="grid min-h-[360px] lg:grid-cols-[1.3fr_0.7fr]">
        <div className="relative flex flex-col justify-between bg-slate-950 p-8 text-white md:p-10 lg:p-12">
          <div className="absolute inset-0 bg-[radial-gradient(circle_at_top_left,rgba(59,130,246,0.25),transparent_34%),radial-gradient(circle_at_bottom_right,rgba(34,197,94,0.18),transparent_30%)]" />
          <div className="relative z-10 space-y-4">
            <Badge className="rounded-full px-4 py-1 text-sm">조직 보고서</Badge>
            <div className="space-y-3">
              <h1 className="text-3xl font-bold leading-tight md:text-5xl">
                {reportMeta.companyName}
                <br />
                조직진단 종합 리포트
              </h1>
              <p className="max-w-2xl text-sm leading-6 text-slate-300 md:text-base">
                PPT 기반 보고서 느낌을 유지하면서, Next.js 화면에서도 바로 보고서처럼 보이도록 구성한 샘플입니다.
                표지, 핵심지표, 인원 분포, 부서 분포, 요인별 상세 분석 섹션으로 이어집니다.
              </p>
            </div>
          </div>

          <div className="relative z-10 mt-8 grid gap-3 sm:grid-cols-2">
            <MetaInline icon={<CalendarRange className="h-4 w-4" />} label="검사 회차" value={reportMeta.roundLabel} />
            <MetaInline icon={<FileBarChart2 className="h-4 w-4" />} label="검사 기간" value={reportMeta.periodLabel} />
            <MetaInline icon={<Building2 className="h-4 w-4" />} label="검사 종류" value={reportMeta.reportType} />
            <MetaInline icon={<Users className="h-4 w-4" />} label="분석 인원" value={formatPeople(summaryStats.analyzedCount)} />
          </div>
        </div>

        <div className="flex flex-col justify-between bg-slate-50 p-8 md:p-10">
          <div className="space-y-4">
            <div className="flex h-14 w-14 items-center justify-center rounded-2xl bg-slate-900 text-white">
              <Building2 className="h-7 w-7" />
            </div>
            <div>
              <p className="text-sm text-slate-500">기업명</p>
              <p className="mt-1 text-xl font-semibold text-slate-900">{reportMeta.companyName}</p>
            </div>
            <div>
              <p className="text-sm text-slate-500">발행년월</p>
              <p className="mt-1 font-medium text-slate-900">{reportMeta.publishedAt}</p>
            </div>
            <div>
              <p className="text-sm text-slate-500">작성기관 / 담당부서</p>
              <p className="mt-1 font-medium text-slate-900">
                {reportMeta.issuer} / {reportMeta.department}
              </p>
            </div>
          </div>

          <div className="mt-8 rounded-2xl border bg-white p-5">
            <div className="flex items-start gap-3">
              <Phone className="mt-0.5 h-4 w-4 text-slate-500" />
              <div>
                <p className="text-sm text-slate-500">문의전화</p>
                <p className="font-semibold text-slate-900">{reportMeta.phone}</p>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>
  );
}

function MetaInline({ icon, label, value }: { icon: React.ReactNode; label: string; value: string }) {
  return (
    <div className="flex items-start gap-3 rounded-2xl border border-white/10 bg-white/5 p-4 backdrop-blur-sm">
      <div className="mt-0.5 text-slate-300">{icon}</div>
      <div>
        <p className="text-xs uppercase tracking-[0.18em] text-slate-400">{label}</p>
        <p className="mt-1 text-sm font-medium text-white">{value}</p>
      </div>
    </div>
  );
}

function SummaryCards() {
  return (
    <section className="grid gap-4 md:grid-cols-3">
      <StatCard title="검사인원" value={formatPeople(summaryStats.testedCount)} description="대상자 중 검사를 완료한 전체 인원" icon={<Users className="h-5 w-5" />} />
      <StatCard title="제외인원" value={formatPeople(summaryStats.excludedCount)} description="보고서 제외 대상" icon={<AlertTriangle className="h-5 w-5" />} />
      <StatCard title="분석인원" value={formatPeople(summaryStats.analyzedCount)} description="실제 보고서 분석 대상 인원" icon={<ShieldCheck className="h-5 w-5" />} />
    </section>
  );
}

function StatCard({
  title,
  value,
  description,
  icon,
}: {
  title: string;
  value: string;
  description: string;
  icon: React.ReactNode;
}) {
  return (
    <Card className="rounded-[28px] border-0 shadow-sm">
      <CardContent className="flex items-start justify-between p-6">
        <div>
          <p className="text-sm text-slate-500">{title}</p>
          <p className="mt-2 text-3xl font-bold tracking-tight text-slate-950">{value}</p>
          <p className="mt-2 text-sm leading-6 text-slate-500">{description}</p>
        </div>
        <div className="flex h-11 w-11 items-center justify-center rounded-2xl bg-slate-100 text-slate-700">{icon}</div>
      </CardContent>
    </Card>
  );
}

function PopulationSection() {
  return (
    <section className="grid gap-6 xl:grid-cols-[0.9fr_1.1fr]">
      <Card className="rounded-[28px] border-0 shadow-sm">
        <CardHeader>
          <CardTitle>1. 전체 인원수</CardTitle>
          <CardDescription>분석인원과 제외인원을 도넛 차트로 표시합니다.</CardDescription>
        </CardHeader>
        <CardContent className="grid gap-6 lg:grid-cols-[0.8fr_1.2fr]">
          <div className="h-[280px]">
            <ResponsiveContainer width="100%" height="100%">
              <PieChart>
                <Pie data={populationDonut} dataKey="value" nameKey="name" innerRadius={65} outerRadius={95} paddingAngle={3}>
                  {populationDonut.map((entry, index) => (
                    <Cell key={entry.name} fill={index === 0 ? "#0f172a" : "#cbd5e1"} />
                  ))}
                </Pie>
                <Tooltip formatter={(value: number) => formatPeople(value)} />
                <Legend />
              </PieChart>
            </ResponsiveContainer>
          </div>

          <div className="space-y-3">
            <SummaryRow label="검사인원" value={formatPeople(summaryStats.testedCount)} ratio="100.0%" emphasize />
            <SummaryRow label="제외인원" value={formatPeople(summaryStats.excludedCount)} ratio={formatPercent((summaryStats.excludedCount / summaryStats.testedCount) * 100)} />
            <SummaryRow label="분석인원" value={formatPeople(summaryStats.analyzedCount)} ratio={formatPercent((summaryStats.analyzedCount / summaryStats.testedCount) * 100)} />
          </div>
        </CardContent>
      </Card>

      <Card className="rounded-[28px] border-0 shadow-sm">
        <CardHeader>
          <CardTitle>2. 분석인원 성별 · 연령별 분포</CardTitle>
          <CardDescription>성별과 연령 구간을 함께 보여주는 묶은 막대그래프와 표입니다.</CardDescription>
        </CardHeader>
        <CardContent className="space-y-6">
          <div className="h-[320px]">
            <ResponsiveContainer width="100%" height="100%">
              <BarChart data={ageGroups} barGap={8}>
                <CartesianGrid strokeDasharray="3 3" vertical={false} />
                <XAxis dataKey="age" />
                <YAxis />
                <Tooltip />
                <Legend />
                <Bar dataKey="maleCount" name="남성" radius={[8, 8, 0, 0]} fill="#0f172a" />
                <Bar dataKey="femaleCount" name="여성" radius={[8, 8, 0, 0]} fill="#94a3b8" />
              </BarChart>
            </ResponsiveContainer>
          </div>

          <div className="overflow-x-auto rounded-2xl border">
            <table className="min-w-full text-sm">
              <thead className="bg-slate-50 text-slate-600">
                <tr>
                  <th className="px-4 py-3 text-left">연령</th>
                  <th className="px-4 py-3 text-right">남성 인원</th>
                  <th className="px-4 py-3 text-right">여성 인원</th>
                  <th className="px-4 py-3 text-right">남성 비율</th>
                  <th className="px-4 py-3 text-right">여성 비율</th>
                </tr>
              </thead>
              <tbody>
                {ageGroups.map((row) => (
                  <tr key={row.age} className="border-t">
                    <td className="px-4 py-3 font-medium text-slate-900">{row.age}</td>
                    <td className="px-4 py-3 text-right">{row.maleCount || "-"}명</td>
                    <td className="px-4 py-3 text-right">{row.femaleCount || "-"}명</td>
                    <td className="px-4 py-3 text-right">{row.maleRatio ? `${row.maleRatio.toFixed(1)}%` : "-"}</td>
                    <td className="px-4 py-3 text-right">{row.femaleRatio ? `${row.femaleRatio.toFixed(1)}%` : "-"}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </CardContent>
      </Card>
    </section>
  );
}

function SummaryRow({ label, value, ratio, emphasize = false }: { label: string; value: string; ratio: string; emphasize?: boolean }) {
  return (
    <div className={`flex items-center justify-between rounded-2xl border p-4 ${emphasize ? "bg-slate-50" : "bg-white"}`}>
      <div>
        <p className="text-sm text-slate-500">{label}</p>
        <p className="mt-1 text-lg font-semibold text-slate-950">{value}</p>
      </div>
      <Badge variant={emphasize ? "default" : "secondary"} className="rounded-full px-3 py-1">
        {ratio}
      </Badge>
    </div>
  );
}

function DepartmentSection() {
  return (
    <Card className="rounded-[28px] border-0 shadow-sm">
      <CardHeader>
        <CardTitle>3. 분석인원 단위(부서)별 분포</CardTitle>
        <CardDescription>부서를 알파벳순 또는 순위 기준으로 정렬해 표 형태로 제시할 수 있습니다.</CardDescription>
      </CardHeader>
      <CardContent>
        <div className="overflow-x-auto rounded-2xl border">
          <table className="min-w-full text-sm">
            <thead className="bg-slate-50 text-slate-600">
              <tr>
                <th className="px-4 py-3 text-left">순위</th>
                <th className="px-4 py-3 text-left">단위(부서)</th>
                <th className="px-4 py-3 text-right">인원수</th>
                <th className="px-4 py-3 text-right">비율</th>
              </tr>
            </thead>
            <tbody>
              {departments.map((row) => (
                <tr key={row.name} className="border-t">
                  <td className="px-4 py-3 text-slate-500">{row.rank}</td>
                  <td className="px-4 py-3 font-medium text-slate-900">{row.name}</td>
                  <td className="px-4 py-3 text-right">{formatPeople(row.count)}</td>
                  <td className="px-4 py-3 text-right">{formatPercent(row.ratio)}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </CardContent>
    </Card>
  );
}

function FactorSectionCard({ factor }: { factor: FactorSection }) {
  const careChartData = factor.careGroups.reduce<Record<string, number>>((acc, curr) => {
    acc.label = 0;
    acc[curr.label + "_ratio"] = curr.ratio;
    return acc;
  }, {});

  const healthTotal = factor.careGroups.filter((x) => x.group === "건강군").reduce((sum, x) => sum + x.ratio, 0);
  const careTotal = factor.careGroups.filter((x) => x.group === "케어군").reduce((sum, x) => sum + x.ratio, 0);

  const careVisual = [
    {
      name: factor.title.replace(/^\d+\.\s*/, ""),
      하위25: factor.careGroups.find((x) => x.label === "하위25%")?.ratio ?? 0,
      하위50: factor.careGroups.find((x) => x.label === "하위50%")?.ratio ?? 0,
      상위50: factor.careGroups.find((x) => x.label === "상위50%")?.ratio ?? 0,
      상위25: factor.careGroups.find((x) => x.label === "상위25%")?.ratio ?? 0,
      케어군: careTotal,
    },
  ];

  const maxAvg = Math.max(...factor.questions.map((q) => q.avg));
  const maxHighRatio = Math.max(...factor.questions.map((q) => q.highRatio));

  return (
    <Card className="rounded-[28px] border-0 shadow-sm">
      <CardHeader className="space-y-4">
        <div className="flex flex-col gap-3 lg:flex-row lg:items-center lg:justify-between">
          <div>
            <CardTitle>{factor.title}</CardTitle>
            <CardDescription className="mt-2 max-w-3xl leading-6">{factor.description}</CardDescription>
          </div>
          <Badge variant={getLevelVariant(factor.currentLevel)} className="w-fit rounded-full px-4 py-1.5 text-sm">
            현재 수준: {factor.currentLevel}
          </Badge>
        </div>
      </CardHeader>
      <CardContent className="space-y-8">
        <div className="grid gap-6 xl:grid-cols-[1.1fr_0.9fr]">
          <div className="rounded-3xl border p-5">
            <div className="mb-4 flex items-center justify-between">
              <h3 className="text-lg font-semibold text-slate-900">1) 중앙값 / 회차 비교</h3>
              <Badge variant="outline">0점 ~ 100점</Badge>
            </div>
            <div className="h-[320px]">
              <ResponsiveContainer width="100%" height="100%">
                <BarChart data={factor.compareRounds}>
                  <CartesianGrid strokeDasharray="3 3" vertical={false} />
                  <XAxis dataKey="label" tick={{ fontSize: 12 }} interval={0} angle={-10} textAnchor="end" height={70} />
                  <YAxis domain={[0, 100]} />
                  <Tooltip formatter={(value: number) => `${value.toFixed(1)}점`} />
                  <Bar dataKey="value" name="중앙값" radius={[10, 10, 0, 0]} fill="#0f172a" />
                </BarChart>
              </ResponsiveContainer>
            </div>
          </div>

          <div className="rounded-3xl border p-5">
            <h3 className="mb-4 text-lg font-semibold text-slate-900">회차별 상세</h3>
            <div className="space-y-3">
              {factor.compareRounds.map((round) => (
                <div key={round.label} className="rounded-2xl bg-slate-50 p-4">
                  <div className="flex items-center justify-between gap-4">
                    <div>
                      <p className="text-sm text-slate-500">{round.label}</p>
                      <p className="mt-1 text-xl font-bold text-slate-950">{round.value.toFixed(1)}점</p>
                    </div>
                    <Badge variant={getLevelVariant(round.level)}>{round.level}</Badge>
                  </div>
                  <div className="mt-3 text-sm text-slate-500">인원수: {formatPeople(round.people)}</div>
                </div>
              ))}
            </div>
          </div>
        </div>

        <div className="grid gap-6 xl:grid-cols-[1fr_1fr]">
          <div className="rounded-3xl border p-5">
            <div className="mb-4 flex items-center justify-between">
              <h3 className="text-lg font-semibold text-slate-900">2) 요인수준 / 케어군 분포</h3>
              <div className="text-sm text-slate-500">건강군 {healthTotal.toFixed(1)}% · 케어군 {careTotal.toFixed(1)}%</div>
            </div>
            <div className="h-[320px]">
              <ResponsiveContainer width="100%" height="100%">
                <ComposedChart data={careVisual}>
                  <CartesianGrid strokeDasharray="3 3" vertical={false} />
                  <XAxis dataKey="name" />
                  <YAxis domain={[0, 100]} />
                  <Tooltip formatter={(value: number) => `${value.toFixed(1)}%`} />
                  <Legend />
                  <Bar dataKey="하위25" stackId="a" fill="#cbd5e1" radius={[0, 0, 0, 0]} />
                  <Bar dataKey="하위50" stackId="a" fill="#94a3b8" radius={[0, 0, 0, 0]} />
                  <Bar dataKey="상위50" stackId="a" fill="#64748b" radius={[0, 0, 0, 0]} />
                  <Bar dataKey="상위25" stackId="a" fill="#0f172a" radius={[10, 10, 0, 0]} />
                  <Line type="monotone" dataKey="케어군" stroke="#111827" strokeWidth={3} dot={{ r: 5 }} />
                </ComposedChart>
              </ResponsiveContainer>
            </div>
          </div>

          <div className="rounded-3xl border p-5">
            <h3 className="mb-4 text-lg font-semibold text-slate-900">구간별 인원수 / 비율</h3>
            <div className="space-y-3">
              {factor.careGroups.map((item) => (
                <div key={item.label} className="flex items-center justify-between rounded-2xl bg-slate-50 p-4">
                  <div>
                    <div className="flex items-center gap-2">
                      <p className="font-medium text-slate-900">{item.label}</p>
                      <Badge variant={item.group === "건강군" ? "outline" : "secondary"}>{item.group}</Badge>
                    </div>
                    <p className="mt-1 text-sm text-slate-500">{formatPeople(item.count)}</p>
                  </div>
                  <p className="text-lg font-semibold text-slate-950">{formatPercent(item.ratio)}</p>
                </div>
              ))}
            </div>
          </div>
        </div>

        <div className="rounded-3xl border p-5">
          <div className="mb-6 flex items-center justify-between">
            <div>
              <h3 className="text-lg font-semibold text-slate-900">3) 문항 분석</h3>
              <p className="mt-1 text-sm text-slate-500">문항별 평균 점수와 3점·4점 응답 비율을 함께 보여줍니다.</p>
            </div>
          </div>

          <div className="grid gap-6 xl:grid-cols-[1.1fr_0.9fr]">
            <div className="h-[340px] rounded-2xl bg-slate-50 p-3">
              <ResponsiveContainer width="100%" height="100%">
                <BarChart data={factor.questions} layout="vertical" margin={{ left: 16, right: 16 }}>
                  <CartesianGrid strokeDasharray="3 3" horizontal={false} />
                  <XAxis type="number" domain={[0, 100]} />
                  <YAxis dataKey="no" type="category" width={36} />
                  <Tooltip formatter={(value: number) => `${value.toFixed(1)}%`} />
                  <Bar dataKey="highRatio" name="높음 비율" fill="#0f172a" radius={[0, 8, 8, 0]} />
                </BarChart>
              </ResponsiveContainer>
            </div>

            <div className="overflow-x-auto rounded-2xl border">
              <table className="min-w-full text-sm">
                <thead className="bg-slate-50 text-slate-600">
                  <tr>
                    <th className="px-4 py-3 text-left">번호</th>
                    <th className="px-4 py-3 text-left">문항</th>
                    <th className="px-4 py-3 text-right">평균(점)</th>
                    <th className="px-4 py-3 text-right">높음 비율</th>
                  </tr>
                </thead>
                <tbody>
                  {factor.questions.map((q) => {
                    const isTopAvg = q.avg === maxAvg;
                    const isTopRatio = q.highRatio === maxHighRatio;

                    return (
                      <tr key={q.no} className="border-t align-top">
                        <td className="px-4 py-3 font-medium text-slate-900">{q.no}</td>
                        <td className="px-4 py-3 leading-6 text-slate-700">{q.label}</td>
                        <td className={`px-4 py-3 text-right font-semibold ${isTopAvg ? "text-red-600" : "text-slate-900"}`}>
                          {q.avg.toFixed(2)}
                        </td>
                        <td className={`px-4 py-3 text-right font-semibold ${isTopRatio ? "text-red-600" : "text-slate-900"}`}>
                          {q.highRatio.toFixed(1)}%
                        </td>
                      </tr>
                    );
                  })}
                </tbody>
              </table>
            </div>
          </div>
        </div>
      </CardContent>
    </Card>
  );
}

function FooterBar() {
  return (
    <footer className="rounded-[28px] border bg-white px-6 py-4 text-sm text-slate-500 shadow-sm">
      {reportMeta.companyName} | {reportMeta.roundLabel} ({reportMeta.periodLabel}) | {reportMeta.reportType} | 분석인원 : 총 {formatPeople(summaryStats.analyzedCount)}
    </footer>
  );
}

export default function ReportPage() {
  return (
    <main className="min-h-screen bg-slate-100">
      <div className="mx-auto flex w-full max-w-[1600px] flex-col gap-6 px-4 py-6 md:px-8 md:py-8">
        <CoverSection />
        <SummaryCards />
        <PopulationSection />
        <DepartmentSection />

        <Tabs defaultValue={factorSections[0].id} className="space-y-5">
          <TabsList className="h-auto flex-wrap justify-start gap-2 rounded-2xl bg-transparent p-0">
            {factorSections.map((factor) => (
              <TabsTrigger
                key={factor.id}
                value={factor.id}
                className="rounded-full border bg-white px-4 py-2 data-[state=active]:bg-slate-950 data-[state=active]:text-white"
              >
                {factor.title}
              </TabsTrigger>
            ))}
          </TabsList>

          {factorSections.map((factor) => (
            <TabsContent key={factor.id} value={factor.id} className="mt-0">
              <FactorSectionCard factor={factor} />
            </TabsContent>
          ))}
        </Tabs>

        <Separator className="my-1" />
        <FooterBar />
      </div>
    </main>
  );
}
