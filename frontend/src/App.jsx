import { Routes, Route, Navigate } from 'react-router-dom';

import DashboardLayout from './layouts/DashboardLayout';
import ProtectedRoute from './components/ProtectedRoute';
import Login from './pages/Login';

import Overview from './pages/Overview';
import CreditRisk from './pages/CreditRisk';
import FinancialHealth from './pages/FinancialHealth';
import ExplainableAI from './pages/ExplainableAI';
import WhatIfSimulation from './pages/WhatIfSimulation';
import Counterfactual from './pages/Counterfactual';
import FraudRisk from './pages/FraudRisk';
import PortfolioAnalytics from './pages/PortfolioAnalytics';
import ModelMonitoring from './pages/ModelMonitoring';
import Settings from './pages/Settings';
import AdminPanel from './pages/AdminPanel';
import AdminRoute from './components/AdminRoute';



function App() {
  return (
    <Routes>

      {/* Login */}
      <Route path="/login" element={<Login />} />

      {/* Protected Dashboard */}
      <Route element={<ProtectedRoute />}>
        <Route element={<DashboardLayout />}>

          <Route path="/" element={<Overview />} />
          <Route path="/credit-risk" element={<CreditRisk />} />
          <Route path="/financial-health" element={<FinancialHealth />} />
          <Route path="/explainable-ai" element={<ExplainableAI />} />
          <Route path="/what-if" element={<WhatIfSimulation />} />
          <Route path="/counterfactual" element={<Counterfactual />} />
          <Route path="/fraud-risk" element={<FraudRisk />} />
          <Route path="/portfolio-analytics" element={<PortfolioAnalytics />} />
          <Route path="/model-monitoring" element={<ModelMonitoring />} />
          <Route path="/settings" element={<Settings />} />
           <Route element={<AdminRoute />}>
  <Route path="/admin" element={<AdminPanel />} />
</Route>
        </Route>
      </Route>

      <Route path="*" element={<Navigate to="/" replace />} />

    </Routes>
  );
}

export default App;