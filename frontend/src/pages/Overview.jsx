import React, { useEffect, useState, useCallback } from 'react';
import { Link } from 'react-router-dom';

import {
  Users,
  ShieldAlert,
  AlertTriangle,
  ShieldCheck,
  CreditCard,
  Banknote,
  ArrowRight,
  RefreshCw,
  Sliders,
  Brain,
  Shield,
  Sparkles,
} from 'lucide-react';

import {
  PieChart,
  Pie,
  Cell,
  BarChart,
  Bar,
  XAxis,
  YAxis,
  Tooltip,
  ResponsiveContainer,
  Legend,
} from 'recharts';

import api from '../services/api';

import StatCard from '../components/StatCard';
import ChartCard from '../components/ChartCard';
import RiskBadge from '../components/RiskBadge';
import LoadingSpinner from '../components/LoadingSpinner';
import EmptyState from '../components/EmptyState';
import Toast from '../components/Toast';

import { formatINR, formatNumber } from '../utils/formatters';

const RISK_COLORS = {
  LOW: '#16A34A',
  MEDIUM: '#F59E0B',
  HIGH: '#DC2626',
};

export default function Overview() {

  const [loading, setLoading] = useState(true);
  const [refreshing, setRefreshing] = useState(false);

  const [portfolioData, setPortfolioData] = useState(null);

  const [error, setError] = useState(null);

  // ======================================
  // FETCH PORTFOLIO DATA
  // ======================================

  const fetchOverviewData = useCallback(async () => {

    try {

      setError(null);

      const response = await api.getPortfolioRisk();

      setPortfolioData(response.data);

    } catch (err) {

      console.error('Overview API Error:', err);

      setError(
        err.message ||
        'Unable to load portfolio information.'
      );

    } finally {

      setLoading(false);
      setRefreshing(false);

    }

  }, []);

  // ======================================
  // AUTOMATIC REFRESH
  // ======================================

  useEffect(() => {

    fetchOverviewData();

    const interval = setInterval(() => {
      fetchOverviewData();
    }, 30000);

    const handleVisibilityChange = () => {

      if (document.visibilityState === 'visible') {
        fetchOverviewData();
      }

    };

    document.addEventListener(
      'visibilitychange',
      handleVisibilityChange
    );

    return () => {

      clearInterval(interval);

      document.removeEventListener(
        'visibilitychange',
        handleVisibilityChange
      );

    };

  }, [fetchOverviewData]);

  // ======================================
  // MANUAL REFRESH
  // ======================================

  const handleRefresh = () => {

    setRefreshing(true);

    fetchOverviewData();

  };

  // ======================================
  // LOADING
  // ======================================

  if (loading) {

    return (
      <LoadingSpinner
        message="Aggregating portfolio intelligence..."
      />
    );

  }

  // ======================================
  // DATA CALCULATIONS
  // ======================================

  const customers = portfolioData?.customers || [];

  const totalCustomers =
    portfolioData?.total_customers || 0;

  const highRiskCount =
    portfolioData?.risk_distribution?.HIGH || 0;

  const mediumRiskCount =
    portfolioData?.risk_distribution?.MEDIUM || 0;

  const lowRiskCount =
    portfolioData?.risk_distribution?.LOW || 0;

  const avgCreditScore =
    portfolioData?.average_credit_score || 0;

  const totalExposure =
    portfolioData?.total_loan_exposure || 0;

  // ======================================
  // CHART DATA
  // ======================================

  const riskPieData = [

    {
      name: 'Low Risk',
      value: lowRiskCount,
      color: RISK_COLORS.LOW,
    },

    {
      name: 'Medium Risk',
      value: mediumRiskCount,
      color: RISK_COLORS.MEDIUM,
    },

    {
      name: 'High Risk',
      value: highRiskCount,
      color: RISK_COLORS.HIGH,
    },

  ].filter(item => item.value > 0);

  const riskBarData = [

    {
      category: 'Low Risk',
      count: lowRiskCount,
      fill: RISK_COLORS.LOW,
    },

    {
      category: 'Medium Risk',
      count: mediumRiskCount,
      fill: RISK_COLORS.MEDIUM,
    },

    {
      category: 'High Risk',
      count: highRiskCount,
      fill: RISK_COLORS.HIGH,
    },

  ];

  // ======================================
  // EMPTY STATE
  // ======================================

  if (!portfolioData || totalCustomers === 0) {

    return (

      <div className="space-y-5">

        {error && (
          <Toast
            type="error"
            message={error}
            onClose={() => setError(null)}
          />
        )}

        <EmptyState
          title="No Customer Records Found"
          description="No customer records are currently available for portfolio analysis."
          actionLabel="Refresh Data"
          onAction={handleRefresh}
        />

      </div>

    );

  }

  // ======================================
  // MAIN DASHBOARD
  // ======================================

  return (

    <div className="space-y-6">

      {/* PAGE HEADER */}

      <div className="flex flex-col sm:flex-row sm:items-center justify-between pb-3 border-b border-slate-200/80 gap-4">

        <div>

          <div className="flex items-center gap-2 text-xs font-semibold uppercase tracking-wider text-blue-600 mb-1">

            <Sparkles className="w-3.5 h-3.5" />

            <span>Executive Portfolio Overview</span>

          </div>

          <h1 className="text-2xl font-extrabold text-slate-900 tracking-tight">

            Credit Risk Intelligence

          </h1>

          <p className="text-xs sm:text-sm text-slate-500 mt-0.5">

            Monitor portfolio health, customer risk and credit intelligence.

          </p>

        </div>

        <div className="flex items-center gap-2.5">

          <button
            onClick={handleRefresh}
            disabled={refreshing}
            className="btn-secondary"
          >

            <RefreshCw
              className={`w-3.5 h-3.5 ${
                refreshing ? 'animate-spin' : ''
              }`}
            />

            Refresh Data

          </button>

          <Link
            to="/credit-risk"
            className="btn-primary"
          >

            <Shield className="w-3.5 h-3.5" />

            New Assessment

          </Link>

        </div>

      </div>

      {error && (

        <Toast
          type="error"
          message={error}
          onClose={() => setError(null)}
        />

      )}

      {/* STATISTICS CARDS */}

      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-6 gap-4">

        <StatCard
          title="Total Customers"
          value={formatNumber(totalCustomers)}
          subtitle="Accounts evaluated"
          icon={Users}
          colorScheme="navy"
        />

        <StatCard
          title="High Risk"
          value={formatNumber(highRiskCount)}
          subtitle={`${portfolioData.risk_percentages?.HIGH || 0}% of portfolio`}
          icon={ShieldAlert}
          colorScheme="rose"
        />

        <StatCard
          title="Medium Risk"
          value={formatNumber(mediumRiskCount)}
          subtitle={`${portfolioData.risk_percentages?.MEDIUM || 0}% of portfolio`}
          icon={AlertTriangle}
          colorScheme="amber"
        />

        <StatCard
          title="Low Risk"
          value={formatNumber(lowRiskCount)}
          subtitle={`${portfolioData.risk_percentages?.LOW || 0}% of portfolio`}
          icon={ShieldCheck}
          colorScheme="emerald"
        />

        <StatCard
          title="Avg Credit Score"
          value={formatNumber(avgCreditScore)}
          subtitle="Portfolio average score"
          icon={CreditCard}
          colorScheme="blue"
        />

        <StatCard
          title="Total Exposure"
          value={formatINR(totalExposure)}
          subtitle="Total assessed loan volume"
          icon={Banknote}
          colorScheme="teal"
        />

      </div>

      {/* CHARTS */}

      <div className="grid grid-cols-1 lg:grid-cols-12 gap-6">

        {/* PIE CHART */}

        <div className="lg:col-span-5">

          <ChartCard
            title="Customer Risk Distribution"
            subtitle="Borrower distribution across risk categories"
            height="h-72"
          >

            <ResponsiveContainer width="100%" height="100%">

              <PieChart>

                <Pie
                  data={riskPieData}
                  cx="50%"
                  cy="50%"
                  innerRadius={62}
                  outerRadius={88}
                  paddingAngle={4}
                  dataKey="value"
                >

                  {riskPieData.map((entry, index) => (

                    <Cell
                      key={`cell-${index}`}
                      fill={entry.color}
                      strokeWidth={2}
                      stroke="#fff"
                    />

                  ))}

                </Pie>

                <Tooltip />

                <Legend
                  verticalAlign="bottom"
                  iconType="circle"
                />

              </PieChart>

            </ResponsiveContainer>

          </ChartCard>

        </div>

        {/* BAR CHART */}

        <div className="lg:col-span-7">

          <ChartCard
            title="Credit Risk Overview"
            subtitle="Volume distribution by credit risk category"
            height="h-72"
          >

            <ResponsiveContainer width="100%" height="100%">

              <BarChart data={riskBarData}>

                <XAxis dataKey="category" />

                <YAxis allowDecimals={false} />

                <Tooltip />

                <Bar
                  dataKey="count"
                  radius={[8, 8, 0, 0]}
                  barSize={42}
                >

                  {riskBarData.map((entry, index) => (

                    <Cell
                      key={`bar-${index}`}
                      fill={entry.fill}
                    />

                  ))}

                </Bar>

              </BarChart>

            </ResponsiveContainer>

          </ChartCard>

        </div>

      </div>

      {/* RECENT RISK ASSESSMENTS */}

      <div className="bg-white rounded-xl border border-slate-200/90 shadow-sm overflow-hidden">

        <div className="p-5 border-b border-slate-100 flex items-center justify-between">

          <div>

            <h3 className="text-sm sm:text-base font-extrabold text-slate-900">

              Recent Risk Assessments

            </h3>

            <p className="text-xs text-slate-500 mt-0.5">

              Latest analyzed customer records

            </p>

          </div>

          <Link
            to="/portfolio-analytics"
            className="text-xs font-bold text-blue-600 hover:text-blue-800 inline-flex items-center gap-1"
          >

            Full Portfolio

            <ArrowRight className="w-3.5 h-3.5" />

          </Link>

        </div>

        <div className="overflow-x-auto">

          <table className="w-full text-left text-xs">

            <thead className="bg-slate-50 text-slate-500 uppercase tracking-wider font-bold text-[10px]">

              <tr>

                <th className="py-3 px-4">Customer ID</th>

                <th className="py-3 px-4">Name</th>

                <th className="py-3 px-4">Credit Score</th>

                <th className="py-3 px-4">Loan Amount</th>

                <th className="py-3 px-4">Risk Level</th>

                <th className="py-3 px-4">Risk Probability</th>

                <th className="py-3 px-4 text-right">Action</th>

              </tr>

            </thead>

            <tbody className="divide-y divide-slate-100 text-slate-700">

              {customers.slice(0, 8).map((customer) => (

                <tr
                  key={customer.customer_id}
                  className="hover:bg-blue-50/30"
                >

                  <td className="py-3 px-4 font-mono font-bold">

                    #{customer.customer_id}

                  </td>

                  <td className="py-3 px-4 font-semibold">

                    {customer.name || `Customer #${customer.customer_id}`}

                  </td>

                  <td className="py-3 px-4 font-bold">

                    {customer.credit_score ?? '-'}

                  </td>

                  <td className="py-3 px-4">

                    {formatINR(customer.loan_amount || 0)}

                  </td>

                  <td className="py-3 px-4">

                    <RiskBadge
                      level={customer.risk_level}
                      size="sm"
                    />

                  </td>

                  <td className="py-3 px-4 font-mono font-bold">

                    {customer.risk_probability}%

                  </td>

                  <td className="py-3 px-4 text-right">

                    <Link
                      to={`/credit-risk?customerId=${customer.customer_id}`}
                      className="text-blue-600 hover:text-blue-800 font-bold inline-flex items-center gap-1"
                    >

                      Evaluate

                      <ArrowRight className="w-3 h-3" />

                    </Link>

                  </td>

                </tr>

              ))}

            </tbody>

          </table>

        </div>

      </div>

      {/* QUICK ACTIONS */}

      <div className="grid grid-cols-1 md:grid-cols-3 gap-4">

        <Link
          to="/what-if"
          className="p-5 bg-white rounded-xl border border-slate-200 shadow-sm hover:border-blue-400 transition-all flex items-start gap-4"
        >

          <Sliders className="w-5 h-5 text-blue-600" />

          <div>

            <h4 className="text-sm font-bold text-slate-900">

              What-If Simulation Engine

            </h4>

            <p className="text-xs text-slate-500 mt-1">

              Test borrower scenario changes using ML predictions.

            </p>

          </div>

        </Link>

        <Link
          to="/explainable-ai"
          className="p-5 bg-white rounded-xl border border-slate-200 shadow-sm hover:border-indigo-400 transition-all flex items-start gap-4"
        >

          <Brain className="w-5 h-5 text-indigo-600" />

          <div>

            <h4 className="text-sm font-bold text-slate-900">

              Explainable AI

            </h4>

            <p className="text-xs text-slate-500 mt-1">

              Understand the factors influencing credit risk predictions.

            </p>

          </div>

        </Link>

        <Link
          to="/fraud-risk"
          className="p-5 bg-white rounded-xl border border-slate-200 shadow-sm hover:border-amber-400 transition-all flex items-start gap-4"
        >

          <ShieldAlert className="w-5 h-5 text-amber-600" />

          <div>

            <h4 className="text-sm font-bold text-slate-900">

              Fraud Risk Signals

            </h4>

            <p className="text-xs text-slate-500 mt-1">

              Review suspicious loan application indicators.

            </p>

          </div>

        </Link>

      </div>

      {/* DATA SOURCE */}

      <div className="text-xs text-slate-400 flex items-center gap-2">

        <RefreshCw className="w-3.5 h-3.5" />

        Portfolio data automatically refreshes every 30 seconds.

      </div>

    </div>

  );

}
