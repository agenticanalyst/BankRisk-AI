import React, { useState } from 'react';
import {
  HeartPulse,
  Send,
  RotateCcw,
  ShieldCheck,
  TrendingUp,
  CreditCard,
  Building2,
  Wallet,
  Briefcase,
  PieChart as PieIcon,
  CheckCircle,
  Sparkles,
} from 'lucide-react';
import {
  Radar,
  RadarChart,
  PolarGrid,
  PolarAngleAxis,
  PolarRadiusAxis,
  ResponsiveContainer,
  BarChart,
  Bar,
  XAxis,
  YAxis,
  Tooltip,
} from 'recharts';
import api from '../services/api';
import RiskBadge from '../components/RiskBadge';
import LoadingSpinner from '../components/LoadingSpinner';
import Toast from '../components/Toast';
import { formatINR, formatNumber } from '../utils/formatters';

const DEFAULT_FORM = {
  income: 600000,
  credit_score: 720,
  existing_debt: 150000,
  loan_amount: 1000000,
  employment_years: 4.5,
};

export default function FinancialHealth() {
  const [formData, setFormData] = useState(DEFAULT_FORM);
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState(null);
  const [error, setError] = useState(null);

  const handleChange = (e) => {
    const { name, value } = e.target;
    setFormData((prev) => ({
      ...prev,
      [name]: value === '' ? '' : Number(value),
    }));
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError(null);

    if (formData.income <= 0) {
      setError('Income must be greater than 0');
      return;
    }

    setLoading(true);

    try {
      const payload = {
        income: parseFloat(formData.income),
        credit_score: parseInt(formData.credit_score, 10),
        existing_debt: parseFloat(formData.existing_debt),
        loan_amount: parseFloat(formData.loan_amount),
        employment_years: parseFloat(formData.employment_years),
      };

      const response = await api.getFinancialHealth(payload);
      setResult(response.data);
    } catch (err) {
      setError(err.message || 'Failed to compute financial health score.');
    } finally {
      setLoading(false);
    }
  };

  const componentConfig = [
    {
      key: 'credit_score',
      label: 'Credit Score',
      max: 30,
      icon: CreditCard,
      color: 'blue',
      desc: 'Based on credit bureau score tier',
    },
    {
      key: 'debt_management',
      label: 'Debt Management',
      max: 25,
      icon: Wallet,
      color: 'teal',
      desc: 'Based on existing debt to income ratio',
    },
    {
      key: 'loan_burden',
      label: 'Loan Burden',
      max: 20,
      icon: Building2,
      color: 'indigo',
      desc: 'Based on requested loan to income ratio',
    },
    {
      key: 'employment_stability',
      label: 'Employment Stability',
      max: 25,
      icon: Briefcase,
      color: 'amber',
      desc: 'Based on verified employment years',
    },
  ];

  const radarData = result?.components
    ? [
        {
          subject: 'Credit Bureau',
          Score: Math.round((result.components.credit_score / 30) * 100),
          fullMark: 100,
        },
        {
          subject: 'Debt Control',
          Score: Math.round((result.components.debt_management / 25) * 100),
          fullMark: 100,
        },
        {
          subject: 'Loan Leverage',
          Score: Math.round((result.components.loan_burden / 20) * 100),
          fullMark: 100,
        },
        {
          subject: 'Tenure & Job',
          Score: Math.round((result.components.employment_stability / 25) * 100),
          fullMark: 100,
        },
      ]
    : [];

  return (
    <div className="space-y-6">
      {/* Page Header */}
      <div className="pb-3 border-b border-slate-200/80">
        <div className="flex items-center gap-2 text-xs font-semibold uppercase tracking-wider text-blue-600 mb-1">
          <Sparkles className="w-3.5 h-3.5" />
          <span>Multi-Pillar Solvency Model</span>
        </div>
        <h1 className="text-2xl font-extrabold text-slate-900 tracking-tight">
          Financial Health Scoring
        </h1>
        <p className="text-xs sm:text-sm text-slate-500 mt-0.5">
          Evaluate multi-pillar financial resilience and debt-servicing capacity.
        </p>
      </div>

      {error && <Toast type="error" message={error} onClose={() => setError(null)} />}

      <div className="grid grid-cols-1 lg:grid-cols-12 gap-6">
        {/* Left Column: Input Parameters Form */}
        <div className="lg:col-span-5">
          <form
            onSubmit={handleSubmit}
            className="bg-white rounded-xl border border-slate-200/90 p-6 shadow-card space-y-4"
          >
            <div className="border-b border-slate-100 pb-3">
              <h2 className="text-base font-extrabold text-slate-900 tracking-tight">
                Financial Health Inputs
              </h2>
              <p className="text-xs text-slate-500">
                Pydantic schema parameters required by <code>/financial-health</code>
              </p>
            </div>

            <div>
              <label className="label">
                Annual Income (INR) <span className="text-rose-500">*</span>
              </label>
              <div className="relative">
                <span className="absolute left-3 top-2.5 text-xs font-bold text-slate-400">
                  ₹
                </span>
                <input
                  type="number"
                  name="income"
                  min="1000"
                  required
                  value={formData.income}
                  onChange={handleChange}
                  className="input-field pl-8 font-mono font-medium"
                />
              </div>
            </div>

            <div>
              <label className="label">
                Credit Score (300 - 850) <span className="text-rose-500">*</span>
              </label>
              <input
                type="number"
                name="credit_score"
                min="300"
                max="850"
                required
                value={formData.credit_score}
                onChange={handleChange}
                className="input-field font-mono font-medium"
              />
            </div>

            <div>
              <label className="label">
                Existing Debt (INR) <span className="text-rose-500">*</span>
              </label>
              <div className="relative">
                <span className="absolute left-3 top-2.5 text-xs font-bold text-slate-400">
                  ₹
                </span>
                <input
                  type="number"
                  name="existing_debt"
                  min="0"
                  required
                  value={formData.existing_debt}
                  onChange={handleChange}
                  className="input-field pl-8 font-mono font-medium"
                />
              </div>
            </div>

            <div>
              <label className="label">
                Requested Loan Amount (INR) <span className="text-rose-500">*</span>
              </label>
              <div className="relative">
                <span className="absolute left-3 top-2.5 text-xs font-bold text-slate-400">
                  ₹
                </span>
                <input
                  type="number"
                  name="loan_amount"
                  min="0"
                  required
                  value={formData.loan_amount}
                  onChange={handleChange}
                  className="input-field pl-8 font-mono font-medium"
                />
              </div>
            </div>

            <div>
              <label className="label">
                Employment Duration (Years) <span className="text-rose-500">*</span>
              </label>
              <input
                type="number"
                step="0.5"
                name="employment_years"
                min="0"
                required
                value={formData.employment_years}
                onChange={handleChange}
                className="input-field font-medium"
              />
            </div>

            <div className="pt-2 flex items-center justify-between">
              <button
                type="button"
                onClick={() => {
                  setFormData(DEFAULT_FORM);
                  setResult(null);
                }}
                className="btn-secondary"
              >
                <RotateCcw className="w-3.5 h-3.5" />
                Reset
              </button>
              <button type="submit" disabled={loading} className="btn-primary">
                {loading ? (
                  <LoadingSpinner size="sm" inline message="Scoring..." />
                ) : (
                  'Compute Health Score'
                )}
              </button>
            </div>
          </form>
        </div>

        {/* Right Column: Score Results */}
        <div className="lg:col-span-7 space-y-6">
          {result ? (
            <div className="space-y-6 animate-fadeIn">
              {/* Score Showcase Card */}
              <div className="bg-white rounded-xl border border-slate-200/90 p-6 shadow-card hover:shadow-card-hover transition-all duration-200">
                <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-4 pb-4 border-b border-slate-100">
                  <div>
                    <span className="text-[11px] font-bold text-slate-400 uppercase tracking-widest">
                      Composite Evaluation
                    </span>
                    <h3 className="text-lg font-extrabold text-slate-900 mt-0.5">
                      Financial Health Status
                    </h3>
                  </div>
                  <RiskBadge level={result.health_status} size="lg" showIcon />
                </div>

                <div className="grid grid-cols-1 sm:grid-cols-12 gap-6 mt-6 items-center">
                  {/* Circular Score Gauge */}
                  <div className="sm:col-span-5 flex flex-col items-center justify-center p-4">
                    <div className="relative w-36 h-36 flex items-center justify-center">
                      <svg className="w-full h-full transform -rotate-90" viewBox="0 0 100 100">
                        <circle
                          cx="50"
                          cy="50"
                          r="42"
                          className="text-slate-100"
                          strokeWidth="9"
                          stroke="currentColor"
                          fill="transparent"
                        />
                        <circle
                          cx="50"
                          cy="50"
                          r="42"
                          className={
                            result.financial_health_score >= 80
                              ? 'text-emerald-500'
                              : result.financial_health_score >= 65
                              ? 'text-blue-600'
                              : result.financial_health_score >= 50
                              ? 'text-amber-500'
                              : 'text-rose-600'
                          }
                          strokeWidth="9"
                          strokeDasharray={264}
                          strokeDashoffset={264 - (264 * result.financial_health_score) / 100}
                          strokeLinecap="round"
                          stroke="currentColor"
                          fill="transparent"
                          style={{ transition: 'stroke-dashoffset 1s ease-in-out' }}
                        />
                      </svg>
                      <div className="absolute flex flex-col items-center justify-center">
                        <span className="text-3xl font-extrabold text-slate-900 tracking-tight font-mono">
                          {result.financial_health_score}
                        </span>
                        <span className="text-[10px] font-bold text-slate-400 uppercase tracking-widest">
                          / 100 PTS
                        </span>
                      </div>
                    </div>
                    <span className="text-xs font-bold text-slate-800 mt-2 tracking-wide uppercase">
                      {result.health_status} HEALTH
                    </span>
                  </div>

                  {/* Financial Ratios Cards */}
                  <div className="sm:col-span-7 space-y-3">
                    <div className="p-3.5 bg-gradient-to-r from-slate-50 to-blue-50/30 rounded-xl border border-slate-200/80 flex items-center justify-between">
                      <div>
                        <span className="text-xs font-bold text-slate-700 block">
                          Debt-to-Income (DTI)
                        </span>
                        <span className="text-[11px] text-slate-400">
                          Existing debt divided by annual income
                        </span>
                      </div>
                      <span className="text-base font-extrabold text-slate-900 font-mono">
                        {result.ratios?.debt_to_income}x
                      </span>
                    </div>

                    <div className="p-3.5 bg-gradient-to-r from-slate-50 to-indigo-50/30 rounded-xl border border-slate-200/80 flex items-center justify-between">
                      <div>
                        <span className="text-xs font-bold text-slate-700 block">
                          Loan-to-Income (LTI)
                        </span>
                        <span className="text-[11px] text-slate-400">
                          Sanction request divided by annual income
                        </span>
                      </div>
                      <span className="text-base font-extrabold text-slate-900 font-mono">
                        {result.ratios?.loan_to_income}x
                      </span>
                    </div>
                  </div>
                </div>
              </div>

              {/* 4 Health Component Breakdown Cards */}
              <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
                {componentConfig.map((item) => {
                  const score = result.components?.[item.key] || 0;
                  const pct = Math.round((score / item.max) * 100);
                  const Icon = item.icon;
                  return (
                    <div
                      key={item.key}
                      className="bg-white rounded-xl border border-slate-200/90 p-4 shadow-card hover:shadow-card-hover transition-all duration-150"
                    >
                      <div className="flex items-center justify-between mb-2">
                        <div className="flex items-center gap-2">
                          <div className="p-1.5 rounded-lg bg-blue-50 text-blue-600 border border-blue-100 shadow-xs">
                            <Icon className="w-4 h-4" />
                          </div>
                          <span className="text-xs font-bold text-slate-800">
                            {item.label}
                          </span>
                        </div>
                        <span className="text-xs font-extrabold text-slate-900 font-mono">
                          {score} / {item.max}
                        </span>
                      </div>

                      {/* Progress bar */}
                      <div className="w-full bg-slate-100 rounded-full h-2 overflow-hidden my-2.5">
                        <div
                          className={`h-2 rounded-full ${
                            pct >= 80
                              ? 'bg-emerald-500'
                              : pct >= 50
                              ? 'bg-blue-600'
                              : 'bg-amber-500'
                          }`}
                          style={{ width: `${pct}%` }}
                        />
                      </div>

                      <div className="flex justify-between items-center text-[11px] text-slate-500">
                        <span>{item.desc}</span>
                        <span className="font-bold text-slate-700 font-mono">{pct}%</span>
                      </div>
                    </div>
                  );
                })}
              </div>

              {/* Radar Chart: Pillar Balance */}
              <div className="bg-white rounded-xl border border-slate-200/90 p-5 shadow-card hover:shadow-card-hover transition-all duration-150">
                <h4 className="text-[11px] font-bold uppercase tracking-widest text-slate-500 mb-3">
                  Multi-Pillar Health Balance Radar
                </h4>
                <div className="h-56 w-full">
                  <ResponsiveContainer width="100%" height="100%">
                    <RadarChart data={radarData}>
                      <PolarGrid stroke="#E2E8F0" />
                      <PolarAngleAxis dataKey="subject" tick={{ fill: '#64748B', fontSize: 11, fontWeight: 600 }} />
                      <PolarRadiusAxis angle={30} domain={[0, 100]} tick={{ fontSize: 10 }} />
                      <Radar
                        name="Health %"
                        dataKey="Score"
                        stroke="#2563EB"
                        fill="#2563EB"
                        fillOpacity={0.25}
                      />
                    </RadarChart>
                  </ResponsiveContainer>
                </div>
              </div>
            </div>
          ) : (
            <div className="bg-white rounded-xl border border-slate-200/90 p-8 shadow-card text-center flex flex-col items-center justify-center min-h-[420px]">
              <div className="w-14 h-14 rounded-2xl bg-gradient-to-tr from-emerald-50 to-teal-50 border border-emerald-200 text-emerald-600 flex items-center justify-center mb-4 shadow-xs">
                <HeartPulse className="w-7 h-7" />
              </div>
              <h3 className="text-base font-extrabold text-slate-900 tracking-tight">
                Financial Health Uncomputed
              </h3>
              <p className="text-xs text-slate-500 max-w-sm mt-1 mb-4 leading-relaxed font-medium">
                Click &ldquo;Compute Health Score&rdquo; to analyze the borrower&rsquo;s debt serviceability,
                loan burden, and stability against the FastAPI engine.
              </p>
              <div className="text-[11px] text-slate-400 bg-slate-50 px-3 py-1.5 rounded-lg border border-slate-200 font-mono">
                Connected Route: <code className="text-blue-600 font-bold">POST /financial-health</code>
              </div>
            </div>
          )}
        </div>
      </div>
    </div>
  );
}
