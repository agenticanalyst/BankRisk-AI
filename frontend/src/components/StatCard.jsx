import React from 'react';
import { TrendingUp, TrendingDown, Minus } from 'lucide-react';

export default function StatCard({
  title,
  value,
  subtitle,
  icon: Icon,
  trend,
  trendLabel,
  colorScheme = 'blue', // 'blue' | 'indigo' | 'teal' | 'navy' | 'emerald' | 'amber' | 'rose'
}) {
  const colorStyles = {
    blue: {
      iconBg: 'bg-gradient-to-br from-blue-50 to-blue-100/60 text-blue-600 border-blue-200/80',
      accentGlow: 'hover:border-blue-300',
      topLine: 'bg-blue-600',
    },
    indigo: {
      iconBg: 'bg-gradient-to-br from-indigo-50 to-indigo-100/60 text-indigo-600 border-indigo-200/80',
      accentGlow: 'hover:border-indigo-300',
      topLine: 'bg-indigo-600',
    },
    teal: {
      iconBg: 'bg-gradient-to-br from-teal-50 to-teal-100/60 text-teal-600 border-teal-200/80',
      accentGlow: 'hover:border-teal-300',
      topLine: 'bg-teal-600',
    },
    navy: {
      iconBg: 'bg-gradient-to-br from-slate-100 to-blue-50 text-[#173B67] border-slate-200',
      accentGlow: 'hover:border-[#173B67]/40',
      topLine: 'bg-[#173B67]',
    },
    emerald: {
      iconBg: 'bg-gradient-to-br from-emerald-50 to-emerald-100/60 text-emerald-600 border-emerald-200/80',
      accentGlow: 'hover:border-emerald-300',
      topLine: 'bg-emerald-600',
    },
    amber: {
      iconBg: 'bg-gradient-to-br from-amber-50 to-amber-100/60 text-amber-600 border-amber-200/80',
      accentGlow: 'hover:border-amber-300',
      topLine: 'bg-amber-500',
    },
    rose: {
      iconBg: 'bg-gradient-to-br from-rose-50 to-rose-100/60 text-rose-600 border-rose-200/80',
      accentGlow: 'hover:border-rose-300',
      topLine: 'bg-rose-600',
    },
  }[colorScheme] || {
    iconBg: 'bg-blue-50 text-blue-600 border-blue-200',
    accentGlow: 'hover:border-blue-300',
    topLine: 'bg-blue-600',
  };

  return (
    <div
      className={`bg-white rounded-xl border border-slate-200/90 p-5 shadow-card hover:shadow-card-hover ${colorStyles.accentGlow} hover:-translate-y-0.5 transition-all duration-200 flex flex-col justify-between relative overflow-hidden group`}
    >
      {/* Top subtle line */}
      <div className={`absolute top-0 left-0 right-0 h-[2.5px] ${colorStyles.topLine} opacity-80`} />

      <div className="flex items-start justify-between">
        <div className="space-y-1">
          <p className="text-[11px] font-bold uppercase tracking-wider text-slate-500">
            {title}
          </p>
          <h3 className="text-2xl font-extrabold text-slate-900 tracking-tight">
            {value}
          </h3>
        </div>
        {Icon && (
          <div
            className={`p-2.5 rounded-xl border shadow-xs transition-transform duration-200 group-hover:scale-105 ${colorStyles.iconBg}`}
          >
            <Icon className="w-5 h-5" />
          </div>
        )}
      </div>

      <div className="mt-3.5 pt-3 border-t border-slate-100 flex items-center justify-between text-xs">
        <span className="text-slate-500 truncate max-w-[200px] text-[11px] font-medium" title={subtitle}>
          {subtitle}
        </span>
        {trend !== undefined && trend !== null && (
          <span
            className={`inline-flex items-center gap-1 font-bold text-xs ${
              trend > 0
                ? 'text-emerald-600'
                : trend < 0
                ? 'text-rose-600'
                : 'text-slate-500'
            }`}
          >
            {trend > 0 ? (
              <TrendingUp className="w-3.5 h-3.5" />
            ) : trend < 0 ? (
              <TrendingDown className="w-3.5 h-3.5" />
            ) : (
              <Minus className="w-3.5 h-3.5" />
            )}
            {trend > 0 ? `+${trend}%` : `${trend}%`}
            {trendLabel && <span className="font-normal text-slate-400">({trendLabel})</span>}
          </span>
        )}
      </div>
    </div>
  );
}
