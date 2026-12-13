import React, { useState } from 'react';
import {
  SlidersHorizontal,
  RotateCcw,
  Sparkles,
  ArrowRight,
  TrendingDown,
  TrendingUp,
  CheckCircle,
  AlertTriangle,
  Send,
  Zap,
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
import { formatINR, formatNumber } from '../utils/formatters';

const BASELINE_VALUES = {
  age: 32,
  income: 600000,
  credit_score: 640,
  loan_amount: 1500000,
  existing_debt: 350000,
  employment_years: 3.5,
  previous_default: 0,
};

export default function WhatIfSimulation() {
  const [params, setParams] = useState(BASELINE_VALUES);
  const [baselineResult, setBaselineResult] = useState(null);
  const [simulatedResult, setSimulatedResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  const handleSliderChange = (name, value) => {
    setParams((prev) => ({
      ...prev,
      [name]: Number(value),
    }));
  };

  const runSimulation = async () => {
    setError(null);
    setLoading(true);

    try {
      let currentBaseline = baselineResult;
      if (!currentBaseline) {
        const baseRes = await api.whatIfSimulation(BASELINE_VALUES);
        currentBaseline = baseRes.data;
        setBaselineResult(currentBaseline);
      }

      const simRes = await api.whatIfSimulation(params);
      setSimulatedResult(simRes.data);
    } catch (err) {
      setError(err.message || 'Simulation execution failed.');
    } finally {
      setLoading(false);
    }
  };

  const handleResetToBaseline = () => {
    setParams(BASELINE_VALUES);
    setSimulatedResult(null);
  };

  const compareData = [
    {
      category: 'LOW',
      Baseline: baselineResult?.probabilities?.LOW || 0,
      Simulated: simulatedResult?.probabilities?.LOW || 0,
    },
    {
      category: 'MEDIUM',
      Baseline: baselineResult?.probabilities?.MEDIUM || 0,
      Simulated: simulatedResult?.probabilities?.MEDIUM || 0,
    },
    {
      category: 'HIGH',
      Baseline: baselineResult?.probabilities?.HIGH || 0,
      Simulated: simulatedResult?.probabilities?.HIGH || 0,
    },
  ];

  return (
    <div className="space-y-6">
      {/* Page Header */}
      <div className="pb-3 border-b border-slate-200/80 flex flex-col sm:flex-row sm:items-center justify-between gap-4">
        <div>
          <div className="flex items-center gap-2 text-xs font-semibold uppercase tracking-wider text-blue-600 mb-1">
            <Sparkles className="w-3.5 h-3.5" />
            <span>Interactive Scenario Modeler</span>
          </div>
          <h1 className="text-2xl font-extrabold text-slate-900 tracking-tight">
            What-If Financial Simulation Engine
          </h1>
          <p className="text-xs sm:text-sm text-slate-500 mt-0.5">
            Dynamically adjust borrower parameters to evaluate impact on risk probabilities.
          </p>
        </div>
        <div className="flex items-center gap-2">
          <button
            onClick={handleResetToBaseline}
            className="btn-secondary"
          >
            <RotateCcw className="w-3.5 h-3.5" />
            Reset Baseline
          </button>
          <button
            onClick={runSimulation}
            disabled={loading}
            className="btn-primary"
          >
            <Zap className="w-3.5 h-3.5" />
            {loading ? 'Simulating...' : 'Run Simulation'}
          </button>
        </div>
      </div>

      {error && <Toast type="error" message={error} onClose={() => setError(null)} />}

      <div className="grid grid-cols-1 lg:grid-cols-12 gap-6">
        {/* Left Column: Interactive Scenario Sliders */}
        <div className="lg:col-span-5 bg-white rounded-xl border border-slate-200/90 p-6 shadow-card space-y-6">
          <div className="border-b border-slate-100 pb-3">
            <h2 className="text-base font-extrabold text-slate-900 tracking-tight flex items-center gap-2">
              <SlidersHorizontal className="w-4 h-4 text-blue-600" />
              Adjustable Simulation Variables
            </h2>
            <p className="text-xs text-slate-500">
              Drag sliders to simulate modified borrower economics in real-time.
            </p>
          </div>

          {/* Slider 1: Credit Score */}
          <div className="space-y-2">
            <div className="flex justify-between items-center text-xs">
              <span className="font-bold text-slate-700">Credit Score</span>
              <span className="font-mono font-bold text-blue-600 bg-blue-50 px-2 py-0.5 rounded border border-blue-200">
                {params.credit_score}
              </span>
            </div>
            <input
              type="range"
              min="300"
              max="850"
              step="5"
              value={params.credit_score}
              onChange={(e) => handleSliderChange('credit_score', e.target.value)}
              className="w-full h-2 bg-slate-200 rounded-lg appearance-none cursor-pointer accent-blue-600"
            />
            <div className="flex justify-between text-[11px] text-slate-400 font-medium">
              <span>300 (Subprime)</span>
              <span>850 (Super Prime)</span>
            </div>
          </div>

          {/* Slider 2: Annual Income */}
          <div className="space-y-2">
            <div className="flex justify-between items-center text-xs">
              <span className="font-bold text-slate-700">Annual Income (INR)</span>
              <span className="font-mono font-bold text-slate-900">
                {formatINR(params.income)}
              </span>
            </div>
            <input
              type="range"
              min="100000"
              max="3000000"
              step="50000"
              value={params.income}
              onChange={(e) => handleSliderChange('income', e.target.value)}
              className="w-full h-2 bg-slate-200 rounded-lg appearance-none cursor-pointer accent-blue-600"
            />
            <div className="flex justify-between text-[11px] text-slate-400 font-medium">
              <span>₹1 Lakh</span>
              <span>₹30 Lakh</span>
            </div>
          </div>

          {/* Slider 3: Loan Amount */}
          <div className="space-y-2">
            <div className="flex justify-between items-center text-xs">
              <span className="font-bold text-slate-700">Requested Loan Amount</span>
              <span className="font-mono font-bold text-slate-900">
                {formatINR(params.loan_amount)}
              </span>
            </div>
            <input
              type="range"
              min="100000"
              max="5000000"
              step="50000"
              value={params.loan_amount}
              onChange={(e) => handleSliderChange('loan_amount', e.target.value)}
              className="w-full h-2 bg-slate-200 rounded-lg appearance-none cursor-pointer accent-blue-600"
            />
            <div className="flex justify-between text-[11px] text-slate-400 font-medium">
              <span>₹1 Lakh</span>
              <span>₹50 Lakh</span>
            </div>
          </div>

          {/* Slider 4: Existing Debt */}
          <div className="space-y-2">
            <div className="flex justify-between items-center text-xs">
              <span className="font-bold text-slate-700">Existing Active Debt</span>
              <span className="font-mono font-bold text-slate-900">
                {formatINR(params.existing_debt)}
              </span>
            </div>
            <input
              type="range"
              min="0"
              max="2000000"
              step="25000"
              value={params.existing_debt}
              onChange={(e) => handleSliderChange('existing_debt', e.target.value)}
              className="w-full h-2 bg-slate-200 rounded-lg appearance-none cursor-pointer accent-blue-600"
            />
            <div className="flex justify-between text-[11px] text-slate-400 font-medium">
              <span>₹0 (Debt Free)</span>
              <span>₹20 Lakh</span>
            </div>
          </div>

          {/* Slider 5: Employment Duration */}
          <div className="space-y-2">
            <div className="flex justify-between items-center text-xs">
              <span className="font-bold text-slate-700">Employment Duration</span>
              <span className="font-mono font-bold text-slate-900">
                {params.employment_years} Years
              </span>
            </div>
            <input
              type="range"
              min="0"
              max="25"
              step="0.5"
              value={params.employment_years}
              onChange={(e) => handleSliderChange('employment_years', e.target.value)}
              className="w-full h-2 bg-slate-200 rounded-lg appearance-none cursor-pointer accent-blue-600"
            />
            <div className="flex justify-between text-[11px] text-slate-400 font-medium">
              <span>0 Yrs</span>
              <span>25 Yrs</span>
            </div>
          </div>

          {/* Toggle: Previous Default */}
          <div className="pt-2 border-t border-slate-100 flex items-center justify-between">
            <span className="text-xs font-bold text-slate-700">
              Past Default History Recorded
            </span>
            <button
              type="button"
              onClick={() =>
                setParams((prev) => ({
                  ...prev,
                  previous_default: prev.previous_default ? 0 : 1,
                }))
              }
              className={`px-3 py-1.5 text-xs font-bold rounded-lg border transition-all ${
                params.previous_default
                  ? 'bg-rose-50 text-rose-700 border-rose-300'
                  : 'bg-emerald-50 text-emerald-700 border-emerald-300'
              }`}
            >
              {params.previous_default ? 'YES (Default)' : 'NO (Clean)'}
            </button>
          </div>
        </div>

        {/* Right Column: Comparative Results */}
        <div className="lg:col-span-7 space-y-6">
          {simulatedResult ? (
            <div className="space-y-6 animate-fadeIn">
              {/* Comparison Summary Card */}
              <div className="bg-white rounded-xl border border-slate-200/90 p-6 shadow-card hover:shadow-card-hover transition-all duration-200">
                <span className="text-[11px] font-bold text-slate-400 uppercase tracking-widest block mb-2">
                  Simulation Outcome
                </span>
                <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
                  {/* Baseline Outcome */}
                  <div className="p-4 rounded-xl bg-slate-50 border border-slate-200/80">
                    <span className="text-[11px] font-bold text-slate-500 uppercase tracking-wider block mb-1">
                      Baseline Scenario
                    </span>
                    <div className="flex items-center gap-2 mt-1">
                      <RiskBadge level={baselineResult?.risk_level || 'MEDIUM'} size="md" />
                      <span className="text-xs font-mono font-extrabold text-slate-800">
                        ({baselineResult?.risk_probability}%)
                      </span>
                    </div>
                    <div className="mt-3 text-[11px] text-slate-500 space-y-0.5 font-medium">
                      <div>Score: <span className="font-semibold text-slate-700">{BASELINE_VALUES.credit_score}</span></div>
                      <div>Debt: <span className="font-semibold text-slate-700">{formatINR(BASELINE_VALUES.existing_debt)}</span></div>
                    </div>
                  </div>

                  {/* Simulated Outcome */}
                  <div
                    className={`p-4 rounded-xl border-2 ${
                      simulatedResult.risk_level === 'LOW'
                        ? 'bg-emerald-50/50 border-emerald-300'
                        : simulatedResult.risk_level === 'MEDIUM'
                        ? 'bg-amber-50/50 border-amber-300'
                        : 'bg-rose-50/50 border-rose-300'
                    }`}
                  >
                    <span className="text-[11px] font-bold text-slate-700 uppercase tracking-wider block mb-1">
                      Simulated Scenario
                    </span>
                    <div className="flex items-center gap-2 mt-1">
                      <RiskBadge level={simulatedResult.risk_level} size="lg" />
                      <span className="text-sm font-mono font-extrabold text-slate-900">
                        ({simulatedResult.risk_probability}%)
                      </span>
                    </div>
                    <div className="mt-3 text-[11px] text-slate-600 space-y-0.5 font-medium">
                      <div>Score: <span className="font-bold text-slate-900">{params.credit_score}</span></div>
                      <div>Debt: <span className="font-bold text-slate-900">{formatINR(params.existing_debt)}</span></div>
                    </div>
                  </div>
                </div>
              </div>

              {/* Before vs After Probability Comparison Chart */}
              <div className="bg-white rounded-xl border border-slate-200/90 p-6 shadow-card hover:shadow-card-hover transition-all duration-200">
                <h3 className="text-sm font-extrabold text-slate-900 mb-1">
                  Probability Shift Comparison
                </h3>
                <p className="text-xs text-slate-500 mb-4">
                  Comparison between baseline and adjusted scenario across all 3 risk classes
                </p>

                <div className="h-64 w-full">
                  <ResponsiveContainer width="100%" height="100%">
                    <BarChart
                      data={compareData}
                      margin={{ top: 20, right: 30, left: 10, bottom: 5 }}
                    >
                      <XAxis dataKey="category" tick={{ fontSize: 12, fill: '#64748B', fontWeight: 600 }} />
                      <YAxis unit="%" tick={{ fontSize: 12, fill: '#64748B' }} />
                      <Tooltip
                        formatter={(val) => [`${val}%`]}
                        contentStyle={{
                          backgroundColor: '#FFFFFF',
                          borderRadius: '10px',
                          border: '1px solid #E2E8F0',
                          boxShadow: '0 4px 12px rgba(15, 23, 42, 0.08)',
                          fontSize: '12px',
                          fontWeight: 600,
                        }}
                      />
                      <Bar dataKey="Baseline" fill="#94A3B8" radius={[6, 6, 0, 0]} barSize={28} />
                      <Bar dataKey="Simulated" fill="#2563EB" radius={[6, 6, 0, 0]} barSize={28} />
                    </BarChart>
                  </ResponsiveContainer>
                </div>

                <div className="flex items-center justify-center gap-6 mt-3 text-xs">
                  <div className="flex items-center gap-2">
                    <span className="w-3 h-3 rounded bg-slate-400"></span>
                    <span className="text-slate-600 font-medium">Baseline Probabilities</span>
                  </div>
                  <div className="flex items-center gap-2">
                    <span className="w-3 h-3 rounded bg-blue-600"></span>
                    <span className="text-slate-800 font-bold">Simulated Probabilities</span>
                  </div>
                </div>
              </div>
            </div>
          ) : (
            <div className="bg-white rounded-xl border border-slate-200/90 p-8 shadow-card text-center flex flex-col items-center justify-center min-h-[420px]">
              <div className="w-14 h-14 rounded-2xl bg-gradient-to-tr from-blue-50 to-indigo-50 border border-blue-200 text-blue-600 flex items-center justify-center mb-4 shadow-xs">
                <Zap className="w-7 h-7" />
              </div>
              <h3 className="text-base font-extrabold text-slate-900 tracking-tight">
                Simulation Ready
              </h3>
              <p className="text-xs text-slate-500 max-w-sm mt-1 mb-4 leading-relaxed font-medium">
                Adjust variables on the left and click &ldquo;Run Simulation&rdquo; to model the credit
                decision changes dynamically.
              </p>
              <div className="text-[11px] text-slate-400 bg-slate-50 px-3 py-1.5 rounded-lg border border-slate-200 font-mono">
                Connected Route: <code className="text-blue-600 font-bold">POST /what-if</code>
              </div>
            </div>
          )}
        </div>
      </div>
    </div>
  );
}
