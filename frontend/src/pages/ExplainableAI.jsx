import React, { useState } from 'react';
import {
  BrainCircuit,
  AlertTriangle,
  CheckCircle2,
  TrendingDown,
  TrendingUp,
  Info,
  Send,
  RotateCcw,
  Shield,
  Layers,
  ArrowUpRight,
  ArrowDownRight,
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
import { formatINR } from '../utils/formatters';

const DEFAULT_FORM = {
  age: 34,
  income: 500000,
  credit_score: 590,
  loan_amount: 1800000,
  existing_debt: 600000,
  employment_years: 1.5,
  previous_default: 1,
};

// Trained model feature importance from Backend/reports/feature_importance.csv
const MODEL_FEATURE_IMPORTANCE = [
  { feature: 'Credit Score', importance: 37.5, color: '#173B67' },
  { feature: 'Debt-to-Income', importance: 14.2, color: '#2563EB' },
  { feature: 'Loan-to-Income', importance: 11.7, color: '#3B82F6' },
  { feature: 'Annual Income', importance: 8.7, color: '#6366F1' },
  { feature: 'Total Obligations', importance: 7.7, color: '#0D9488' },
  { feature: 'Existing Debt', importance: 6.4, color: '#93C5FD' },
  { feature: 'Loan Amount', importance: 5.0, color: '#CBD5E1' },
  { feature: 'Employment Years', importance: 4.6, color: '#94A3B8' },
  { feature: 'Applicant Age', importance: 3.1, color: '#64748B' },
  { feature: 'Previous Default', importance: 1.0, color: '#475569' },
];

export default function ExplainableAI() {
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

      const response = await api.explainRisk(payload);
      setResult(response.data);
    } catch (err) {
      setError(err.message || 'Failed to explain risk factors.');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="space-y-6">
      {/* Page Header */}
      <div className="pb-3 border-b border-slate-200/80">
        <div className="flex items-center gap-2 text-xs font-semibold uppercase tracking-wider text-indigo-600 mb-1">
          <Sparkles className="w-3.5 h-3.5" />
          <span>Transparent Model Attribution</span>
        </div>
        <h1 className="text-2xl font-extrabold text-slate-900 tracking-tight">
          Explainable AI (XAI) & Attribution
        </h1>
        <p className="text-xs sm:text-sm text-slate-500 mt-0.5">
          Interpret model reasoning, risk drivers, and transparent decision attribution.
        </p>
      </div>

      {error && <Toast type="error" message={error} onClose={() => setError(null)} />}

      <div className="grid grid-cols-1 lg:grid-cols-12 gap-6">
        {/* Left Column: Form */}
        <div className="lg:col-span-5">
          <form
            onSubmit={handleSubmit}
            className="bg-white rounded-xl border border-slate-200/90 p-6 shadow-card space-y-4"
          >
            <div className="border-b border-slate-100 pb-3">
              <h2 className="text-base font-extrabold text-slate-900 tracking-tight">
                Profile Parameters to Explain
              </h2>
              <p className="text-xs text-slate-500">
                Submit applicant data to identify adverse risk factors and positive offsets.
              </p>
            </div>

            <div className="grid grid-cols-2 gap-3">
              <div>
                <label className="label">Age</label>
                <input
                  type="number"
                  name="age"
                  value={formData.age}
                  onChange={handleChange}
                  className="input-field"
                />
              </div>
              <div>
                <label className="label">Employment (Yrs)</label>
                <input
                  type="number"
                  step="0.5"
                  name="employment_years"
                  value={formData.employment_years}
                  onChange={handleChange}
                  className="input-field"
                />
              </div>
            </div>

            <div>
              <label className="label">Credit Score</label>
              <input
                type="number"
                name="credit_score"
                value={formData.credit_score}
                onChange={handleChange}
                className="input-field font-mono font-medium"
              />
            </div>

            <div>
              <label className="label">Annual Income (INR)</label>
              <input
                type="number"
                name="income"
                value={formData.income}
                onChange={handleChange}
                className="input-field font-mono font-medium"
              />
            </div>

            <div>
              <label className="label">Requested Loan (INR)</label>
              <input
                type="number"
                name="loan_amount"
                value={formData.loan_amount}
                onChange={handleChange}
                className="input-field font-mono font-medium"
              />
            </div>

            <div>
              <label className="label">Existing Debt (INR)</label>
              <input
                type="number"
                name="existing_debt"
                value={formData.existing_debt}
                onChange={handleChange}
                className="input-field font-mono font-medium"
              />
            </div>

            <div>
              <label className="label">Past Default History</label>
              <select
                name="previous_default"
                value={formData.previous_default}
                onChange={handleChange}
                className="input-field font-medium"
              >
                <option value="0">No Past Defaults</option>
                <option value="1">Past Default Recorded</option>
              </select>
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
                {loading ? <LoadingSpinner size="sm" inline message="Interpreting..." /> : 'Explain Risk Drivers'}
              </button>
            </div>
          </form>

          {/* Model Global Feature Importance */}
          <div className="bg-white rounded-xl border border-slate-200/90 p-5 shadow-card mt-6">
            <div className="mb-3">
              <h3 className="text-sm font-extrabold text-slate-900">
                Global Model Feature Weights
              </h3>
              <p className="text-[11px] text-slate-500">
                Gini impurity feature importances from trained Random Forest backend
              </p>
            </div>
            <div className="h-56 w-full">
              <ResponsiveContainer width="100%" height="100%">
                <BarChart
                  data={MODEL_FEATURE_IMPORTANCE}
                  layout="vertical"
                  margin={{ top: 5, right: 30, left: 65, bottom: 5 }}
                >
                  <XAxis type="number" unit="%" tick={{ fontSize: 10, fill: '#64748B' }} />
                  <YAxis
                    type="category"
                    dataKey="feature"
                    tick={{ fontSize: 10, fill: '#1E293B', fontWeight: 600 }}
                  />
                  <Tooltip
                    formatter={(val) => [`${val}%`, 'Importance Weight']}
                    contentStyle={{
                      backgroundColor: '#FFFFFF',
                      borderRadius: '10px',
                      border: '1px solid #E2E8F0',
                      boxShadow: '0 4px 12px rgba(15, 23, 42, 0.08)',
                      fontSize: '11px',
                      fontWeight: 600,
                    }}
                  />
                  <Bar dataKey="importance" radius={[0, 6, 6, 0]} barSize={14}>
                    {MODEL_FEATURE_IMPORTANCE.map((entry, index) => (
                      <Cell key={`cell-${index}`} fill={entry.color} />
                    ))}
                  </Bar>
                </BarChart>
              </ResponsiveContainer>
            </div>
          </div>
        </div>

        {/* Right Column: Explanation Breakdown */}
        <div className="lg:col-span-7 space-y-6">
          {result ? (
            <div className="space-y-6 animate-fadeIn">
              {/* Overall Explanation Banner */}
              <div className="bg-white rounded-xl border border-slate-200/90 p-6 shadow-card hover:shadow-card-hover transition-all duration-200">
                <div className="flex items-center gap-2 text-xs font-bold uppercase tracking-wider text-indigo-600 mb-2">
                  <BrainCircuit className="w-4 h-4 text-indigo-600" />
                  <span>XAI Attribution Summary</span>
                </div>
                <h3 className="text-lg font-extrabold text-slate-900 leading-snug">
                  {result.explanation}
                </h3>
                <div className="mt-4 pt-4 border-t border-slate-100 flex flex-wrap gap-4 text-xs">
                  <div className="p-3 bg-gradient-to-r from-slate-50 to-blue-50/40 rounded-xl border border-slate-200/80">
                    <span className="text-slate-500 block font-medium">Debt-to-Income (DTI):</span>
                    <span className="font-extrabold text-slate-900 text-sm font-mono">
                      {result.ratios?.debt_to_income}x
                    </span>
                  </div>
                  <div className="p-3 bg-gradient-to-r from-slate-50 to-indigo-50/40 rounded-xl border border-slate-200/80">
                    <span className="text-slate-500 block font-medium">Loan-to-Income (LTI):</span>
                    <span className="font-extrabold text-slate-900 text-sm font-mono">
                      {result.ratios?.loan_to_income}x
                    </span>
                  </div>
                </div>
              </div>

              {/* Adverse / Negative Risk Factors */}
              <div className="bg-white rounded-xl border border-slate-200/90 p-6 shadow-card">
                <div className="flex items-center justify-between pb-3 mb-4 border-b border-slate-100">
                  <div className="flex items-center gap-2">
                    <div className="p-1.5 rounded-lg bg-rose-50 text-rose-600 border border-rose-100">
                      <AlertTriangle className="w-4 h-4" />
                    </div>
                    <h3 className="text-sm font-extrabold text-slate-900">
                      Adverse Risk Drivers ({result.risk_factors?.length || 0})
                    </h3>
                  </div>
                  <span className="text-xs text-rose-700 font-bold bg-rose-50 px-2.5 py-0.5 rounded-full border border-rose-200 uppercase tracking-wide">
                    Increases Risk
                  </span>
                </div>

                {(!result.risk_factors || result.risk_factors.length === 0) ? (
                  <p className="text-xs text-slate-500 italic">
                    No major negative risk drivers detected for this profile.
                  </p>
                ) : (
                  <div className="space-y-3">
                    {result.risk_factors.map((factor, idx) => (
                      <div
                        key={idx}
                        className="p-4 bg-rose-50/40 rounded-xl border border-rose-100 flex items-start justify-between gap-4"
                      >
                        <div className="space-y-1">
                          <div className="flex items-center gap-2">
                            <span className="text-xs font-bold text-slate-900">
                              {factor.factor}
                            </span>
                            <span
                              className={`text-[10px] font-bold px-2 py-0.5 rounded-full uppercase tracking-wider ${
                                factor.impact === 'HIGH'
                                  ? 'bg-rose-100 text-rose-800 border border-rose-200'
                                  : 'bg-amber-100 text-amber-800 border border-amber-200'
                              }`}
                            >
                              {factor.impact} IMPACT
                            </span>
                          </div>
                          <p className="text-xs text-slate-600 font-medium">{factor.message}</p>
                        </div>
                        <div className="text-right flex-shrink-0">
                          <span className="text-xs font-mono font-bold text-slate-800">
                            {String(factor.value)}
                          </span>
                        </div>
                      </div>
                    ))}
                  </div>
                )}
              </div>

              {/* Positive Mitigating Factors */}
              <div className="bg-white rounded-xl border border-slate-200/90 p-6 shadow-card">
                <div className="flex items-center justify-between pb-3 mb-4 border-b border-slate-100">
                  <div className="flex items-center gap-2">
                    <div className="p-1.5 rounded-lg bg-emerald-50 text-emerald-600 border border-emerald-100">
                      <CheckCircle2 className="w-4 h-4" />
                    </div>
                    <h3 className="text-sm font-extrabold text-slate-900">
                      Mitigating Strengths ({result.positive_factors?.length || 0})
                    </h3>
                  </div>
                  <span className="text-xs text-emerald-700 font-bold bg-emerald-50 px-2.5 py-0.5 rounded-full border border-emerald-200 uppercase tracking-wide">
                    Reduces Risk
                  </span>
                </div>

                {(!result.positive_factors || result.positive_factors.length === 0) ? (
                  <p className="text-xs text-slate-500 italic">
                    No prominent positive offsets identified for this profile.
                  </p>
                ) : (
                  <div className="space-y-3">
                    {result.positive_factors.map((factor, idx) => (
                      <div
                        key={idx}
                        className="p-4 bg-emerald-50/40 rounded-xl border border-emerald-100 flex items-start justify-between gap-4"
                      >
                        <div className="space-y-1">
                          <div className="flex items-center gap-2">
                            <span className="text-xs font-bold text-slate-900">
                              {factor.factor}
                            </span>
                            <span className="text-[10px] font-bold px-2 py-0.5 rounded-full uppercase tracking-wider bg-emerald-100 text-emerald-800 border border-emerald-200">
                              POSITIVE
                            </span>
                          </div>
                          <p className="text-xs text-slate-600 font-medium">{factor.message}</p>
                        </div>
                        <div className="text-right flex-shrink-0">
                          <span className="text-xs font-mono font-bold text-slate-800">
                            {String(factor.value)}
                          </span>
                        </div>
                      </div>
                    ))}
                  </div>
                )}
              </div>
            </div>
          ) : (
            <div className="bg-white rounded-xl border border-slate-200/90 p-8 shadow-card text-center flex flex-col items-center justify-center min-h-[420px]">
              <div className="w-14 h-14 rounded-2xl bg-gradient-to-tr from-indigo-50 to-blue-50 border border-indigo-200 text-indigo-600 flex items-center justify-center mb-4 shadow-xs">
                <BrainCircuit className="w-7 h-7" />
              </div>
              <h3 className="text-base font-extrabold text-slate-900 tracking-tight">
                No Explanation Generated
              </h3>
              <p className="text-xs text-slate-500 max-w-sm mt-1 mb-4 leading-relaxed font-medium">
                Click &ldquo;Explain Risk Drivers&rdquo; to query the backend XAI module for individual
                positive and adverse decision factors.
              </p>
              <div className="text-[11px] text-slate-400 bg-slate-50 px-3 py-1.5 rounded-lg border border-slate-200 font-mono">
                Connected Route: <code className="text-blue-600 font-bold">POST /explain-risk</code>
              </div>
            </div>
          )}
        </div>
      </div>
    </div>
  );
}
