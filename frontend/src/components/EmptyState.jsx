import React from 'react';
import { Database, AlertCircle, RefreshCw } from 'lucide-react';

export default function EmptyState({
  icon: Icon = Database,
  title = 'No Data Available',
  description = 'No credit assessment records found for this section. Please ensure data is loaded in the backend.',
  actionLabel,
  onAction,
  variant = 'default', // 'default' | 'error'
}) {
  return (
    <div className="bg-white rounded-xl border border-slate-200/80 p-8 text-center flex flex-col items-center justify-center max-w-md mx-auto my-6 shadow-xs">
      <div
        className={`w-12 h-12 rounded-2xl flex items-center justify-center mb-3 ${
          variant === 'error'
            ? 'bg-rose-50 text-rose-600 border border-rose-100'
            : 'bg-slate-100 text-slate-500 border border-slate-200'
        }`}
      >
        <Icon className="w-6 h-6" />
      </div>
      <h4 className="text-sm font-bold text-slate-900 tracking-tight mb-1">
        {title}
      </h4>
      <p className="text-xs text-slate-500 leading-relaxed mb-4">
        {description}
      </p>
      {actionLabel && onAction && (
        <button
          onClick={onAction}
          className="inline-flex items-center gap-2 px-3.5 py-1.5 rounded-lg text-xs font-semibold bg-slate-900 text-white hover:bg-slate-800 transition-colors shadow-xs"
        >
          <RefreshCw className="w-3.5 h-3.5" />
          {actionLabel}
        </button>
      )}
    </div>
  );
}
