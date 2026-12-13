import React from 'react';

export default function ChartCard({
  title,
  subtitle,
  children,
  action,
  className = '',
  height = 'h-72',
}) {
  return (
    <div
      className={`bg-white rounded-xl border border-slate-200/90 shadow-card hover:shadow-card-hover hover:border-slate-300/90 p-5 sm:p-6 transition-all duration-200 ${className}`}
    >
      <div className="flex flex-col sm:flex-row sm:items-center justify-between pb-3.5 mb-4 border-b border-slate-100 gap-2">
        <div>
          <h3 className="text-sm sm:text-base font-extrabold text-slate-900 tracking-tight flex items-center gap-2">
            {title}
          </h3>
          {subtitle && (
            <p className="text-[11px] sm:text-xs text-slate-500 mt-0.5 font-medium">{subtitle}</p>
          )}
        </div>
        {action && <div className="flex items-center gap-2">{action}</div>}
      </div>
      <div className={`w-full ${height}`}>{children}</div>
    </div>
  );
}
