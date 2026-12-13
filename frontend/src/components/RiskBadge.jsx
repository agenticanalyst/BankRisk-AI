import React from 'react';
import { ShieldCheck, AlertTriangle, ShieldAlert, Sparkles, Activity } from 'lucide-react';

export default function RiskBadge({
  level = 'LOW',
  size = 'md',
  showIcon = false,
  className = '',
}) {
  const normalized = (level || 'LOW').toUpperCase();

  const config = {
    LOW: {
      label: 'LOW RISK',
      bg: 'bg-emerald-50 text-emerald-700 border-emerald-200',
      dot: 'bg-emerald-500 ring-2 ring-emerald-200',
      icon: ShieldCheck,
    },
    MEDIUM: {
      label: 'MEDIUM RISK',
      bg: 'bg-amber-50 text-amber-800 border-amber-200',
      dot: 'bg-amber-500 ring-2 ring-amber-200',
      icon: AlertTriangle,
    },
    HIGH: {
      label: 'HIGH RISK',
      bg: 'bg-rose-50 text-rose-700 border-rose-200',
      dot: 'bg-rose-500 ring-2 ring-rose-200',
      icon: ShieldAlert,
    },
    EXCELLENT: {
      label: 'EXCELLENT',
      bg: 'bg-emerald-50 text-emerald-700 border-emerald-200',
      dot: 'bg-emerald-500 ring-2 ring-emerald-200',
      icon: ShieldCheck,
    },
    GOOD: {
      label: 'GOOD',
      bg: 'bg-blue-50 text-blue-700 border-blue-200',
      dot: 'bg-blue-500 ring-2 ring-blue-200',
      icon: ShieldCheck,
    },
    MODERATE: {
      label: 'MODERATE',
      bg: 'bg-amber-50 text-amber-800 border-amber-200',
      dot: 'bg-amber-500 ring-2 ring-amber-200',
      icon: AlertTriangle,
    },
    POOR: {
      label: 'POOR',
      bg: 'bg-rose-50 text-rose-700 border-rose-200',
      dot: 'bg-rose-500 ring-2 ring-rose-200',
      icon: ShieldAlert,
    },
    STABLE: {
      label: 'STABLE',
      bg: 'bg-emerald-50 text-emerald-700 border-emerald-200',
      dot: 'bg-emerald-500 ring-2 ring-emerald-200',
      icon: ShieldCheck,
    },
    WARNING: {
      label: 'WARNING',
      bg: 'bg-amber-50 text-amber-800 border-amber-200',
      dot: 'bg-amber-500 ring-2 ring-amber-200',
      icon: AlertTriangle,
    },
    DRIFT: {
      label: 'DRIFT DETECTED',
      bg: 'bg-rose-50 text-rose-700 border-rose-200',
      dot: 'bg-rose-500 ring-2 ring-rose-200',
      icon: ShieldAlert,
    },
  }[normalized] || {
    label: normalized,
    bg: 'bg-slate-100 text-slate-700 border-slate-200',
    dot: 'bg-slate-400 ring-2 ring-slate-200',
    icon: ShieldCheck,
  };

  const sizeClasses = {
    sm: 'text-[10px] px-2 py-0.5 gap-1.5 font-bold',
    md: 'text-xs px-2.5 py-1 gap-1.5 font-bold',
    lg: 'text-xs sm:text-sm px-3.5 py-1.5 gap-2 font-extrabold',
  }[size] || 'text-xs px-2.5 py-1 gap-1.5 font-bold';

  const Icon = config.icon;

  return (
    <span
      className={`inline-flex items-center rounded-full border shadow-xs tracking-wider uppercase transition-all duration-150 ${config.bg} ${sizeClasses} ${className}`}
    >
      {showIcon ? (
        <Icon className={size === 'lg' ? 'w-4 h-4' : 'w-3.5 h-3.5'} />
      ) : (
        <span className={`w-1.5 h-1.5 rounded-full ${config.dot}`} />
      )}
      <span>{config.label}</span>
    </span>
  );
}
