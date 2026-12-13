import React, { useState, useEffect } from 'react';
import { Outlet } from 'react-router-dom';
import Sidebar from '../components/Sidebar';
import Navbar from '../components/Navbar';
import api from '../services/api';

export default function DashboardLayout() {
  const [collapsed, setCollapsed] = useState(false);
  const [backendConnected, setBackendConnected] = useState(true);

  // Ping backend /health on mount
  useEffect(() => {
    let isMounted = true;
    const checkHealth = async () => {
      try {
        await api.getHealth();
        if (isMounted) setBackendConnected(true);
      } catch (err) {
        if (isMounted) setBackendConnected(false);
      }
    };
    checkHealth();
    const interval = setInterval(checkHealth, 30000);
    return () => {
      isMounted = false;
      clearInterval(interval);
    };
  }, []);

  return (
    <div className="min-h-screen bg-[#F1F5FB] text-slate-800 flex antialiased selection:bg-blue-100 selection:text-blue-900">
      {/* Sidebar */}
      <Sidebar collapsed={collapsed} setCollapsed={setCollapsed} />

      {/* Main Wrapper */}
      <div
        className={`flex-1 flex flex-col min-h-screen transition-all duration-300 ${
          collapsed ? 'ml-20' : 'ml-64'
        }`}
      >
        {/* Navbar */}
        <Navbar backendConnected={backendConnected} />

        {/* Dynamic Route Content */}
        <main className="flex-1 p-5 md:p-8 max-w-7xl w-full mx-auto">
          <Outlet context={{ backendConnected }} />
        </main>

        {/* Footer */}
        <footer className="py-4 px-8 border-t border-slate-200/90 bg-white/70 backdrop-blur-sm text-xs text-slate-400 flex flex-col sm:flex-row items-center justify-between gap-2">
          <div className="flex items-center gap-2">
            <span className="w-1.5 h-1.5 rounded-full bg-blue-600"></span>
            <span className="font-medium text-slate-600">BankRisk AI</span>
            <span>— Enterprise Credit Risk Intelligence & Decision Support</span>
          </div>
          <div className="flex items-center gap-4 text-[11px] text-slate-500 font-medium">
            <span className="hover:text-slate-800 transition-colors">ISO 27001 Certified</span>
            <span>•</span>
            <span className="hover:text-slate-800 transition-colors">Basel III Aligned</span>
            <span>•</span>
            <span className="px-2 py-0.5 rounded-full bg-slate-100 border border-slate-200 font-mono text-[10px] text-slate-600">
              v1.0.0 Prod
            </span>
          </div>
        </footer>
      </div>
    </div>
  );
}
