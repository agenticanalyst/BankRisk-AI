import React, { useState } from 'react';
import { useLocation, Link } from 'react-router-dom';
import {
  Search,
  Bell,
  ChevronRight,
  ShieldCheck,
  AlertCircle,
  Sparkles,
  X,
  CheckCheck,
  Activity,
} from 'lucide-react';

const ROUTE_TITLES = {
  '/': { title: 'Credit Risk Intelligence', breadcrumb: 'Overview' },
  '/credit-risk': { title: 'Credit Risk Assessment', breadcrumb: 'Prediction' },
  '/financial-health': { title: 'Financial Health Scoring', breadcrumb: 'Financial Health' },
  '/explainable-ai': { title: 'Explainable AI & Feature Impact', breadcrumb: 'Explainable AI' },
  '/what-if': { title: 'What-If Simulation Engine', breadcrumb: 'What-If Simulation' },
  '/counterfactual': { title: 'Counterfactual Recommendations', breadcrumb: 'Counterfactual Analysis' },
  '/fraud-risk': { title: 'Fraud Risk Signals & Heuristics', breadcrumb: 'Fraud Risk Signals' },
  '/portfolio-analytics': { title: 'Portfolio Risk Analytics', breadcrumb: 'Portfolio Analytics' },
  '/model-monitoring': { title: 'Model Performance & Drift Monitoring', breadcrumb: 'Model Monitoring' },
  '/settings': { title: 'System Configuration', breadcrumb: 'Settings' },
};

const INITIAL_NOTIFICATIONS = [
  {
    id: 1,
    title: 'High Credit Risk Alert',
    message: 'A customer has been classified as HIGH risk.',
    time: '2 min ago',
    type: 'risk',
    read: false,
  },
  {
    id: 2,
    title: 'Fraud Signal Detected',
    message: 'Unusual financial activity detected.',
    time: '15 min ago',
    type: 'fraud',
    read: false,
  },
  {
    id: 3,
    title: 'Model Monitoring',
    message: 'Model performance check completed.',
    time: '1 hour ago',
    type: 'model',
    read: true,
  },
  {
    id: 4,
    title: 'System Status',
    message: 'BankRisk AI system is running.',
    time: '2 hours ago',
    type: 'system',
    read: true,
  },
];

export default function Navbar({ backendConnected = true }) {
  const location = useLocation();

  const [showNotifications, setShowNotifications] = useState(false);
  const [notifications, setNotifications] = useState(INITIAL_NOTIFICATIONS);

  const currentRoute = ROUTE_TITLES[location.pathname] || {
    title: 'Credit Risk Platform',
    breadcrumb: 'Dashboard',
  };

  const unreadCount = notifications.filter(n => !n.read).length;

  const markAllRead = () => {
    setNotifications(prev =>
      prev.map(notification => ({
        ...notification,
        read: true,
      }))
    );
  };

  const markAsRead = (id) => {
    setNotifications(prev =>
      prev.map(notification =>
        notification.id === id
          ? { ...notification, read: true }
          : notification
      )
    );
  };

  const getNotificationIcon = (type) => {
    switch (type) {
      case 'risk':
        return <AlertCircle className="w-5 h-5 text-red-500" />;

      case 'fraud':
        return <ShieldCheck className="w-5 h-5 text-orange-500" />;

      case 'model':
        return <Activity className="w-5 h-5 text-purple-500" />;

      default:
        return <Sparkles className="w-5 h-5 text-blue-500" />;
    }
  };

  return (
    <header className="sticky top-0 z-30 h-16 bg-white/90 backdrop-blur-md border-b border-slate-200 px-6 flex items-center justify-between shadow-sm">

      {/* Left: Breadcrumb and Title */}
      <div className="flex flex-col">
        <nav className="flex items-center space-x-1.5 text-[11px] text-slate-400 font-semibold uppercase tracking-wider">
          <Link to="/" className="hover:text-blue-600">
            BankRisk AI
          </Link>

          <ChevronRight className="w-3 h-3 text-slate-300" />

          <span className="text-blue-600 font-bold">
            {currentRoute.breadcrumb}
          </span>
        </nav>

        <h1 className="text-base sm:text-lg font-extrabold text-slate-900">
          {currentRoute.title}
        </h1>
      </div>

      {/* Center: Search */}
      <div className="hidden md:flex items-center flex-1 max-w-md mx-8">
        <div className="relative w-full">
          <Search className="w-4 h-4 text-slate-400 absolute left-3.5 top-1/2 -translate-y-1/2" />

          <input
            type="text"
            placeholder="Search borrowers, credit scores, risk tiers..."
            className="w-full pl-9 pr-4 py-2 text-xs bg-slate-50 border border-slate-200 rounded-lg outline-none focus:ring-2 focus:ring-blue-500/20 focus:border-blue-500"
          />
        </div>
      </div>

      {/* Right Actions */}
      <div className="flex items-center space-x-3">

        {/* Backend Status */}
        <div
          className={`flex items-center gap-2 px-3 py-1 rounded-full text-xs font-semibold border ${
            backendConnected
              ? 'bg-emerald-50 text-emerald-800 border-emerald-200'
              : 'bg-amber-50 text-amber-800 border-amber-200'
          }`}
        >
          <span
            className={`w-2 h-2 rounded-full ${
              backendConnected ? 'bg-emerald-600' : 'bg-amber-500'
            }`}
          />

          <span className="hidden sm:inline">
            {backendConnected ? 'FastAPI :8000' : 'Backend Offline'}
          </span>
        </div>

        {/* Notification Panel */}
        <div className="relative">

          <button
            onClick={() => setShowNotifications(!showNotifications)}
            className="relative p-2 rounded-lg text-slate-500 hover:text-blue-600 hover:bg-blue-50 transition"
            title="Notifications"
          >
            <Bell className="w-5 h-5" />

            {unreadCount > 0 && (
              <span className="absolute -top-1 -right-1 min-w-4 h-4 px-1 bg-red-500 text-white text-[9px] rounded-full flex items-center justify-center ring-2 ring-white">
                {unreadCount}
              </span>
            )}
          </button>

          {showNotifications && (
            <>
              <div
                className="fixed inset-0 z-40"
                onClick={() => setShowNotifications(false)}
              />

              <div className="absolute right-0 top-12 w-[340px] max-w-[90vw] bg-white rounded-xl shadow-2xl border border-slate-200 z-50 overflow-hidden">

                {/* Header */}
                <div className="flex justify-between items-center p-4 border-b border-slate-100">

                  <div>
                    <h3 className="font-bold text-slate-800">
                      Notifications
                    </h3>

                    <p className="text-xs text-slate-400 mt-1">
                      {unreadCount} unread notifications
                    </p>
                  </div>

                  <div className="flex items-center gap-2">

                    <button
                      onClick={markAllRead}
                      title="Mark all as read"
                      className="p-2 text-blue-600 hover:bg-blue-50 rounded-lg"
                    >
                      <CheckCheck className="w-4 h-4" />
                    </button>

                    <button
                      onClick={() => setShowNotifications(false)}
                      className="p-2 text-slate-400 hover:bg-slate-100 rounded-lg"
                    >
                      <X className="w-4 h-4" />
                    </button>

                  </div>
                </div>

                {/* Notification List */}
                <div className="max-h-[350px] overflow-y-auto">

                  {notifications.length === 0 ? (
                    <div className="p-8 text-center">
                      <Bell className="w-8 h-8 mx-auto text-slate-300" />

                      <p className="text-sm text-slate-500 mt-3">
                        No notifications available
                      </p>
                    </div>
                  ) : (
                    notifications.map(notification => (

                      <button
                        key={notification.id}
                        onClick={() => markAsRead(notification.id)}
                        className={`w-full text-left flex gap-3 p-4 border-b border-slate-100 hover:bg-slate-50 transition ${
                          !notification.read ? 'bg-blue-50/50' : ''
                        }`}
                      >

                        <div className="mt-1">
                          {getNotificationIcon(notification.type)}
                        </div>

                        <div className="flex-1 min-w-0">

                          <div className="flex items-center justify-between gap-2">

                            <p className="text-sm font-bold text-slate-800">
                              {notification.title}
                            </p>

                            {!notification.read && (
                              <span className="w-2 h-2 bg-blue-600 rounded-full flex-shrink-0" />
                            )}

                          </div>

                          <p className="text-xs text-slate-500 mt-1">
                            {notification.message}
                          </p>

                          <p className="text-[10px] text-slate-400 mt-2">
                            {notification.time}
                          </p>

                        </div>

                      </button>

                    ))
                  )}

                </div>

                {/* Footer */}
                <div className="p-3 bg-slate-50 text-center">
                  <button
                    onClick={() => setShowNotifications(false)}
                    className="text-xs font-semibold text-blue-600 hover:text-blue-800"
                  >
                    Close Notifications
                  </button>
                </div>

              </div>
            </>
          )}

        </div>

        {/* User Profile */}
        <div className="flex items-center gap-3 pl-2 border-l border-slate-200">

          <div className="w-8 h-8 rounded-full bg-gradient-to-tr from-[#173B67] to-[#2563EB] text-white flex items-center justify-center font-bold text-xs shadow-sm">
            RA
          </div>

          <div className="hidden lg:flex flex-col text-left">

            <span className="text-xs font-bold text-slate-800">
              Saurabh Sen
            </span>

            <span className="text-[10px] font-semibold text-slate-400 uppercase tracking-wider">
              Risk Analyst
            </span>

          </div>

        </div>

      </div>

    </header>
  );
}