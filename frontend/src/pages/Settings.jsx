import React, { useState } from 'react';
import {
  Settings as SettingsIcon,
  Server,
  Database,
  Shield,
  Sliders,
  Bell,
  Key,
  ExternalLink,
  CheckCircle2,
  RefreshCw,
  Info,
  Sparkles,
} from 'lucide-react';
import api from '../services/api';
import Toast from '../components/Toast';

export default function Settings() {
  const [backendUrl, setBackendUrl] = useState('http://127.0.0.1:8000');
  const [testingConnection, setTestingConnection] = useState(false);
  const [connectionStatus, setConnectionStatus] = useState(null);
  const [toast, setToast] = useState(null);

  const [thresholds, setThresholds] = useState({
    highRiskThreshold: 40,
    warningRiskThreshold: 25,
    maxLoanToIncome: 8.0,
    maxDebtToIncome: 4.0,
    minCreditScore: 600,
  });

  const testConnection = async () => {
    setTestingConnection(true);
    setConnectionStatus(null);
    try {
      const res = await api.getHealth();
      if (res.data?.status === 'healthy') {
        setConnectionStatus({
          success: true,
          message: 'Connection successful! FastAPI service is responsive.',
        });
        setToast({
          type: 'success',
          message: 'Backend health check verified successfully.',
        });
      } else {
        setConnectionStatus({
          success: false,
          message: 'FastAPI responded but status was not healthy.',
        });
      }
    } catch (err) {
      setConnectionStatus({
        success: false,
        message: err.message || 'Failed to connect to backend on port 8000.',
      });
      setToast({
        type: 'error',
        message: 'Unable to reach backend. Ensure `uvicorn app.main:app` is running.',
      });
    } finally {
      setTestingConnection(false);
    }
  };

  const handleSaveThresholds = (e) => {
    e.preventDefault();
    setToast({
      type: 'success',
      message: 'Decision threshold configurations saved to local session.',
    });
  };

  return (
    <div className="space-y-6">
      {/* Page Header */}
      <div className="pb-3 border-b border-slate-200/80">
        <div className="flex items-center gap-2 text-xs font-semibold uppercase tracking-wider text-blue-600 mb-1">
          <Sparkles className="w-3.5 h-3.5" />
          <span>System Governance & Parameters</span>
        </div>
        <h1 className="text-2xl font-extrabold text-slate-900 tracking-tight">
          System Configuration & Settings
        </h1>
        <p className="text-xs sm:text-sm text-slate-500 mt-0.5">
          Backend API endpoints, underwriting risk boundaries, and system governance.
        </p>
      </div>

      {toast && (
        <Toast
          type={toast.type}
          message={toast.message}
          onClose={() => setToast(null)}
        />
      )}

      <div className="grid grid-cols-1 lg:grid-cols-12 gap-6">
        {/* Left Column: API & Integration Settings */}
        <div className="lg:col-span-6 space-y-6">
          {/* Backend Connection Card */}
          <div className="bg-white rounded-xl border border-slate-200/90 p-6 shadow-card space-y-4">
            <div className="flex items-center gap-2.5 pb-3 border-b border-slate-100">
              <div className="p-2 rounded-lg bg-blue-50 text-blue-600 border border-blue-100">
                <Server className="w-5 h-5" />
              </div>
              <div>
                <h3 className="text-base font-extrabold text-slate-900">
                  FastAPI Server Connection
                </h3>
                <p className="text-xs text-slate-500">
                  Current proxy target and backend host endpoint
                </p>
              </div>
            </div>

            <div className="space-y-3">
              <div>
                <label className="label">Backend Host URL</label>
                <div className="flex items-center gap-2">
                  <input
                    type="text"
                    value={backendUrl}
                    onChange={(e) => setBackendUrl(e.target.value)}
                    className="input-field font-mono text-xs"
                  />
                  <button
                    onClick={testConnection}
                    disabled={testingConnection}
                    className="btn-primary whitespace-nowrap"
                  >
                    <RefreshCw className={`w-3.5 h-3.5 ${testingConnection ? 'animate-spin' : ''}`} />
                    Test Ping
                  </button>
                </div>
                <p className="text-[11px] text-slate-400 mt-1">
                  Proxied through Vite dev server via <code>/backend-api</code>
                </p>
              </div>

              {connectionStatus && (
                <div
                  className={`p-3 rounded-lg border text-xs font-semibold flex items-start gap-2 ${
                    connectionStatus.success
                      ? 'bg-emerald-50 border-emerald-200 text-emerald-800'
                      : 'bg-rose-50 border-rose-200 text-rose-800'
                  }`}
                >
                  <CheckCircle2 className="w-4 h-4 flex-shrink-0 mt-0.5" />
                  <span>{connectionStatus.message}</span>
                </div>
              )}
            </div>

            <div className="pt-2 border-t border-slate-100">
              <span className="text-xs font-bold text-slate-700 block mb-2">
                FastAPI Interactive API Documentation
              </span>
              <div className="flex flex-wrap gap-2">
                <a
                  href="http://127.0.0.1:8000/docs"
                  target="_blank"
                  rel="noreferrer"
                  className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-lg bg-slate-50 border border-slate-200 text-xs font-bold text-slate-700 hover:bg-blue-50 hover:border-blue-300 hover:text-blue-700 transition-all shadow-xs"
                >
                  Swagger UI (/docs) <ExternalLink className="w-3 h-3" />
                </a>
                <a
                  href="http://127.0.0.1:8000/redoc"
                  target="_blank"
                  rel="noreferrer"
                  className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-lg bg-slate-50 border border-slate-200 text-xs font-bold text-slate-700 hover:bg-blue-50 hover:border-blue-300 hover:text-blue-700 transition-all shadow-xs"
                >
                  ReDoc (/redoc) <ExternalLink className="w-3 h-3" />
                </a>
              </div>
            </div>
          </div>

          {/* Database Specs Card */}
          <div className="bg-white rounded-xl border border-slate-200/90 p-6 shadow-card space-y-4">
            <div className="flex items-center gap-2.5 pb-3 border-b border-slate-100">
              <div className="p-2 rounded-lg bg-indigo-50 text-indigo-600 border border-indigo-100">
                <Database className="w-5 h-5" />
              </div>
              <div>
                <h3 className="text-base font-extrabold text-slate-900">
                  Data Persistence & Storage
                </h3>
                <p className="text-xs text-slate-500">
                  Active relational databases and model artifacts
                </p>
              </div>
            </div>

            <div className="space-y-2.5 text-xs">
              <div className="flex justify-between py-1.5 border-b border-slate-100">
                <span className="text-slate-500 font-medium">SQLite Database:</span>
                <span className="font-mono font-bold text-slate-800">
                  Backend/data/credit_risk.db
                </span>
              </div>
              <div className="flex justify-between py-1.5 border-b border-slate-100">
                <span className="text-slate-500 font-medium">Dataset Baseline:</span>
                <span className="font-mono font-bold text-slate-800">
                  Backend/data/credit_risk_dataset.csv
                </span>
              </div>
              <div className="flex justify-between py-1.5 border-b border-slate-100">
                <span className="text-slate-500 font-medium">ML Model File:</span>
                <span className="font-mono font-bold text-slate-800">
                  Backend/models/credit_risk_model.pkl
                </span>
              </div>
              <div className="flex justify-between py-1.5">
                <span className="text-slate-500 font-medium">Spark ETL Pipeline:</span>
                <span className="font-mono font-bold text-slate-800">
                  Data_Engineering/feature_engineering.py
                </span>
              </div>
            </div>
          </div>
        </div>

        {/* Right Column: Underwriting Policy Limits */}
        <div className="lg:col-span-6 space-y-6">
          <form
            onSubmit={handleSaveThresholds}
            className="bg-white rounded-xl border border-slate-200/90 p-6 shadow-card space-y-4"
          >
            <div className="flex items-center gap-2.5 pb-3 border-b border-slate-100">
              <div className="p-2 rounded-lg bg-amber-50 text-amber-600 border border-amber-100">
                <Sliders className="w-5 h-5" />
              </div>
              <div>
                <h3 className="text-base font-extrabold text-slate-900">
                  Underwriting Policy Thresholds
                </h3>
                <p className="text-xs text-slate-500">
                  Configurable institutional guardrails for credit approvals
                </p>
              </div>
            </div>

            <div>
              <label className="label">
                Model Drift Alarm Threshold (High Risk %)
              </label>
              <input
                type="number"
                value={thresholds.highRiskThreshold}
                onChange={(e) =>
                  setThresholds({
                    ...thresholds,
                    highRiskThreshold: Number(e.target.value),
                  })
                }
                className="input-field font-mono font-medium"
              />
              <p className="text-[11px] text-slate-400 mt-1">
                Trigger DRIFT status when batch high-risk exceeds this percentage (default 40%)
              </p>
            </div>

            <div>
              <label className="label">
                Warning Threshold (High Risk %)
              </label>
              <input
                type="number"
                value={thresholds.warningRiskThreshold}
                onChange={(e) =>
                  setThresholds({
                    ...thresholds,
                    warningRiskThreshold: Number(e.target.value),
                  })
                }
                className="input-field font-mono font-medium"
              />
              <p className="text-[11px] text-slate-400 mt-1">
                Trigger WARNING status when batch high-risk exceeds this percentage (default 25%)
              </p>
            </div>

            <div>
              <label className="label">Maximum Permissible Loan-to-Income (LTI)</label>
              <input
                type="number"
                step="0.5"
                value={thresholds.maxLoanToIncome}
                onChange={(e) =>
                  setThresholds({
                    ...thresholds,
                    maxLoanToIncome: Number(e.target.value),
                  })
                }
                className="input-field font-mono font-medium"
              />
              <p className="text-[11px] text-slate-400 mt-1">
                LTI exceeding this triggers immediate fraud screening severity
              </p>
            </div>

            <div>
              <label className="label">Minimum Prime Credit Score Cutoff</label>
              <input
                type="number"
                value={thresholds.minCreditScore}
                onChange={(e) =>
                  setThresholds({
                    ...thresholds,
                    minCreditScore: Number(e.target.value),
                  })
                }
                className="input-field font-mono font-medium"
              />
              <p className="text-[11px] text-slate-400 mt-1">
                Scores below this cutoff trigger manual underwriter intervention
              </p>
            </div>

            <div className="pt-2 flex justify-end">
              <button type="submit" className="btn-primary">
                Save Policy Configurations
              </button>
            </div>
          </form>

          {/* Compliance & Standards */}
          <div className="bg-white rounded-xl border border-slate-200/90 p-6 shadow-card space-y-3">
            <div className="flex items-center gap-2.5 pb-3 border-b border-slate-100">
              <div className="p-2 rounded-lg bg-emerald-50 text-emerald-600 border border-emerald-100">
                <Shield className="w-5 h-5" />
              </div>
              <div>
                <h3 className="text-base font-extrabold text-slate-900">
                  Regulatory Compliance & Governance
                </h3>
                <p className="text-xs text-slate-500">
                  Banking regulatory standards adhered to by this platform
                </p>
              </div>
            </div>

            <div className="space-y-2.5 text-xs text-slate-600">
              <div className="flex items-center gap-2.5">
                <CheckCircle2 className="w-4 h-4 text-emerald-600 flex-shrink-0" />
                <span><strong>Basel III Framework:</strong> Risk-weighted asset allocation & capital adequacy checks</span>
              </div>
              <div className="flex items-center gap-2.5">
                <CheckCircle2 className="w-4 h-4 text-emerald-600 flex-shrink-0" />
                <span><strong>FCRA & ECOA:</strong> Adverse action notice reasons generated via Explainable AI module</span>
              </div>
              <div className="flex items-center gap-2.5">
                <CheckCircle2 className="w-4 h-4 text-emerald-600 flex-shrink-0" />
                <span><strong>Model Risk Management (SR 11-7):</strong> Automated ongoing monitoring for distribution drift</span>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
