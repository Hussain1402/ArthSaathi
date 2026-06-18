/** LoginPage — phone OTP authentication (demo mode for hackathon). */

import { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import useUserStore from '../stores/useUserStore';

export default function LoginPage() {
  const [phone, setPhone] = useState('');
  const [otp, setOtp] = useState('');
  const [step, setStep] = useState('phone'); // 'phone' | 'otp'
  const [error, setError] = useState('');
  const navigate = useNavigate();
  const demoLogin = useUserStore((s) => s.demoLogin);
  const fetchPersona = useUserStore((s) => s.fetchPersona);

  const handleSendOtp = (e) => {
    e.preventDefault();
    if (phone.length < 10) {
      setError('Please enter a valid 10-digit phone number');
      return;
    }
    setError('');
    setStep('otp');
  };

  const handleVerifyOtp = async (e) => {
    e.preventDefault();
    if (otp.length < 4) {
      setError('Please enter the OTP');
      return;
    }

    // Demo mode: generate deterministic user ID from phone
    const demoUserId = crypto.randomUUID
      ? crypto.randomUUID()
      : 'demo-' + phone;

    demoLogin(demoUserId);

    // Check if persona exists
    try {
      await fetchPersona();
      navigate('/garden');
    } catch {
      navigate('/onboard');
    }
  };

  return (
    <div className="page flex flex-col items-center justify-center" style={{ minHeight: '100vh' }}>
      <div className="wizard" style={{ width: '100%', maxWidth: 400 }}>
        {/* Logo */}
        <div className="text-center mb-5">
          <div style={{ fontSize: 48, marginBottom: 8 }}>💰</div>
          <h1 className="text-3xl font-bold" style={{ background: 'linear-gradient(135deg, var(--color-gold), var(--color-emerald))', WebkitBackgroundClip: 'text', WebkitTextFillColor: 'transparent' }}>
            ArthSaathi
          </h1>
          <p className="text-secondary mt-2">Your AI Financial Literacy Companion</p>
        </div>

        <div className="card-glass mt-5">
          {step === 'phone' ? (
            <form onSubmit={handleSendOtp}>
              <h2 className="text-xl font-semibold mb-4">Welcome!</h2>
              <p className="text-secondary text-sm mb-4">Enter your phone number to get started</p>

              <label className="label" htmlFor="phone-input">Phone Number</label>
              <div className="flex gap-2 mb-4">
                <span className="input" style={{ width: 64, textAlign: 'center', flexShrink: 0 }}>+91</span>
                <input
                  id="phone-input"
                  type="tel"
                  className="input"
                  placeholder="9876543210"
                  value={phone}
                  onChange={(e) => setPhone(e.target.value.replace(/\D/g, '').slice(0, 10))}
                  maxLength={10}
                  autoFocus
                />
              </div>

              {error && <p className="text-coral text-sm mb-3">{error}</p>}

              <button type="submit" className="btn btn-primary btn-full btn-lg">
                Send OTP →
              </button>
            </form>
          ) : (
            <form onSubmit={handleVerifyOtp}>
              <h2 className="text-xl font-semibold mb-4">Verify OTP</h2>
              <p className="text-secondary text-sm mb-4">
                Enter the 6-digit code sent to +91 {phone}
              </p>

              <label className="label" htmlFor="otp-input">OTP Code</label>
              <input
                id="otp-input"
                type="text"
                className="input mb-4"
                placeholder="123456"
                value={otp}
                onChange={(e) => setOtp(e.target.value.replace(/\D/g, '').slice(0, 6))}
                maxLength={6}
                autoFocus
                style={{ letterSpacing: '0.3em', textAlign: 'center', fontSize: 'var(--font-size-xl)' }}
              />

              <p className="text-muted text-xs mb-4" style={{ textAlign: 'center' }}>
                🎮 Demo mode — enter any 4+ digit code
              </p>

              {error && <p className="text-coral text-sm mb-3">{error}</p>}

              <button type="submit" className="btn btn-primary btn-full btn-lg">
                Verify & Continue →
              </button>

              <button
                type="button"
                className="btn btn-ghost btn-full mt-3"
                onClick={() => { setStep('phone'); setOtp(''); setError(''); }}
              >
                ← Change Number
              </button>
            </form>
          )}
        </div>

        <p className="text-muted text-xs text-center mt-4">
          By continuing, you agree to our Terms of Service
        </p>
      </div>
    </div>
  );
}
