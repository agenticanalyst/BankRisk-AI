import React, { useState } from 'react';
import {
  ShieldAlert,
  AlertTriangle,
  CheckCircle,
  Shield,
  Send,
  RotateCcw,
  Fingerprint,
  ScanEye,
  FileSearch,
  Activity,
  FileCheck,
  Sparkles,
} from 'lucide-react';
import api from '../services/api';
import RiskBadge from '../components/RiskBadge';
import LoadingSpinner from '../components/LoadingSpinner';
import Toast from '../components/Toast';
import { formatINR } from '../utils/formatters';

const DEFAULT_FORM = {
  age: 27,
  income: 300000,
  credit_score: 520,
  loan_amount: 3200000,
  existing_debt: 1900000,
  employment_years: 1.0,
  previous_default: 1,
};

export default function FraudRisk() {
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
      setError('Annual income must be greater than 0 for fraud ratio screening');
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

      const response = await api.getFraudRisk(payload);
      setResult(response.data);
    } catch (err) {
      setError(err.message || 'Failed to screen fraud signals.');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="space-y-6">
      {/* Page Header */}
      <div className="pb-3 border-b border-slate-200/80">
        <div className="flex items-center gap-2 text-xs font-semibold uppercase tracking-wider text-rose-600 mb-1">
          <Sparkles className="w-3.5 h-3.5" />
          <span>Heuristic Stacking & Anomaly Intelligence</span>
        </div>
        <h1 className="text-2xl font-extrabold text-slate-900 tracking-tight">
          Fraud Risk Signals & Anomalies
        </h1>
        <p className="text-xs sm:text-sm text-slate-500 mt-0.5">
          Rule-based anomaly detection, loan stacking indicators, and identity risk checks.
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
              <h2 className="text-base font-extrabold text-slate-900 tracking-tight flex items-center gap-2">
                <ScanEye className="w-4 h-4 text-rose-600" />
                Applicant Screening Inputs
              </h2>
              <p className="text-xs text-slate-500">
                Run heuristic rule engine against potential fraudulent credit applications.
              </p>
            </div>

            <div>
              <label className="label">Applicant Age</label>
              <input
                type="number"
                name="age"
                value={formData.age}
                onChange={handleChange}
                className="input-field"
              />
            </div>

            <div>
              <label className="label">Annual Gross Income (INR)</label>
              <input
                type="number"
                name="income"
                value={formData.income}
                onChange={handleChange}
                className="input-field font-mono font-medium"
              />
            </div>

            <div>
              <label className="label">Requested Loan Amount (INR)</label>
              <input
                type="number"
                name="loan_amount"
                value={formData.loan_amount}
                onChange={handleChange}
                className="input-field font-mono font-medium"
              />
            </div>

            <div>
              <label className="label">Existing Outstanding Debt (INR)</label>
              <input
                type="number"
                name="existing_debt"
                value={formData.existing_debt}
                onChange={handleChange}
                className="input-field font-mono font-medium"
              />
            </div>

            <div className="grid grid-cols-2 gap-3">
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
                <label className="label">Employment (Yrs)</label>
                <input
                  type="number"
                  step="0.5"
                  name="employment_years"
                  value={formData.employment_years}
                  onChange={handleChange}
                  className="input-field font-medium"
                />
              </div>
            </div>

            <div>
              <label className="label">Previous Loan Default</label>
              <select
                name="previous_default"
                value={formData.previous_default}
                onChange={handleChange}
                className="input-field font-medium"
              >
                <option value="0">No Past Defaults</option>
                <option value="1">Past Default Detected</option>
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
              <button type="submit" disabled={loading} className="btn-danger">
                {loading ? <LoadingSpinner size="sm" inline message="Scanning..." /> : 'Scan Fraud Signals'}
              </button>
            </div>
          </form>
        </div>

        {/* Right Column: Fraud Results */}
        <div className="lg:col-span-7 space-y-6">
          {result ? (
            <div className="space-y-6 animate-fadeIn">
              {/* Main Score & Recommendation Card */}
              <div className="bg-white rounded-xl border border-slate-200/90 p-6 shadow-card hover:shadow-card-hover transition-all duration-200">
                <div className="flex items-center justify-between pb-4 border-b border-slate-100">
                  <div>
                    <span className="text-[11px] font-bold text-slate-400 uppercase tracking-widest">
                      Fraud Screening Engine
                    </span>
                    <h3 className="text-lg font-extrabold text-slate-900 mt-0.5">
                      Risk Classification
                    </h3>
                  </div>
                  <RiskBadge level={result.fraud_risk_level} size="lg" showIcon />
                </div>

                <div className="grid grid-cols-1 sm:grid-cols-12 gap-6 mt-6 items-center">
                  {/* Gauge */}
                  <div className="sm:col-span-4 flex flex-col items-center justify-center p-3">
                    <div className="relative w-32 h-32 flex items-center justify-center">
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
                            result.fraud_score >= 60
                              ? 'text-rose-600'
                              : result.fraud_score >= 30
                              ? 'text-amber-500'
                              : 'text-emerald-500'
                          }
                          strokeWidth="9"
                          strokeDasharray={264}
                          strokeDashoffset={264 - (264 * result.fraud_score) / 100}
                          strokeLinecap="round"
                          stroke="currentColor"
                          fill="transparent"
                          style={{ transition: 'stroke-dashoffset 1s ease-in-out' }}
                        />
                      </svg>
                      <div className="absolute flex flex-col items-center justify-center">
                        <span className="text-2xl font-extrabold text-slate-900 tracking-tight font-mono">
                          {result.fraud_score}
                        </span>
                        <span className="text-[10px] font-bold text-slate-400 uppercase tracking-wider">
                          / 100 Score
                        </span>
                      </div>
                    </div>
                    <span className="text-xs font-bold text-slate-700 mt-2 uppercase tracking-wide">
                      {result.fraud_risk_level} SEVERITY
                    </span>
                  </div>

                  {/* Recommendation Box */}
                  <div className="sm:col-span-8 p-4 bg-gradient-to-r from-slate-50 to-blue-50/20 rounded-xl border border-slate-200/80 space-y-2">
                    <span className="text-[11px] font-bold text-slate-700 uppercase tracking-wider block">
                      Underwriter Protocol Recommendation:
                    </span>
                    <p className="text-xs text-slate-800 leading-relaxed font-semibold">
                      {result.recommendation}
                    </p>
                    <div className="pt-2 flex flex-wrap gap-2 text-[11px] text-slate-500 font-mono">
                      <span className="px-2 py-0.5 bg-white rounded border border-slate-200 font-semibold text-slate-700">
                        DTI: {result.metrics?.debt_to_income}x
                      </span>
                      <span className="px-2 py-0.5 bg-white rounded border border-slate-200 font-semibold text-slate-700">
                        LTI: {result.metrics?.loan_to_income}x
                      </span>
                      <span className="px-2 py-0.5 bg-white rounded border border-slate-200 font-semibold text-slate-700">
                        Score: {result.metrics?.credit_score}
                      </span>
                    </div>
                  </div>
                </div>
              </div>

              {/* Signals Table */}
              <div className="bg-white rounded-xl border border-slate-200/90 p-6 shadow-card space-y-3">
                <div className="flex items-center justify-between pb-3 border-b border-slate-100">
                  <div className="flex items-center gap-2">
                    <div className="p-1.5 rounded-lg bg-rose-50 text-rose-600 border border-rose-100">
                      <ShieldAlert className="w-4 h-4" />
                    </div>
                    <h3 className="text-sm font-extrabold text-slate-900">
                      Flagged Suspicious Activity Signals ({result.signals?.length || 0})
                    </h3>
                  </div>
                  <span className="text-[11px] text-slate-400 font-medium">
                    Heuristic Ruleset
                  </span>
                </div>

                {(!result.signals || result.signals.length === 0) ? (
                  <div className="p-4 bg-emerald-50 rounded-xl border border-emerald-200 text-xs text-emerald-800 flex items-center gap-3">
                    <CheckCircle className="w-5 h-5 text-emerald-600" />
                    <span className="font-semibold">No fraud or stacking signals triggered for this applicant.</span>
                  </div>
                ) : (
                  <div className="space-y-3">
                    {result.signals.map((sig, idx) => (
                      <div
                        key={idx}
                        className="p-3.5 bg-slate-50/80 rounded-xl border border-slate-200/80 flex items-center justify-between gap-4"
                      >
                        <div className="flex items-center gap-3">
                          <span
                            className={`w-2.5 h-2.5 rounded-full flex-shrink-0 ${
                              sig.severity === 'HIGH'
                                ? 'bg-rose-600 ring-2 ring-rose-200'
                                : sig.severity === 'MEDIUM'
                                ? 'bg-amber-500 ring-2 ring-amber-200'
                                : 'bg-blue-500 ring-2 ring-blue-200'
                            }`}
                          />
                          <span className="text-xs font-bold text-slate-900">
                            {sig.signal}
                          </span>
                        </div>
                        <span
                          className={`text-[10px] font-extrabold px-2.5 py-0.5 rounded-full uppercase tracking-wider flex-shrink-0 ${
                            sig.severity === 'HIGH'
                              ? 'bg-rose-100 text-rose-800 border border-rose-200'
                              : sig.severity === 'MEDIUM'
                              ? 'bg-amber-100 text-amber-800 border border-amber-200'
                              : 'bg-blue-100 text-blue-800 border border-blue-200'
                          }`}
                        >
                          {sig.severity} SEVERITY
                        </span>
                      </div>
                    ))}
                  </div>
                )}
              </div>
            </div>
          ) : (
            <div className="bg-white rounded-xl border border-slate-200/90 p-8 shadow-card text-center flex flex-col items-center justify-center min-h-[420px]">
              <div className="w-14 h-14 rounded-2xl bg-gradient-to-tr from-rose-50 to-orange-50 border border-rose-200 text-rose-600 flex items-center justify-center mb-4 shadow-xs">
                <ScanEye className="w-7 h-7" />
              </div>
              <h3 className="text-base font-extrabold text-slate-900 tracking-tight">
                No Fraud Scan Executed
              </h3>
              <p className="text-xs text-slate-500 max-w-sm mt-1 mb-4 leading-relaxed font-medium">
                Click &ldquo;Scan Fraud Signals&rdquo; to test against debt leverage spikes, income disparity
                flags, and past default records.
              </p>
              <div className="text-[11px] text-slate-400 bg-slate-50 px-3 py-1.5 rounded-lg border border-slate-200 font-mono">
                Connected Route: <code className="text-blue-600 font-bold">POST /api/fraud-risk</code>
              </div>
            </div>
          )}
        </div>
      </div>
    </div>
  );
}
