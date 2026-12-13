import React, { useState, useEffect } from 'react';

import {
  ShieldAlert,
  ShieldCheck,
  Users,
  RefreshCw,
  TrendingUp,
  Wallet,
  Database,
  Sparkles,
  Activity,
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
  CartesianGrid,
} from 'recharts';

import api from '../services/api';

import StatCard from '../components/StatCard';
import ChartCard from '../components/ChartCard';
import RiskBadge from '../components/RiskBadge';
import LoadingSpinner from '../components/LoadingSpinner';
import EmptyState from '../components/EmptyState';
import Toast from '../components/Toast';

import { formatNumber } from '../utils/formatters';

const RISK_COLORS = {
  LOW: '#16A34A',
  MEDIUM: '#F59E0B',
  HIGH: '#DC2626',
};

export default function PortfolioAnalytics() {
  const [loading, setLoading] = useState(true);
  const [refreshing, setRefreshing] = useState(false);

  const [portfolioData, setPortfolioData] = useState(null);
  const [filterRisk, setFilterRisk] = useState('ALL');
  const [error, setError] = useState(null);

  // FETCH PORTFOLIO DATA
  const fetchAndAnalyzePortfolio = async () => {
    try {
      setError(null);

      // GET request to backend
      const response = await api.getPortfolioRisk();

      setPortfolioData(response.data);

    } catch (err) {
      console.error('Portfolio Analytics Error:', err);

      setError(
        err.message ||
        'Unable to load portfolio analytics.'
      );

    } finally {
      setLoading(false);
      setRefreshing(false);
    }
  };

  // INITIAL LOAD
  useEffect(() => {
    fetchAndAnalyzePortfolio();
  }, []);

  // REFRESH
  const handleRefresh = () => {
    setRefreshing(true);
    fetchAndAnalyzePortfolio();
  };

  if (loading) {
    return (
      <LoadingSpinner
        message="Analyzing banking portfolio..."
      />
    );
  }

  const distribution =
    portfolioData?.risk_distribution || {
      LOW: 0,
      MEDIUM: 0,
      HIGH: 0,
    };

  const percentages =
    portfolioData?.risk_percentages || {
      LOW: 0,
      MEDIUM: 0,
      HIGH: 0,
    };

  const customers = portfolioData?.customers || [];

  // PIE CHART
  const donutData = [
    {
      name: 'Low Risk',
      value: distribution.LOW,
      color: RISK_COLORS.LOW,
    },
    {
      name: 'Medium Risk',
      value: distribution.MEDIUM,
      color: RISK_COLORS.MEDIUM,
    },
    {
      name: 'High Risk',
      value: distribution.HIGH,
      color: RISK_COLORS.HIGH,
    },
  ].filter((item) => item.value > 0);

  // BAR CHART
  const barData = [
    {
      name: 'Low',
      count: distribution.LOW,
      percentage: percentages.LOW,
      fill: RISK_COLORS.LOW,
    },
    {
      name: 'Medium',
      count: distribution.MEDIUM,
      percentage: percentages.MEDIUM,
      fill: RISK_COLORS.MEDIUM,
    },
    {
      name: 'High',
      count: distribution.HIGH,
      percentage: percentages.HIGH,
      fill: RISK_COLORS.HIGH,
    },
  ];

  // CUSTOMER FILTER
  const filteredCustomers =
    filterRisk === 'ALL'
      ? customers
      : customers.filter(
          (customer) =>
            customer.risk_level?.toUpperCase() === filterRisk
        );

  // EMPTY STATE
  if (!portfolioData || portfolioData.total_customers === 0) {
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
          icon={Database}
          title="No Portfolio Data Found"
          description={
            error ||
            'No customer records are available for portfolio analysis.'
          }
          actionLabel="Refresh Portfolio"
          onAction={handleRefresh}
        />
      </div>
    );
  }

  return (
    <div className="space-y-6">

      {/* HEADER */}
      <div className="pb-4 border-b border-slate-200 flex flex-col sm:flex-row sm:items-center justify-between gap-4">

        <div>
          <div className="flex items-center gap-2 text-xs font-semibold uppercase tracking-wider text-teal-600 mb-1">
            <Sparkles className="w-4 h-4" />
            Executive Portfolio Overview
          </div>

          <h1 className="text-2xl font-extrabold text-slate-900">
            Portfolio Risk Analytics
          </h1>

          <p className="text-sm text-slate-500 mt-1">
            Portfolio-level risk distribution and concentration exposure.
          </p>
        </div>

        <button
          onClick={handleRefresh}
          disabled={refreshing}
          className="btn-secondary flex items-center gap-2"
        >
          <RefreshCw
            className={`w-4 h-4 ${
              refreshing ? 'animate-spin' : ''
            }`}
          />

          {refreshing ? 'Analyzing...' : 'Re-Score Portfolio'}
        </button>
      </div>

      {error && (
        <Toast
          type="error"
          message={error}
          onClose={() => setError(null)}
        />
      )}

      {/* SUMMARY CARDS */}
      <div className="grid grid-cols-1 sm:grid-cols-2 xl:grid-cols-3 gap-4">

        <StatCard
          title="Total Borrowers"
          value={formatNumber(portfolioData.total_customers)}
          subtitle="Accounts evaluated"
          icon={Users}
          colorScheme="navy"
        />

        <StatCard
          title="Portfolio Risk"
          value={portfolioData.portfolio_risk}
          subtitle="Overall risk category"
          icon={ShieldAlert}
          colorScheme={
            portfolioData.portfolio_risk === 'HIGH'
              ? 'rose'
              : portfolioData.portfolio_risk === 'MEDIUM'
              ? 'amber'
              : 'emerald'
          }
        />

        <StatCard
          title="Average Risk Probability"
          value={`${portfolioData.average_risk_probability}%`}
          subtitle="Average predicted class probability"
          icon={TrendingUp}
          colorScheme="blue"
        />

        <StatCard
          title="High Risk Borrowers"
          value={distribution.HIGH}
          subtitle={`${percentages.HIGH}% of portfolio`}
          icon={ShieldAlert}
          colorScheme="rose"
        />

        <StatCard
          title="Medium Risk Borrowers"
          value={distribution.MEDIUM}
          subtitle={`${percentages.MEDIUM}% of portfolio`}
          icon={Activity}
          colorScheme="amber"
        />

        <StatCard
          title="Low Risk Borrowers"
          value={distribution.LOW}
          subtitle={`${percentages.LOW}% of portfolio`}
          icon={ShieldCheck}
          colorScheme="emerald"
        />

        <StatCard
          title="Average Credit Score"
          value={formatNumber(
            portfolioData.average_credit_score || 0
          )}
          subtitle="Average borrower score"
          icon={TrendingUp}
          colorScheme="blue"
        />

        <StatCard
          title="Total Loan Exposure"
          value={`₹${formatNumber(
            portfolioData.total_loan_exposure || 0
          )}`}
          subtitle="Total assessed loan amount"
          icon={Wallet}
          colorScheme="navy"
        />

      </div>

      {/* CHARTS */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">

        <ChartCard
          title="Portfolio Risk Distribution"
          subtitle="Borrowers across LOW, MEDIUM and HIGH categories"
          height="h-80"
        >
          <ResponsiveContainer width="100%" height="100%">
            <PieChart>
              <Pie
                data={donutData}
                dataKey="value"
                nameKey="name"
                cx="50%"
                cy="50%"
                innerRadius={65}
                outerRadius={105}
                paddingAngle={4}
              >
                {donutData.map((entry, index) => (
                  <Cell
                    key={index}
                    fill={entry.color}
                    stroke="#fff"
                    strokeWidth={2}
                  />
                ))}
              </Pie>

              <Tooltip />
              <Legend verticalAlign="bottom" />
            </PieChart>
          </ResponsiveContainer>
        </ChartCard>

        <ChartCard
          title="Risk Category Analysis"
          subtitle="Number of borrowers in each risk category"
          height="h-80"
        >
          <ResponsiveContainer width="100%" height="100%">
            <BarChart data={barData}>
              <CartesianGrid
                strokeDasharray="3 3"
                vertical={false}
              />

              <XAxis dataKey="name" />
              <YAxis allowDecimals={false} />

              <Tooltip
                formatter={(value, name, props) => [
                  `${value} borrowers (${props.payload.percentage}%)`,
                  'Risk Category',
                ]}
              />

              <Bar
                dataKey="count"
                radius={[8, 8, 0, 0]}
                barSize={55}
              >
                {barData.map((entry, index) => (
                  <Cell
                    key={index}
                    fill={entry.fill}
                  />
                ))}
              </Bar>
            </BarChart>
          </ResponsiveContainer>
        </ChartCard>

      </div>

      {/* RISK CONCENTRATION */}
      <div className="bg-white border border-slate-200 rounded-xl p-5 shadow-sm">

        <h3 className="text-base font-bold text-slate-900 mb-5">
          Portfolio Risk Concentration
        </h3>

        {barData.map((item) => (
          <div key={item.name} className="mb-5">

            <div className="flex justify-between text-sm mb-2">
              <span className="font-semibold text-slate-700">
                {item.name} Risk
              </span>

              <span className="font-bold text-slate-900">
                {item.count} Borrowers ({item.percentage}%)
              </span>
            </div>

            <div className="w-full h-3 rounded-full bg-slate-100 overflow-hidden">
              <div
                className="h-full rounded-full transition-all duration-500"
                style={{
                  width: `${item.percentage}%`,
                  backgroundColor: item.fill,
                }}
              />
            </div>
          </div>
        ))}
      </div>

      {/* CUSTOMER TABLE */}
      <div className="bg-white rounded-xl border border-slate-200 shadow-sm overflow-hidden">

        <div className="p-5 border-b border-slate-100 flex flex-col sm:flex-row justify-between gap-3">

          <div>
            <h3 className="text-base font-bold text-slate-900">
              Customer Risk Assessment
            </h3>

            <p className="text-xs text-slate-500 mt-1">
              ML-based risk predictions for analyzed customer records.
            </p>
          </div>

          <div className="flex gap-2 flex-wrap">
            {['ALL', 'LOW', 'MEDIUM', 'HIGH'].map((tier) => (
              <button
                key={tier}
                onClick={() => setFilterRisk(tier)}
                className={`px-3 py-1.5 rounded-lg text-xs font-bold ${
                  filterRisk === tier
                    ? 'bg-blue-600 text-white'
                    : 'bg-slate-100 text-slate-600 hover:bg-slate-200'
                }`}
              >
                {tier}
              </button>
            ))}
          </div>
        </div>

        <div className="overflow-x-auto">
          <table className="w-full text-left text-xs">

            <thead className="bg-slate-50 text-slate-500 uppercase text-[10px]">
              <tr>
                <th className="p-4">Customer ID</th>
                <th className="p-4">Customer Name</th>
                <th className="p-4">Credit Score</th>
                <th className="p-4">Loan Amount</th>
                <th className="p-4">Risk Level</th>
                <th className="p-4">Risk Probability</th>
              </tr>
            </thead>

            <tbody className="divide-y divide-slate-100">
              {filteredCustomers.map((customer) => (
                <tr
                  key={customer.customer_id}
                  className="hover:bg-blue-50/40"
                >
                  <td className="p-4 font-mono font-bold">
                    #{customer.customer_id}
                  </td>

                  <td className="p-4 font-semibold">
                    {customer.name}
                  </td>

                  <td className="p-4 font-bold">
                    {customer.credit_score}
                  </td>

                  <td className="p-4 font-semibold">
                    ₹{formatNumber(customer.loan_amount || 0)}
                  </td>

                  <td className="p-4">
                    <RiskBadge
                      level={customer.risk_level}
                      size="sm"
                    />
                  </td>

                  <td className="p-4 font-mono font-bold">
                    {customer.risk_probability}%
                  </td>
                </tr>
              ))}

              {filteredCustomers.length === 0 && (
                <tr>
                  <td
                    colSpan="6"
                    className="p-8 text-center text-slate-400"
                  >
                    No customers found in this category.
                  </td>
                </tr>
              )}
            </tbody>
          </table>
        </div>

        <div className="p-4 border-t border-slate-100 text-xs text-slate-500">
          Showing {filteredCustomers.length} of {portfolioData.total_customers} analyzed borrowers.
        </div>

      </div>

      {/* FOOTER */}
      <div className="flex items-center gap-2 text-xs text-slate-400">
        <Database className="w-4 h-4" />
        SQLite Database | Maximum 200 records per analysis
      </div>

    </div>
  );
}
