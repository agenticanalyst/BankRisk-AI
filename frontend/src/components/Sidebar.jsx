import React from 'react';
import { NavLink } from 'react-router-dom';
import {
  LayoutDashboard,
  ShieldCheck,
  HeartPulse,
  BrainCircuit,
  SlidersHorizontal,
  GitCompare,
  ShieldAlert,
  PieChart,
  ActivitySquare,
  Settings,
  ChevronLeft,
  ChevronRight,
  Landmark,
  Shield,
} from 'lucide-react';

const NAV_ITEMS = [
  { name: 'Overview', path: '/', icon: LayoutDashboard },
  { name: 'Credit Risk Prediction', path: '/credit-risk', icon: ShieldCheck },
  { name: 'Financial Health', path: '/financial-health', icon: HeartPulse },
  { name: 'Explainable AI', path: '/explainable-ai', icon: BrainCircuit },
  { name: 'What-If Simulation', path: '/what-if', icon: SlidersHorizontal },
  { name: 'Counterfactual Analysis', path: '/counterfactual', icon: GitCompare },
  { name: 'Fraud Risk Signals', path: '/fraud-risk', icon: ShieldAlert },
  { name: 'Portfolio Analytics', path: '/portfolio-analytics', icon: PieChart },
  { name: 'Model Monitoring', path: '/model-monitoring', icon: ActivitySquare },
  { name: 'Settings', path: '/settings', icon: Settings },
  { name: 'Admin Dashboard', path: '/admin', icon: ShieldCheck },
];

export default function Sidebar({ collapsed, setCollapsed }) {
  return (
    <aside
      className={`fixed top-0 left-0 z-30 h-screen bg-white border-r border-slate-200/90 transition-all duration-300 flex flex-col shadow-xs ${
        collapsed ? 'w-20' : 'w-64'
      }`}
    >
      {/* Brand Header */}
      <div className="h-16 flex items-center justify-between px-4 border-b border-slate-100">
        <div className="flex items-center space-x-3 overflow-hidden">
          <div className="w-10 h-10 rounded-xl bg-gradient-to-tr from-[#173B67] via-[#1E4D88] to-[#2563EB] flex items-center justify-center text-white shadow-md shadow-blue-900/20 flex-shrink-0 ring-2 ring-blue-50">
            <Landmark className="w-5 h-5" />
          </div>

          {!collapsed && (
            <div className="flex flex-col min-w-0">
              <span className="font-extrabold text-base tracking-tight text-slate-900 flex items-center gap-1.5">
                BankRisk{' '}
                <span className="text-white font-extrabold text-[10px] px-1.5 py-0.5 bg-gradient-to-r from-blue-600 to-indigo-600 rounded-md shadow-xs tracking-wider">
                  AI
                </span>
              </span>

              <span className="text-[10px] font-semibold text-slate-400 uppercase tracking-widest truncate mt-0.5">
                Credit Intelligence
              </span>
            </div>
          )}
        </div>

        <button
          onClick={() => setCollapsed(!collapsed)}
          className="p-1.5 rounded-lg text-slate-400 hover:text-slate-700 hover:bg-slate-100/80 transition-colors ml-auto"
          title={collapsed ? 'Expand sidebar' : 'Collapse sidebar'}
        >
          {collapsed ? (
            <ChevronRight className="w-4 h-4" />
          ) : (
            <ChevronLeft className="w-4 h-4" />
          )}
        </button>
      </div>

      {/* Navigation Links */}
      <div className="flex-1 overflow-y-auto px-3 py-4 space-y-1">
        {!collapsed && (
          <div className="px-3 pb-2 text-[10px] font-bold tracking-widest text-slate-400 uppercase">
            Intelligence Navigation
          </div>
        )}

        {NAV_ITEMS.map((item) => {
          const Icon = item.icon;

          return (
            <NavLink
              key={item.path}
              to={item.path}
              end={item.path === '/'}
              className={({ isActive }) =>
                `flex items-center gap-3 px-3.5 py-2.5 rounded-xl text-xs sm:text-sm font-medium transition-all duration-150 group relative ${
                  isActive
                    ? 'bg-gradient-to-r from-[#173B67] via-[#1E4D88] to-[#2563EB] text-white shadow-md shadow-blue-900/15 font-semibold'
                    : 'text-slate-600 hover:text-blue-700 hover:bg-blue-50/70'
                } ${collapsed ? 'justify-center' : ''}`
              }
              title={collapsed ? item.name : undefined}
            >
              {({ isActive }) => (
                <>
                  <Icon
                    className={`w-4 h-4 sm:w-5 sm:h-5 flex-shrink-0 transition-all duration-150 ${
                      isActive
                        ? 'text-white'
                        : 'text-slate-400 group-hover:text-blue-600 group-hover:scale-110'
                    }`}
                  />

                  {!collapsed && (
                    <span className="truncate tracking-tight">
                      {item.name}
                    </span>
                  )}

                  {collapsed && (
                    <div className="absolute left-full ml-3 px-2.5 py-1.5 bg-slate-900 text-white text-xs font-semibold rounded-lg whitespace-nowrap opacity-0 group-hover:opacity-100 pointer-events-none transition-opacity z-50 shadow-xl">
                      {item.name}
                    </div>
                  )}
                </>
              )}
            </NavLink>
          );
        })}
      </div>

      {/* Sidebar Footer */}
      <div className="p-3 border-t border-slate-100">
        {!collapsed ? (
          <div className="p-3 bg-gradient-to-r from-slate-50 to-blue-50/40 rounded-xl border border-slate-200/80 flex items-center gap-3">
            <div className="w-8 h-8 rounded-lg bg-emerald-100/90 text-emerald-700 flex items-center justify-center flex-shrink-0 font-bold text-xs shadow-xs">
              <Shield className="w-4 h-4" />
            </div>

            <div className="min-w-0">
              <div className="text-xs font-bold text-slate-800 flex items-center gap-1.5">
                Model v1.0.0
                <span className="text-[9px] font-bold px-1 py-0.5 bg-blue-100 text-blue-700 rounded uppercase">
                  Spark
                </span>
              </div>

              <div className="text-[11px] text-emerald-600 font-semibold flex items-center gap-1.5 mt-0.5">
                <span className="w-1.5 h-1.5 rounded-full bg-emerald-500 animate-pulse"></span>
                Inference Ready
              </div>
            </div>
          </div>
        ) : (
          <div className="flex justify-center py-1">
            <span
              className="w-2.5 h-2.5 rounded-full bg-emerald-500 animate-pulse ring-4 ring-emerald-100"
              title="System Online"
            ></span>
          </div>
        )}
      </div>
    </aside>
  );
}
