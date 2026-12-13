import React, { useState, useEffect } from 'react';
import { useSearchParams } from 'react-router-dom';
import {
  ShieldCheck,
  ShieldAlert,
  AlertTriangle,
  Send,
  RotateCcw,
  UserCheck,
  Info,
  DollarSign,
  TrendingDown,
  Percent,
  CheckCircle2,
  Building,
  Sparkles,
} from 'lucide-react';
import {
  BarChart,
  Bar,
  XAxis,
  YAxis,
  Tooltip,
  ResponsiveContainer,
  Cell,
} from 'recharts';
import api from '../services/api';
import RiskBadge from '../components/RiskBadge';
import LoadingSpinner from '../components/LoadingSpinner';
import Toast from '../components/Toast';
import { formatINR, formatNumber, formatPercent } from '../utils/formatters';

const DEFAULT_FORM = {
  age: 32,
  income: 650000,
  credit_score: 720,
  loan_amount: 1200000,
  existing_debt: 250000,
  employment_years: 5,
  previous_default: 0,
};

const SAMPLE_PROFILES = [
  {
    name: 'Prime Salaried (Low Risk)',
    age: 35,
    income: 1200000,
    credit_score: 780,
    loan_amount: 1500000,
    existing_debt: 200000,
    employment_years: 8,
    previous_default: 0,
  },
  {
    name: 'Mid-Tier Self Employed (Medium Risk)',
    age: 29,
    income: 550000,
    credit_score: 660,
    loan_amount: 1800000,
    existing_debt: 400000,
    employment_years: 3,
    previous_default: 0,
  },
  {
    name: 'High Debt Ratio (High Risk)',
    age: 26,
    income: 300000,
    credit_score: 540,
    loan_amount: 2500000,
    existing_debt: 900000,
    employment_years: 1,
    previous_default: 1,
  },
];

export default function CreditRisk() {
  const [searchParams] = useSearchParams();
  const customerIdParam = searchParams.get('customerId');

  const [formData, setFormData] = useState(DEFAULT_FORM);
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState(null);
  const [error, setError] = useState(null);
  const [successMsg, setSuccessMsg] = useState(null);

  // If customerId is provided, try loading customer from backend
  useEffect(() => {
    if (customerIdParam) {
      api.getCustomers()
        .then((res) => {
          const match = (res.data || []).find(
            (c) => String(c.id) === String(customerIdParam)
          );
          if (match) {
            setFormData({
              age: match.age || 30,
              income: match.income || 500000,
              credit_score: match.credit_score || 650,
              loan_amount: match.loan_amount || 1000000,
              existing_debt: match.existing_debt || 200000,
              employment_years: match.employment_years || 4,
              previous_default: match.previous_default ? 1 : 0,
            });
            setSuccessMsg(`Loaded details for customer #${match.id}: ${match.name}`);
          }
        })
        .catch(() => {});
    }
  }, [customerIdParam]);

  const handleChange = (e) => {
    const { name, value, type } = e.target;
    setFormData((prev) => ({
      ...prev,
      [name]:
        type === 'number'
          ? value === '' ? '' : Number(value)
          : value,
    }));
  };

  const handleProfileSelect = (profile) => {
    setFormData({
      age: profile.age,
      income: profile.income,
      credit_score: profile.credit_score,
      loan_amount: profile.loan_amount,
      existing_debt: profile.existing_debt,
      employment_years: profile.employment_years,
      previous_default: profile.previous_default,
    });
    setResult(null);
    setError(null);
    setSuccessMsg(`Applied benchmark: ${profile.name}`);
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError(null);
    setSuccessMsg(null);

    // Basic client validation
    if (formData.income <= 0) {
      setError('Annual Income must be greater than 0');
      return;
    }
    if (formData.credit_score < 300 || formData.credit_score > 850) {
      setError('Credit Score must be between 300 and 850');
      return;
    }

    setLoading(true);

    try {
      const payload = {
        age: parseInt(formData.age, 10),
        income: parseFloat(formData.income),
        credit_score: parseInt(formData.credit_score, 10),
        loan_amount: parseFloat(formData.loan_amount),
        existing_debt: parseFloat(formData.existing_debt),
        employment_years: parseFloat(formData.employment_years),
        previous_default: parseInt(formData.previous_default, 10),
      };

      const response = await api.predictRisk(payload);
      setResult(response.data);
      setSuccessMsg('Risk prediction generated successfully by ML model.');
    } catch (err) {
      setError(err.message || 'Failed to analyze credit risk. Please check backend status.');
    } finally {
      setLoading(false);
    }
  };

  // Prepare chart data from probabilities
  const chartData = result?.probabilities
    ? Object.entries(result.probabilities).map(([key, val]) => ({
        risk: key.toUpperCase(),
        probability: Number(val),
        color:
          key.toUpperCase() === 'LOW'
            ? '#16A34A'
            : key.toUpperCase() === 'MEDIUM'
            ? '#F59E0B'
            : '#DC2626',
      }))
    : [];

  // Computed ratios
  const debtToIncome =
    formData.income > 0 ? (formData.existing_debt / formData.income).toFixed(2) : 0;
  const loanToIncome =
    formData.income > 0 ? (formData.loan_amount / formData.income).toFixed(2) : 0;

  return (
    <div className="space-y-6">
      {/* Page Header */}
      <div className="pb-3 border-b border-slate-200/80">
        <div className="flex items-center gap-2 text-xs font-semibold uppercase tracking-wider text-blue-600 mb-1">
          <Sparkles className="w-3.5 h-3.5" />
          <span>Real-Time ML Decision Engine</span>
        </div>
        <h1 className="text-2xl font-extrabold text-slate-900 tracking-tight">
          Credit Risk Assessment
        </h1>
        <p className="text-xs sm:text-sm text-slate-500 mt-0.5">
          Evaluate customer creditworthiness using AI-powered risk prediction.
        </p>
      </div>

      {error && <Toast type="error" message={error} onClose={() => setError(null)} />}
      {successMsg && <Toast type="success" message={successMsg} onClose={() => setSuccessMsg(null)} />}

      {/* Preset Profiles Bar */}
      <div className="bg-white rounded-xl border border-slate-200/90 p-4 shadow-card flex flex-col sm:flex-row items-start sm:items-center justify-between gap-3">
        <div className="flex items-center gap-2 text-xs font-bold text-slate-700">
          <UserCheck className="w-4 h-4 text-blue-600" />
          <span>Quick Benchmark Profiles:</span>
        </div>
        <div className="flex flex-wrap items-center gap-2">
          {SAMPLE_PROFILES.map((p, idx) => (
            <button
              key={idx}
              type="button"
              onClick={() => handleProfileSelect(p)}
              className="text-xs px-3 py-1.5 rounded-lg bg-slate-50 border border-slate-200 text-slate-700 hover:bg-blue-50 hover:border-blue-300 hover:text-blue-700 transition-all font-semibold shadow-xs"
            >
              {p.name}
            </button>
          ))}
        </div>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-12 gap-6">
        {/* Left Column: Form */}
        <div className="lg:col-span-6 xl:col-span-7">
          <form
            onSubmit={handleSubmit}
            className="bg-white rounded-xl border border-slate-200/90 p-6 shadow-card space-y-5"
          >
            <div className="border-b border-slate-100 pb-3">
              <h2 className="text-base font-extrabold text-slate-900 tracking-tight">
                Borrower Financial Profile
              </h2>
              <p className="text-xs text-slate-500">
                Provide accurate borrower income, debt obligations, and credit history.
              </p>
            </div>

            {/* Section 1: Personal Information */}
            <div>
              <span className="text-[11px] font-bold text-slate-400 uppercase tracking-widest block mb-3">
                1. Personal Information
              </span>
              <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
                <div>
                  <label className="label">
                    Age <span className="text-rose-500">*</span>
                  </label>
                  <input
                    type="number"
                    name="age"
                    min="18"
                    max="100"
                    required
                    value={formData.age}
                    onChange={handleChange}
                    className="input-field"
                    placeholder="e.g. 32"
                  />
                  <p className="text-[11px] text-slate-400 mt-1">Applicant age in years</p>
                </div>

                <div>
                  <label className="label">
                    Employment Duration <span className="text-rose-500">*</span>
                  </label>
                  <div className="relative">
                    <input
                      type="number"
                      step="0.5"
                      name="employment_years"
                      min="0"
                      max="50"
                      required
                      value={formData.employment_years}
                      onChange={handleChange}
                      className="input-field pr-12"
                      placeholder="e.g. 5"
                    />
                    <span className="absolute right-3 top-2.5 text-xs text-slate-400 font-medium">
                      years
                    </span>
                  </div>
                  <p className="text-[11px] text-slate-400 mt-1">Total continuous employment</p>
                </div>

                <div>
                  <label className="label">
                    Credit Score (CIBIL/FICO) <span className="text-rose-500">*</span>
                  </label>
                  <input
                    type="number"
                    name="credit_score"
                    min="300"
                    max="850"
                    required
                    value={formData.credit_score}
                    onChange={handleChange}
                    className="input-field"
                    placeholder="300 - 850"
                  />
                  <p className="text-[11px] text-slate-400 mt-1">Valid range: 300 to 850</p>
                </div>

                <div>
                  <label className="label">
                    Previous Loan Default <span className="text-rose-500">*</span>
                  </label>
                  <select
                    name="previous_default"
                    value={formData.previous_default}
                    onChange={handleChange}
                    className="input-field font-medium"
                  >
                    <option value="0">No (Clean Repayment History)</option>
                    <option value="1">Yes (Past Default Recorded)</option>
                  </select>
                  <p className="text-[11px] text-slate-400 mt-1">Historical write-off or 90+ DPD</p>
                </div>
              </div>
            </div>

            {/* Section 2: Financial Information */}
            <div className="pt-2">
              <span className="text-[11px] font-bold text-slate-400 uppercase tracking-widest block mb-3">
                2. Financial & Debt Obligations
              </span>
              <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
                <div>
                  <label className="label">
                    Annual Gross Income (INR) <span className="text-rose-500">*</span>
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
                      placeholder="e.g. 650000"
                    />
                  </div>
                  <p className="text-[11px] text-slate-400 mt-1 font-mono">
                    {formatINR(formData.income)} per annum
                  </p>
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
                      min="1000"
                      required
                      value={formData.loan_amount}
                      onChange={handleChange}
                      className="input-field pl-8 font-mono font-medium"
                      placeholder="e.g. 1200000"
                    />
                  </div>
                  <p className="text-[11px] text-slate-400 mt-1 font-mono">
                    {formatINR(formData.loan_amount)} sanction
                  </p>
                </div>

                <div className="sm:col-span-2">
                  <label className="label">
                    Existing Active Debt (INR) <span className="text-rose-500">*</span>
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
                      placeholder="e.g. 250000"
                    />
                  </div>
                  <p className="text-[11px] text-slate-400 mt-1 font-mono">
                    Outstanding balance across all credit lines ({formatINR(formData.existing_debt)})
                  </p>
                </div>
              </div>
            </div>

            {/* Calculated Ratios Preview */}
            <div className="p-3.5 bg-gradient-to-r from-slate-50 to-blue-50/40 rounded-xl border border-slate-200/80 grid grid-cols-2 gap-3 text-xs">
              <div>
                <span className="text-slate-500 block font-medium">Debt-to-Income (DTI):</span>
                <span className="font-extrabold text-slate-900 text-sm font-mono">{debtToIncome}x</span>
              </div>
              <div>
                <span className="text-slate-500 block font-medium">Loan-to-Income (LTI):</span>
                <span className="font-extrabold text-slate-900 text-sm font-mono">{loanToIncome}x</span>
              </div>
            </div>

            {/* Submit Action */}
            <div className="pt-2 flex items-center justify-between gap-4">
              <button
                type="button"
                onClick={() => {
                  setFormData(DEFAULT_FORM);
                  setResult(null);
                  setError(null);
                }}
                className="btn-secondary"
              >
                <RotateCcw className="w-3.5 h-3.5" />
                Reset
              </button>

              <button
                type="submit"
                disabled={loading}
                className="btn-primary"
              >
                {loading ? (
                  <LoadingSpinner size="sm" inline message="Running Model Inference..." />
                ) : (
                  <>
                    <Send className="w-3.5 h-3.5" />
                    Analyze Credit Risk
                  </>
                )}
              </button>
            </div>
          </form>
        </div>

        {/* Right Column: Prediction Result Panel */}
        <div className="lg:col-span-6 xl:col-span-5 space-y-6">
          {result ? (
            <div className="bg-white rounded-xl border border-slate-200/90 p-6 shadow-card hover:shadow-card-hover transition-all duration-200 space-y-6 animate-fadeIn">
              <div className="border-b border-slate-100 pb-4 flex items-center justify-between">
                <div>
                  <span className="text-[11px] font-bold text-slate-400 uppercase tracking-widest">
                    Model Decision Result
                  </span>
                  <h3 className="text-lg font-extrabold text-slate-900 mt-0.5">
                    Credit Risk Assessment
                  </h3>
                </div>
                <RiskBadge level={result.risk_level} size="lg" showIcon />
              </div>

              {/* Main Classification Card with rich color coding */}
              <div
                className={`p-6 rounded-xl border-2 flex flex-col items-center justify-center text-center shadow-xs ${
                  result.risk_level?.toUpperCase() === 'LOW'
                    ? 'bg-gradient-to-b from-emerald-50/80 to-emerald-50/30 border-emerald-300 text-emerald-950'
                    : result.risk_level?.toUpperCase() === 'MEDIUM'
                    ? 'bg-gradient-to-b from-amber-50/80 to-amber-50/30 border-amber-300 text-amber-950'
                    : 'bg-gradient-to-b from-rose-50/80 to-rose-50/30 border-rose-300 text-rose-950'
                }`}
              >
                <span className="text-[11px] font-bold uppercase tracking-widest text-slate-600">
                  Predicted Risk Classification
                </span>
                <span
                  className={`text-3xl font-extrabold tracking-tight mt-1 ${
                    result.risk_level?.toUpperCase() === 'LOW'
                      ? 'text-emerald-700'
                      : result.risk_level?.toUpperCase() === 'MEDIUM'
                      ? 'text-amber-800'
                      : 'text-rose-700'
                  }`}
                >
                  {result.risk_level?.toUpperCase()} RISK
                </span>
                <p className="text-xs text-slate-600 mt-2 max-w-xs font-medium leading-relaxed">
                  {result.risk_level?.toUpperCase() === 'LOW'
                    ? 'Application meets prime risk tolerances. Favorable leverage ratios and strong repayment probability.'
                    : result.risk_level?.toUpperCase() === 'MEDIUM'
                    ? 'Elevated financial obligations or moderate credit score. Additional guarantor review or collateral recommended.'
                    : 'Significant credit risk profile detected. Elevated default probability requiring underwriter review.'}
                </p>
              </div>

              {/* Probability Breakdown Bar Chart */}
              {chartData.length > 0 && (
                <div>
                  <h4 className="text-[11px] font-bold uppercase tracking-widest text-slate-500 mb-2">
                    Class Probabilities (Random Forest / Spark Pipeline)
                  </h4>
                  <div className="h-44 w-full">
                    <ResponsiveContainer width="100%" height="100%">
                      <BarChart
                        data={chartData}
                        layout="vertical"
                        margin={{ top: 5, right: 30, left: 40, bottom: 5 }}
                      >
                        <XAxis
                          type="number"
                          domain={[0, 100]}
                          unit="%"
                          tick={{ fontSize: 11, fill: '#64748B' }}
                        />
                        <YAxis
                          type="category"
                          dataKey="risk"
                          tick={{ fontSize: 11, fontWeight: 700, fill: '#1E293B' }}
                        />
                        <Tooltip
                          formatter={(val) => [`${val}%`, 'Probability']}
                          contentStyle={{
                            backgroundColor: '#FFFFFF',
                            borderRadius: '10px',
                            border: '1px solid #E2E8F0',
                            boxShadow: '0 4px 12px rgba(15, 23, 42, 0.08)',
                            fontSize: '12px',
                            fontWeight: 600,
                          }}
                        />
                        <Bar dataKey="probability" radius={[0, 6, 6, 0]} barSize={22}>
                          {chartData.map((entry, index) => (
                            <Cell key={`cell-${index}`} fill={entry.color} />
                          ))}
                        </Bar>
                      </BarChart>
                    </ResponsiveContainer>
                  </div>
                </div>
              )}

              {/* Probability Summary Numbers */}
              <div className="grid grid-cols-3 gap-2.5 text-center pt-1 border-t border-slate-100">
                {Object.entries(result.probabilities || {}).map(([cls, prob]) => {
                  const upper = cls.toUpperCase();
                  const isHigh = upper === 'HIGH';
                  const isLow = upper === 'LOW';
                  return (
                    <div
                      key={cls}
                      className={`p-3 rounded-xl border ${
                        isLow
                          ? 'bg-emerald-50/60 border-emerald-200'
                          : isHigh
                          ? 'bg-rose-50/60 border-rose-200'
                          : 'bg-amber-50/60 border-amber-200'
                      }`}
                    >
                      <span className="text-[10px] font-bold text-slate-500 uppercase block tracking-wider">
                        {cls}
                      </span>
                      <span
                        className={`text-lg font-extrabold font-mono ${
                          isLow
                            ? 'text-emerald-700'
                            : isHigh
                            ? 'text-rose-700'
                            : 'text-amber-700'
                        }`}
                      >
                        {prob}%
                      </span>
                    </div>
                  );
                })}
              </div>

              {/* Customer Financial Summary */}
              <div className="p-4 bg-slate-50/80 rounded-xl border border-slate-200/80 space-y-2 text-xs">
                <span className="font-extrabold text-slate-800 uppercase tracking-widest text-[10px] block">
                  Application Summary
                </span>
                <div className="flex justify-between py-1 border-b border-slate-200/60">
                  <span className="text-slate-500">Applicant Age / Exp:</span>
                  <span className="font-semibold text-slate-800">
                    {formData.age} yrs / {formData.employment_years} yrs exp
                  </span>
                </div>
                <div className="flex justify-between py-1 border-b border-slate-200/60">
                  <span className="text-slate-500">Annual Income:</span>
                  <span className="font-semibold text-slate-800 font-mono">{formatINR(formData.income)}</span>
                </div>
                <div className="flex justify-between py-1 border-b border-slate-200/60">
                  <span className="text-slate-500">Requested Loan:</span>
                  <span className="font-semibold text-slate-800 font-mono">{formatINR(formData.loan_amount)}</span>
                </div>
                <div className="flex justify-between py-1 border-b border-slate-200/60">
                  <span className="text-slate-500">Existing Debt:</span>
                  <span className="font-semibold text-slate-800 font-mono">{formatINR(formData.existing_debt)}</span>
                </div>
                <div className="flex justify-between py-1">
                  <span className="text-slate-500">Past Default:</span>
                  <span
                    className={`font-extrabold ${
                      formData.previous_default ? 'text-rose-600' : 'text-emerald-600'
                    }`}
                  >
                    {formData.previous_default ? 'YES (High Risk)' : 'NO (Clear)'}
                  </span>
                </div>
              </div>
            </div>
          ) : (
            <div className="bg-white rounded-xl border border-slate-200/90 p-8 shadow-card text-center flex flex-col items-center justify-center min-h-[420px]">
              <div className="w-14 h-14 rounded-2xl bg-gradient-to-tr from-blue-50 to-indigo-50 border border-blue-200 text-blue-600 flex items-center justify-center mb-4 shadow-xs">
                <ShieldCheck className="w-7 h-7" />
              </div>
              <h3 className="text-base font-extrabold text-slate-900 tracking-tight">
                No Assessment Performed Yet
              </h3>
              <p className="text-xs text-slate-500 max-w-sm mt-1 mb-4 leading-relaxed font-medium">
                Fill in the borrower details on the left and click &ldquo;Analyze Credit Risk&rdquo;
                to send the real-time payload to FastAPI on port 8000.
              </p>
              <div className="text-[11px] text-slate-400 bg-slate-50 px-3 py-1.5 rounded-lg border border-slate-200 font-mono">
                Connected Route: <code className="text-blue-600 font-bold">POST /predict-risk</code>
              </div>
            </div>
          )}
        </div>
      </div>
    </div>
  );
}
