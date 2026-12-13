import React, { useState } from 'react';
import {
  GitCompare,
  ArrowRight,
  TrendingUp,
  TrendingDown,
  Lightbulb,
  CheckCircle2,
  Send,
  RotateCcw,
  Sparkles,
  Shield,
  CreditCard,
  Banknote,
  Wallet,
} from 'lucide-react';
import api from '../services/api';
import RiskBadge from '../components/RiskBadge';
import LoadingSpinner from '../components/LoadingSpinner';
import Toast from '../components/Toast';
import { formatINR, formatNumber } from '../utils/formatters';

const DEFAULT_FORM = {
  age: 30,
  income: 450000,
  credit_score: 580,
  loan_amount: 1800000,
  existing_debt: 500000,
  employment_years: 2.0,
  previous_default: 0,
};

export default function Counterfactual() {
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

      const response = await api.getCounterfactual(payload);
      setResult(response.data);
    } catch (err) {
      setError(err.message || 'Failed to generate counterfactual recommendations.');
    } finally {
      setLoading(false);
    }
  };

  const getSuggestionIcon = (change) => {
    if (change?.toLowerCase().includes('credit score')) return CreditCard;
    if (change?.toLowerCase().includes('debt')) return Wallet;
    if (change?.toLowerCase().includes('loan')) return Banknote;
    return Lightbulb;
  };

  return (
    <div className="space-y-6">
      {/* Page Header */}
      <div className="pb-3 border-b border-slate-200/80">
        <div className="flex items-center gap-2 text-xs font-semibold uppercase tracking-wider text-amber-600 mb-1">
          <Sparkles className="w-3.5 h-3.5" />
          <span>Algorithmic Remediation Engine</span>
        </div>
        <h1 className="text-2xl font-extrabold text-slate-900 tracking-tight">
          Counterfactual Recommendations
        </h1>
        <p className="text-xs sm:text-sm text-slate-500 mt-0.5">
          Actionable credit remedies to transition high-risk applicants toward approval tiers.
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
                Applicant Risk Baseline
              </h2>
              <p className="text-xs text-slate-500">
                Input applicant details to generate algorithmic counterfactual remedies.
              </p>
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
              <label className="label">Existing Active Debt (INR)</label>
              <input
                type="number"
                name="existing_debt"
                value={formData.existing_debt}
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
              <label className="label">Past Default</label>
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
                {loading ? (
                  <LoadingSpinner size="sm" inline message="Computing..." />
                ) : (
                  'Generate Remedies'
                )}
              </button>
            </div>
          </form>
        </div>

        {/* Right Column: Recommendations */}
        <div className="lg:col-span-7 space-y-6">
          {result ? (
            <div className="space-y-6 animate-fadeIn">
              {/* Baseline Evaluation Card */}
              <div className="bg-white rounded-xl border border-slate-200/90 p-6 shadow-card hover:shadow-card-hover transition-all duration-200">
                <span className="text-[11px] font-bold text-slate-400 uppercase tracking-widest block mb-1">
                  Baseline Evaluation
                </span>
                <div className="flex items-center justify-between mt-1">
                  <div>
                    <h3 className="text-lg font-extrabold text-slate-900">
                      Original Risk Classification
                    </h3>
                    <p className="text-xs text-slate-500 font-medium">
                      Evaluated without counterfactual interventions
                    </p>
                  </div>
                  <RiskBadge level={result.original_risk} size="lg" showIcon />
                </div>

                <div className="mt-4 pt-4 border-t border-slate-100 grid grid-cols-3 gap-2.5 text-center">
                  {Object.entries(result.original_probabilities || {}).map(([key, val]) => (
                    <div key={key} className="p-2.5 bg-slate-50 rounded-xl border border-slate-200/70">
                      <span className="text-[10px] font-bold text-slate-400 uppercase block tracking-wider">
                        {key}
                      </span>
                      <span className="text-xs font-mono font-bold text-slate-800">{val}%</span>
                    </div>
                  ))}
                </div>
              </div>

              {/* Counterfactual Suggestions List */}
              <div className="bg-white rounded-xl border border-slate-200/90 p-6 shadow-card space-y-4">
                <div className="border-b border-slate-100 pb-3 flex items-center justify-between">
                  <div>
                    <h3 className="text-sm font-extrabold text-slate-900">
                      Actionable Remediation Paths ({result.counterfactual_suggestions?.length || 0})
                    </h3>
                    <p className="text-xs text-slate-500">
                      Minimum parameter modifications identified to invert the risk tier
                    </p>
                  </div>
                  <Sparkles className="w-4 h-4 text-amber-500" />
                </div>

                {(!result.counterfactual_suggestions ||
                  result.counterfactual_suggestions.length === 0) ? (
                  <div className="p-4 bg-emerald-50 rounded-xl border border-emerald-200 text-xs text-emerald-800 flex items-center gap-3">
                    <CheckCircle2 className="w-5 h-5 flex-shrink-0 text-emerald-600" />
                    <div>
                      <span className="font-bold block">No Remediation Required</span>
                      <span>
                        Applicant is already in an optimal risk band ({result.original_risk}).
                      </span>
                    </div>
                  </div>
                ) : (
                  <div className="space-y-4">
                    {result.counterfactual_suggestions.map((sugg, idx) => {
                      const Icon = getSuggestionIcon(sugg.change);
                      const isCurrency =
                        sugg.change?.toLowerCase().includes('debt') ||
                        sugg.change?.toLowerCase().includes('loan');

                      return (
                        <div
                          key={idx}
                          className="p-4 rounded-xl border border-slate-200/90 bg-gradient-to-r from-slate-50 to-blue-50/20 hover:border-blue-300 transition-all space-y-3 shadow-xs"
                        >
                          <div className="flex items-start justify-between">
                            <div className="flex items-center gap-2.5">
                              <div className="p-2 rounded-lg bg-blue-50 text-blue-600 border border-blue-100 shadow-xs">
                                <Icon className="w-4 h-4" />
                              </div>
                              <div>
                                <h4 className="text-xs font-bold text-slate-900">
                                  {sugg.change}
                                </h4>
                                <span className="text-[11px] text-slate-500 font-medium">
                                  Intervention #{idx + 1}
                                </span>
                              </div>
                            </div>
                            <div className="flex items-center gap-1.5">
                              <span className="text-[11px] text-slate-400 font-medium">Yields:</span>
                              <RiskBadge level={sugg.predicted_risk} size="sm" />
                            </div>
                          </div>

                          {/* Value Transformation */}
                          <div className="flex items-center gap-3 p-3 bg-white rounded-lg border border-slate-200/80 text-xs">
                            <div className="flex-1">
                              <span className="text-[10px] text-slate-400 uppercase font-bold tracking-wider block">
                                Current Value
                              </span>
                              <span className="font-mono font-bold text-slate-700">
                                {isCurrency ? formatINR(sugg.from) : sugg.from}
                              </span>
                            </div>
                            <ArrowRight className="w-4 h-4 text-blue-600 flex-shrink-0" />
                            <div className="flex-1">
                              <span className="text-[10px] text-slate-400 uppercase font-bold tracking-wider block">
                                Required Target
                              </span>
                              <span className="font-mono font-extrabold text-emerald-600">
                                {isCurrency ? formatINR(sugg.to) : sugg.to}
                              </span>
                            </div>
                          </div>
                        </div>
                      );
                    })}
                  </div>
                )}
              </div>
            </div>
          ) : (
            <div className="bg-white rounded-xl border border-slate-200/90 p-8 shadow-card text-center flex flex-col items-center justify-center min-h-[420px]">
              <div className="w-14 h-14 rounded-2xl bg-gradient-to-tr from-amber-50 to-orange-50 border border-amber-200 text-amber-600 flex items-center justify-center mb-4 shadow-xs">
                <GitCompare className="w-7 h-7" />
              </div>
              <h3 className="text-base font-extrabold text-slate-900 tracking-tight">
                No Counterfactual Recommendations Yet
              </h3>
              <p className="text-xs text-slate-500 max-w-sm mt-1 mb-4 leading-relaxed font-medium">
                Click &ldquo;Generate Remedies&rdquo; to execute optimization loops that determine how to
                flip borderline or high-risk assessments into acceptable ranges.
              </p>
              <div className="text-[11px] text-slate-400 bg-slate-50 px-3 py-1.5 rounded-lg border border-slate-200 font-mono">
                Connected Route: <code className="text-blue-600 font-bold">POST /counterfactual</code>
              </div>
            </div>
          )}
        </div>
      </div>
    </div>
  );
}
