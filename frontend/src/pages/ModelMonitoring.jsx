import React, { useState, useEffect } from 'react';
import {
  ActivitySquare,
  ShieldCheck,
  AlertTriangle,
  ShieldAlert,
  RefreshCw,
  Cpu,
  BarChart3,
  CheckCircle2,
  FileCheck,
  Send,
  Database,
  Layers,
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
import StatCard from '../components/StatCard';
import ChartCard from '../components/ChartCard';
import RiskBadge from '../components/RiskBadge';
import LoadingSpinner from '../components/LoadingSpinner';
import Toast from '../components/Toast';
import { formatNumber, formatPercent } from '../utils/formatters';

const MODEL_SPECS = [
  { metric: 'Model Architecture', value: 'RandomForestClassifier (Ensemble)' },
  { metric: 'Trained Accuracy', value: '89.5%' },
  { metric: 'Mean 5-Fold CV F1', value: '0.874 (±0.03)' },
  { metric: 'Macro ROC-AUC (OvR)', value: '0.974' },
  { metric: 'High-Risk Precision', value: '97.1%' },
  { metric: 'High-Risk Recall', value: '92.3%' },
];

export default function ModelMonitoring() {
  const [loading, setLoading] = useState(true);
  const [refreshing, setRefreshing] = useState(false);
  const [monitoringData, setMonitoringData] = useState(null);
  const [error, setError] = useState(null);
  const [testBatchPreset, setTestBatchPreset] = useState('db');

  const runMonitoringCheck = async (preset = testBatchPreset) => {
    try {
      setError(null);
      let predictionsList = [];

      if (preset === 'db') {
        const res = await api.getCustomers();
        const customers = Array.isArray(res.data) ? res.data : [];
        if (customers.length > 0) {
          predictionsList = customers.map((c) => ({
            risk_level: (c.risk_level || 'LOW').toUpperCase(),
          }));
        } else {
          predictionsList = [
            { risk_level: 'LOW' },
            { risk_level: 'LOW' },
            { risk_level: 'MEDIUM' },
            { risk_level: 'HIGH' },
            { risk_level: 'LOW' },
          ];
        }
      } else if (preset === 'drift') {
        predictionsList = [
          { risk_level: 'HIGH' },
          { risk_level: 'HIGH' },
          { risk_level: 'HIGH' },
          { risk_level: 'HIGH' },
          { risk_level: 'HIGH' },
          { risk_level: 'MEDIUM' },
          { risk_level: 'LOW' },
        ];
      } else if (preset === 'stable') {
        predictionsList = [
          { risk_level: 'LOW' },
          { risk_level: 'LOW' },
          { risk_level: 'LOW' },
          { risk_level: 'LOW' },
          { risk_level: 'MEDIUM' },
          { risk_level: 'MEDIUM' },
          { risk_level: 'HIGH' },
        ];
      }

      const monitorRes = await api.getModelMonitoring({
        predictions: predictionsList,
      });

      setMonitoringData(monitorRes.data);
    } catch (err) {
      setError(err.message || 'Unable to execute model monitoring telemetry.');
    } finally {
      setLoading(false);
      setRefreshing(false);
    }
  };

  useEffect(() => {
    runMonitoringCheck('db');
  }, []);

  const handlePresetChange = (preset) => {
    setTestBatchPreset(preset);
    setRefreshing(true);
    runMonitoringCheck(preset);
  };

  if (loading) {
    return <LoadingSpinner message="Checking ML model drift & telemetry..." />;
  }

  const distribution = monitoringData?.prediction_distribution || {
    LOW: 0,
    MEDIUM: 0,
    HIGH: 0,
  };
  const percentages = monitoringData?.prediction_percentages || {
    LOW: 0,
    MEDIUM: 0,
    HIGH: 0,
  };

  const chartData = [
    { name: 'LOW', count: distribution.LOW, pct: percentages.LOW, fill: '#16A34A' },
    { name: 'MEDIUM', count: distribution.MEDIUM, pct: percentages.MEDIUM, fill: '#F59E0B' },
    { name: 'HIGH', count: distribution.HIGH, pct: percentages.HIGH, fill: '#DC2626' },
  ];

  return (
    <div className="space-y-6">
      {/* Page Header */}
      <div className="pb-3 border-b border-slate-200/80 flex flex-col sm:flex-row sm:items-center justify-between gap-4">
        <div>
          <div className="flex items-center gap-2 text-xs font-semibold uppercase tracking-wider text-blue-600 mb-1">
            <Sparkles className="w-3.5 h-3.5" />
            <span>Telemetry & Statistical Drift Gateways</span>
          </div>
          <h1 className="text-2xl font-extrabold text-slate-900 tracking-tight">
            Model Performance & Drift Telemetry
          </h1>
          <p className="text-xs sm:text-sm text-slate-500 mt-0.5">
            Real-time inference distribution monitoring and drift threshold alerts.
          </p>
        </div>
        <div className="flex items-center gap-2">
          <button
            onClick={() => {
              setRefreshing(true);
              runMonitoringCheck(testBatchPreset);
            }}
            disabled={refreshing}
            className="btn-secondary"
          >
            <RefreshCw className={`w-3.5 h-3.5 ${refreshing ? 'animate-spin' : ''}`} />
            Refresh Telemetry
          </button>
        </div>
      </div>

      {error && <Toast type="error" message={error} onClose={() => setError(null)} />}

      {/* Test Batch Selector Bar */}
      <div className="bg-white rounded-xl border border-slate-200/90 p-4 shadow-card flex flex-col sm:flex-row items-start sm:items-center justify-between gap-3">
        <div className="flex items-center gap-2 text-xs font-bold text-slate-700">
          <Layers className="w-4 h-4 text-blue-600" />
          <span>Monitoring Feed Source:</span>
        </div>
        <div className="flex flex-wrap items-center gap-2">
          <button
            onClick={() => handlePresetChange('db')}
            className={`text-xs px-3 py-1.5 rounded-lg border font-semibold transition-all shadow-xs ${
              testBatchPreset === 'db'
                ? 'bg-blue-50 border-blue-300 text-blue-700 font-bold'
                : 'bg-slate-50 border-slate-200 text-slate-600 hover:bg-slate-100'
            }`}
          >
            Active Customer DB Feed
          </button>
          <button
            onClick={() => handlePresetChange('stable')}
            className={`text-xs px-3 py-1.5 rounded-lg border font-semibold transition-all shadow-xs ${
              testBatchPreset === 'stable'
                ? 'bg-emerald-50 border-emerald-300 text-emerald-800 font-bold'
                : 'bg-slate-50 border-slate-200 text-slate-600 hover:bg-slate-100'
            }`}
          >
            Stable Benchmark Batch
          </button>
          <button
            onClick={() => handlePresetChange('drift')}
            className={`text-xs px-3 py-1.5 rounded-lg border font-semibold transition-all shadow-xs ${
              testBatchPreset === 'drift'
                ? 'bg-rose-50 border-rose-300 text-rose-700 font-bold'
                : 'bg-slate-50 border-slate-200 text-slate-600 hover:bg-slate-100'
            }`}
          >
            Simulate Drift Spike (&gt;40% High)
          </button>
        </div>
      </div>

      {monitoringData && (
        <>
          {/* Main Status Showcase Banner */}
          <div
            className={`p-6 rounded-xl border-2 shadow-card flex flex-col sm:flex-row sm:items-center justify-between gap-4 transition-all ${
              monitoringData.model_status === 'STABLE'
                ? 'bg-gradient-to-r from-emerald-50/80 to-teal-50/40 border-emerald-300 text-emerald-950'
                : monitoringData.model_status === 'WARNING'
                ? 'bg-gradient-to-r from-amber-50/80 to-orange-50/40 border-amber-300 text-amber-950'
                : 'bg-gradient-to-r from-rose-50/80 to-red-50/40 border-rose-300 text-rose-950'
            }`}
          >
            <div className="space-y-1">
              <span className="text-[11px] font-bold uppercase tracking-widest text-slate-600">
                Current Drift Status
              </span>
              <div className="flex items-center gap-3">
                <RiskBadge level={monitoringData.model_status} size="lg" showIcon />
                <span className="text-lg font-extrabold text-slate-900">
                  {monitoringData.message}
                </span>
              </div>
              <p className="text-xs text-slate-600 mt-1 font-medium">
                Threshold: High-risk &lt;25% is STABLE, 25-40% is WARNING, &ge;40% triggers DRIFT.
              </p>
            </div>

            <div className="flex items-center gap-6 sm:border-l sm:border-slate-200 sm:pl-6 text-center">
              <div>
                <span className="text-[11px] font-bold text-slate-500 uppercase tracking-wider block">
                  Sample Size
                </span>
                <span className="text-2xl font-extrabold text-slate-900 font-mono">
                  {monitoringData.total_predictions}
                </span>
              </div>
              <div>
                <span className="text-[11px] font-bold text-slate-500 uppercase tracking-wider block">
                  High Risk Share
                </span>
                <span
                  className={`text-2xl font-extrabold font-mono ${
                    percentages.HIGH >= 40
                      ? 'text-rose-700'
                      : percentages.HIGH >= 25
                      ? 'text-amber-700'
                      : 'text-emerald-700'
                  }`}
                >
                  {percentages.HIGH}%
                </span>
              </div>
            </div>
          </div>

          {/* 3 Prediction Distribution Metric Cards */}
          <div className="grid grid-cols-1 sm:grid-cols-3 gap-4">
            <StatCard
              title="Low Risk Predictions"
              value={`${percentages.LOW}%`}
              subtitle={`${distribution.LOW} records in batch`}
              icon={ShieldCheck}
              colorScheme="emerald"
            />
            <StatCard
              title="Medium Risk Predictions"
              value={`${percentages.MEDIUM}%`}
              subtitle={`${distribution.MEDIUM} records in batch`}
              icon={AlertTriangle}
              colorScheme="amber"
            />
            <StatCard
              title="High Risk Predictions"
              value={`${percentages.HIGH}%`}
              subtitle={`${distribution.HIGH} records in batch`}
              icon={ShieldAlert}
              colorScheme="rose"
            />
          </div>

          {/* Chart & Architecture Specs Row */}
          <div className="grid grid-cols-1 lg:grid-cols-12 gap-6">
            {/* Prediction Volume Chart */}
            <div className="lg:col-span-7">
              <ChartCard
                title="Current Prediction Distribution"
                subtitle="Observed class distribution against drift boundaries"
                height="h-72"
              >
                <ResponsiveContainer width="100%" height="100%">
                  <BarChart data={chartData} margin={{ top: 20, right: 30, left: 10, bottom: 5 }}>
                    <XAxis dataKey="name" tick={{ fontSize: 12, fill: '#64748B', fontWeight: 600 }} />
                    <YAxis tick={{ fontSize: 12, fill: '#64748B' }} />
                    <Tooltip
                      formatter={(val, name, props) => [
                        `${val} samples (${props.payload.pct}%)`,
                        'Count',
                      ]}
                      contentStyle={{
                        backgroundColor: '#FFFFFF',
                        borderRadius: '10px',
                        border: '1px solid #E2E8F0',
                        boxShadow: '0 4px 12px rgba(15, 23, 42, 0.08)',
                        fontSize: '12px',
                        fontWeight: 600,
                      }}
                    />
                    <Bar dataKey="count" radius={[8, 8, 0, 0]} barSize={44}>
                      {chartData.map((entry, index) => (
                        <Cell key={`bar-${index}`} fill={entry.fill} />
                      ))}
                    </Bar>
                  </BarChart>
                </ResponsiveContainer>
              </ChartCard>
            </div>

            {/* Production Model Validation Specifications */}
            <div className="lg:col-span-5 bg-white rounded-xl border border-slate-200/90 p-6 shadow-card hover:shadow-card-hover transition-all duration-200 flex flex-col justify-between">
              <div>
                <div className="flex items-center gap-2 pb-3 mb-4 border-b border-slate-100">
                  <Cpu className="w-4 h-4 text-blue-600" />
                  <h3 className="text-sm font-extrabold text-slate-900">
                    Deployed Model Specifications
                  </h3>
                </div>

                <div className="space-y-3">
                  {MODEL_SPECS.map((spec, idx) => (
                    <div
                      key={idx}
                      className="flex items-center justify-between text-xs py-1.5 border-b border-slate-100 last:border-0"
                    >
                      <span className="text-slate-500 font-semibold">{spec.metric}</span>
                      <span className="font-bold text-slate-800 font-mono text-right">
                        {spec.value}
                      </span>
                    </div>
                  ))}
                </div>
              </div>

              <div className="mt-4 pt-4 border-t border-slate-100 text-[11px] text-slate-400 flex items-center justify-between font-medium">
                <span>Artifact: credit_risk_model.pkl</span>
                <span className="text-emerald-600 font-bold flex items-center gap-1.5">
                  <span className="w-1.5 h-1.5 rounded-full bg-emerald-500 animate-pulse"></span>
                  Active Serving
                </span>
              </div>
            </div>
          </div>
        </>
      )}
    </div>
  );
}
