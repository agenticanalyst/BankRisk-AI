import { useState } from 'react';
import { useAuth } from '../context/AuthContext';
import { useNavigate } from 'react-router-dom';
import './Login.css';

function Login() {
  const { login } = useAuth();
  const navigate = useNavigate();

  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [error, setError] = useState('');
  const [loading, setLoading] = useState(false);

  const handleLogin = async (e) => {
    e.preventDefault();
    setError('');
    setLoading(true);

    try {
      await login({ email, password });
      navigate('/');
    } catch (err) {
      setError(err.message || 'Invalid email or password');
    } finally {
      setLoading(false);
    }
  };

  return (
    <main className="bankrisk-login">

      {/* LEFT SIDE - PROJECT DESIGN */}
      <section className="login-left">

        <div className="project-badge">
          MINOR PROJECT | 2026–27
        </div>

        <div className="project-copy">

          <h1>
            AI-POWERED BANKING
            <br />
            CREDIT RISK INTELLIGENCE
          </h1>

          <h2>
            &amp; DECISION SUPPORT SYSTEM
          </h2>

          <p className="project-tagline">
            Predict <span>•</span> Explain <span>•</span> Simulate <span>•</span> Monitor
          </p>

        </div>

        <div className="left-bottom">

          <div className="left-divider"></div>

          <p className="project-session">
            BANKRISK AI
            <br />
            Intelligent Banking Risk Management
          </p>

          <p className="academic-session">
            Academic Session 2026–27 | Semester V
          </p>

        </div>

      </section>


      {/* RIGHT SIDE - LOGIN FORM */}
      <section className="login-right">

        <div className="login-panel">

          <div className="panel-topline">

            <span className="panel-mark">✦</span>

            <span className="panel-caption">
              SECURE BANKING ACCESS
            </span>

          </div>


          <div className="login-heading">

            <span className="welcome-tag">
              WELCOME BACK
            </span>

            <h2>Sign In</h2>

            <p>
              Access your intelligent risk dashboard.
            </p>

          </div>


          <form onSubmit={handleLogin}>

            <label htmlFor="email">
              Email Address
            </label>

            <input
              id="email"
              type="email"
              placeholder="Enter your email"
              value={email}
              onChange={(e) => setEmail(e.target.value)}
              autoComplete="username"
              required
            />


            <label htmlFor="password">
              Password
            </label>

            <input
              id="password"
              type="password"
              placeholder="Enter your password"
              value={password}
              onChange={(e) => setPassword(e.target.value)}
              autoComplete="current-password"
              required
            />


            {error && (
              <div className="login-error">
                {error}
              </div>
            )}


            <button type="submit" disabled={loading}>
              {loading ? 'Signing in...' : 'Sign In →'}
            </button>

          </form>


          <div className="panel-footer">

            <span>SECURE BANKING ACCESS</span>

            <span>Protected by AI Security</span>

          </div>

        </div>


        <p className="login-copyright">
          © 2026 BankRisk AI. Intelligent Financial Decisions.
        </p>

      </section>

    </main>
  );
}

export default Login;
