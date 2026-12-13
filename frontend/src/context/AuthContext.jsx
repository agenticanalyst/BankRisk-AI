import React, {
  createContext,
  useContext,
  useEffect,
  useState
} from 'react';

import api from '../services/api';

const AuthContext = createContext(null);

export function AuthProvider({ children }) {

  const [user, setUser] = useState(null);
  const [accessToken, setAccessToken] = useState(null);
  const [loading, setLoading] = useState(true);

  // Clear previous persistent login on fresh application load
  useEffect(() => {
    localStorage.removeItem('access_token');
    localStorage.removeItem('refresh_token');

    sessionStorage.removeItem('access_token');
    sessionStorage.removeItem('refresh_token');

    setUser(null);
    setAccessToken(null);
    setLoading(false);
  }, []);

  // Save tokens after successful login
  const saveTokens = (data) => {
    sessionStorage.setItem('access_token', data.access_token);
    sessionStorage.setItem('refresh_token', data.refresh_token);
    setAccessToken(data.access_token);
  };

  // Login
  const login = async (credentials) => {
    const response = await api.login(credentials);

    saveTokens(response.data);

    try {
      const profileResponse = await fetch(
        `${import.meta.env.VITE_API_URL || '/backend-api'}/auth/me`,
        {
          headers: {
            Authorization: `Bearer ${response.data.access_token}`
          }
        }
      );

      if (!profileResponse.ok) {
        throw new Error('Unable to load user profile');
      }

      const profile = await profileResponse.json();
      setUser(profile);

      return profile;

    } catch (error) {
      sessionStorage.removeItem('access_token');
      sessionStorage.removeItem('refresh_token');

      setAccessToken(null);
      setUser(null);

      throw error;
    }
  };

  // Register
  const register = async (userData) => {
    const response = await api.register(userData);
    return response.data;
  };

  // Logout
  const logout = async () => {
    const refreshToken = sessionStorage.getItem('refresh_token');

    try {
      if (refreshToken) {
        await api.logout({
          refresh_token: refreshToken
        });
      }
    } finally {
      sessionStorage.removeItem('access_token');
      sessionStorage.removeItem('refresh_token');

      setAccessToken(null);
      setUser(null);
    }
  };

  // Refresh access token
  const refreshAccessToken = async () => {
    const refreshToken = sessionStorage.getItem('refresh_token');

    if (!refreshToken) {
      await logout();
      return false;
    }

    try {
      const response = await api.refreshToken({
        refresh_token: refreshToken
      });

      saveTokens(response.data);
      return true;

    } catch {
      await logout();
      return false;
    }
  };

  return (
    <AuthContext.Provider
      value={{
        user,
        accessToken,
        loading,
        login,
        register,
        logout,
        refreshAccessToken
      }}
    >
      {children}
    </AuthContext.Provider>
  );
}

export function useAuth() {
  return useContext(AuthContext);
}
