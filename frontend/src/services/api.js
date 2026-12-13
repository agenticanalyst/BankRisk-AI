import axios from 'axios';

const API = axios.create({
  baseURL: import.meta.env.VITE_API_URL || '/backend-api',
  timeout: 30000,
  headers: {
    'Content-Type': 'application/json',
  },
});

// REQUEST INTERCEPTOR
API.interceptors.request.use(
  (config) => {
    const token = sessionStorage.getItem('access_token');

    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }

    return config;
  },
  (error) => Promise.reject(error)
);

// RESPONSE INTERCEPTOR
API.interceptors.response.use(
  (response) => response,
  (error) => {
    let message = 'An unexpected error occurred';

    if (error.code === 'ECONNABORTED') {
      message = 'Request timed out. Please try again.';
    } else if (!error.response) {
      message =
        'Unable to connect to server. Check backend and proxy.';
    } else if (error.response.status === 422) {
      const detail = error.response.data?.detail;

      message = Array.isArray(detail)
        ? detail.map((item) => item.msg).join('. ')
        : detail || 'Validation error.';
    } else {
      message =
        error.response.data?.detail ||
        error.response.data?.error ||
        'Server error. Please try again.';
    }

    return Promise.reject({
      message,
      status: error.response?.status,
      response: error.response,
    });
  }
);

// API METHODS
const api = {
  // Health
  getHealth: () => API.get('/health'),

  // Customers
  getCustomers: () => API.get('/customers/'),

  // Credit Risk
  predictRisk: (data) => API.post('/predict-risk', data),

  // Financial Health
  getFinancialHealth: (data) =>
    API.post('/financial-health', data),

  // Explainable AI
  explainRisk: (data) =>
    API.post('/explain-risk', data),

  // What If
  whatIfSimulation: (data) =>
    API.post('/what-if', data),

  // Counterfactual
  getCounterfactual: (data) =>
    API.post('/counterfactual', data),

  // Portfolio Analytics - GET
  getPortfolioRisk: () =>
    API.get('/api/portfolio-risk'),

  // Fraud Risk
  getFraudRisk: (data) =>
    API.post('/api/fraud-risk', data),

  // Model Monitoring
  getModelMonitoring: (data) =>
    API.post('/api/model-monitoring', data),

  // Authentication
  register: (data) =>
    API.post('/auth/register', data),

  login: (data) =>
    API.post('/auth/login', data),

  refreshToken: (data) =>
    API.post('/auth/refresh', data),

  logout: (data) =>
    API.post('/auth/logout', data),
};

export default api;
