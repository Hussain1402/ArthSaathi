/** ArenaPage — simulation game with 5-phase duel against Smart Shashi. */

import { useState, useEffect, useCallback } from 'react';
import { useNavigate } from 'react-router-dom';
import useArenaStore from '../stores/useArenaStore';
import useCoachStore from '../stores/useCoachStore';

export default function ArenaPage() {
  const navigate = useNavigate();
  const {
    roundNumber, currentPhase, userValue, shashiValue,
    currentShock, timeRemaining, allocation, isPlaying,
    roundComplete, roundResult, shockCards,
    startRound, setAllocation, submitPhase, endRound,
    setTimeRemaining, resetArena,
  } = useArenaStore();
  const openCoach = useCoachStore((s) => s.open);

  const [loading, setLoading] = useState(false);
  const [phaseSubmitting, setPhaseSubmitting] = useState(false);
  const [showResult, setShowResult] = useState(false);

  // Timer countdown
  useEffect(() => {
    if (!isPlaying || timeRemaining <= 0) return;
    const interval = setInterval(() => {
      setTimeRemaining(timeRemaining - 1);
    }, 1000);
    return () => clearInterval(interval);
  }, [isPlaying, timeRemaining]);

  // Auto-submit on timer expiry
  useEffect(() => {
    if (isPlaying && timeRemaining === 0) {
      handleSubmitPhase();
    }
  }, [timeRemaining, isPlaying]);

  // End round when complete
  useEffect(() => {
    if (roundComplete && !roundResult) {
      endRound().then(() => setShowResult(true));
    }
  }, [roundComplete]);

  const handleStartRound = async () => {
    setLoading(true);
    try {
      await startRound();
    } catch (err) {
      alert('Failed to start: ' + err.message);
    } finally {
      setLoading(false);
    }
  };

  const handleSubmitPhase = async () => {
    if (phaseSubmitting) return;
    setPhaseSubmitting(true);
    try {
      await submitPhase();
    } catch (err) {
      alert('Phase error: ' + err.message);
    } finally {
      setPhaseSubmitting(false);
    }
  };

  const allocationTotal = Object.values(allocation).reduce((a, b) => a + b, 0);

  // Timer ring calculations
  const timerRadius = 28;
  const timerCirc = 2 * Math.PI * timerRadius;
  const timerOffset = timerCirc - (timeRemaining / 60) * timerCirc;

  // Match lobby (pre-game)
  if (!isPlaying && !roundComplete) {
    return (
      <div className="page flex flex-col items-center justify-center" style={{ minHeight: '100vh' }}>
        <div style={{ maxWidth: 480, width: '100%' }}>
          <div className="text-center mb-5">
            <div style={{ fontSize: 64 }}>⚔️</div>
            <h1 className="text-3xl font-bold mt-3">The Arena</h1>
            <p className="text-secondary mt-2">Virtual Investment Duel</p>
          </div>

          <div className="card-glass mb-4">
            <div className="text-center">
              <div className="text-sm text-secondary mb-2">Your Virtual Purse</div>
              <div className="text-3xl font-bold text-gold">₹25,000</div>
              <p className="text-muted text-xs mt-3">
                🎮 This is a simulation. Arena results do not affect your Garden portfolio.
              </p>
            </div>
          </div>

          <div className="card-glass mb-4">
            <h3 className="font-semibold mb-2">How it works</h3>
            <ul className="text-sm text-secondary" style={{ listStyle: 'none', display: 'flex', flexDirection: 'column', gap: 'var(--space-2)' }}>
              <li>1️⃣ A shock card reveals a financial scenario</li>
              <li>2️⃣ Allocate funds across Growth, Rainy Day & Safety</li>
              <li>3️⃣ Smart Shashi makes his own allocation</li>
              <li>4️⃣ The shock impacts your portfolios differently</li>
              <li>5️⃣ After 5 rounds, see who made better decisions!</li>
            </ul>
          </div>

          <button
            className="btn btn-accent btn-full btn-lg"
            onClick={handleStartRound}
            disabled={loading}
          >
            {loading ? '⏳ Setting up...' : '🎮 Start Duel'}
          </button>

          <button
            className="btn btn-ghost btn-full mt-3"
            onClick={() => navigate('/garden')}
          >
            ← Back to Garden
          </button>
        </div>
      </div>
    );
  }

  // Round result screen
  if (showResult && roundResult) {
    const userWon = roundResult.user_won;
    return (
      <div className="page flex flex-col items-center justify-center" style={{ minHeight: '100vh' }}>
        <div style={{ maxWidth: 480, width: '100%' }}>
          <div className="text-center mb-5" style={{ animation: 'slideUp 0.5s ease' }}>
            <div style={{ fontSize: 72 }}>{userWon ? '🎉' : '💪'}</div>
            <h1 className="text-3xl font-bold mt-3">
              {userWon ? 'You Win!' : 'Good Try!'}
            </h1>
            <p className="text-secondary mt-2">
              {userWon
                ? 'Your investment strategy outperformed Smart Shashi!'
                : "Smart Shashi edged ahead this time. You'll get better!"}
            </p>
          </div>

          <div className="card-glass mb-4">
            <div className="flex justify-between items-center">
              <div>
                <div className="text-sm text-secondary">Your Value</div>
                <div className={`text-xl font-bold ${userWon ? 'text-emerald' : 'text-coral'}`}>
                  ₹{roundResult.final_user_value.toLocaleString('en-IN')}
                </div>
              </div>
              <div className="text-center">
                <span className="badge badge-virtual">VS</span>
              </div>
              <div className="text-right">
                <div className="text-sm text-secondary">Shashi's Value</div>
                <div className={`text-xl font-bold ${!userWon ? 'text-emerald' : 'text-coral'}`}>
                  ₹{roundResult.final_shashi_value.toLocaleString('en-IN')}
                </div>
              </div>
            </div>
            <div className="text-center mt-3">
              <span className="text-sm text-secondary">
                Margin: ₹{roundResult.margin.toLocaleString('en-IN')}
              </span>
            </div>
          </div>

          <div className="flex flex-col gap-3">
            <button className="btn btn-primary btn-full" onClick={() => navigate('/panchayat')}>
              🗣️ View Analysis (Panchayat)
            </button>
            <button className="btn btn-accent btn-full" onClick={() => { resetArena(); }}>
              🔄 Play Again
            </button>
            <button className="btn btn-ghost btn-full" onClick={() => { resetArena(); navigate('/garden'); }}>
              🌱 Back to Garden
            </button>
          </div>
        </div>

        <div className="zero-risk-banner">
          🎮 All transactions are virtual. No real money used. Educational purposes only.
        </div>
      </div>
    );
  }

  // Active game
  return (
    <div className="page" style={{ paddingTop: 'calc(var(--space-7) + 24px)' }}>
      {/* Zero-risk banner */}
      <div className="zero-risk-banner">
        🎮 All transactions are virtual. No real money used. Educational purposes only.
      </div>

      {/* HUD */}
      <div className="hud mb-4">
        <div>
          <div className="hud-label">You</div>
          <div className="hud-value text-emerald">₹{userValue.toLocaleString('en-IN')}</div>
        </div>
        <div className="phase-dots">
          {[1, 2, 3, 4, 5].map((p) => (
            <div
              key={p}
              className={`phase-dot ${p === currentPhase ? 'active' : ''} ${p < currentPhase ? 'completed' : ''}`}
            />
          ))}
        </div>
        <div className="text-right">
          <div className="hud-label">Shashi</div>
          <div className="hud-value text-coral">₹{shashiValue.toLocaleString('en-IN')}</div>
        </div>
      </div>

      {/* Timer */}
      <div className="flex justify-center mb-4">
        <div className="timer-ring">
          <svg width="64" height="64" viewBox="0 0 64 64">
            <circle className="timer-bg" cx="32" cy="32" r={timerRadius} />
            <circle
              className="timer-fill"
              cx="32" cy="32" r={timerRadius}
              strokeDasharray={timerCirc}
              strokeDashoffset={timerOffset}
              style={{ stroke: timeRemaining <= 10 ? 'var(--color-coral)' : 'var(--color-gold)' }}
            />
          </svg>
          <div className="timer-text" style={{ color: timeRemaining <= 10 ? 'var(--color-coral)' : 'var(--color-gold)' }}>
            {timeRemaining}
          </div>
        </div>
      </div>

      {/* Shock Card */}
      {currentShock && (
        <div className="shock-card mb-4">
          <div className="badge badge-category mb-2">{currentShock.category} · Phase {currentPhase}/5</div>
          <h3 className="shock-title">{currentShock.title}</h3>
          <p className="shock-description">{currentShock.description}</p>
          <div className={`shock-severity shock-severity--${currentShock.severity} mt-2`}>
            ⚡ {currentShock.severity?.toUpperCase()} impact
          </div>
        </div>
      )}

      {/* Allocation Buckets */}
      <div className="flex flex-col gap-3 mb-4">
        {[
          { key: 'growth', label: 'Growth', emoji: '📈', cls: 'bucket-growth' },
          { key: 'rainy_day', label: 'Rainy Day', emoji: '☂️', cls: 'bucket-rainy' },
          { key: 'safety', label: 'Safety', emoji: '🛡️', cls: 'bucket-safety' },
        ].map(({ key, label, emoji, cls }) => (
          <div key={key} className={`${cls} card-glass`} style={{ padding: 'var(--space-3) var(--space-4)' }}>
            <div className="flex justify-between items-center mb-2">
              <span className="font-semibold">{emoji} {label}</span>
              <span className="text-xl font-bold">{allocation[key]}%</span>
            </div>
            <input
              type="range"
              min={0}
              max={100}
              value={allocation[key]}
              onChange={(e) => setAllocation(key, parseInt(e.target.value))}
              style={{ width: '100%', accentColor: key === 'growth' ? 'var(--color-emerald)' : key === 'rainy_day' ? 'var(--color-blue)' : 'var(--color-amber)' }}
              aria-label={`${label} allocation percentage`}
            />
          </div>
        ))}
      </div>

      {/* Total indicator */}
      <div className="text-center mb-4">
        <span className={`text-sm font-semibold ${Math.abs(allocationTotal - 100) <= 1 ? 'text-emerald' : 'text-coral'}`}>
          Total: {allocationTotal}%
          {Math.abs(allocationTotal - 100) > 1 && ' (must equal 100%)'}
        </span>
      </div>

      {/* Submit */}
      <button
        className="btn btn-primary btn-full btn-lg"
        disabled={Math.abs(allocationTotal - 100) > 1 || phaseSubmitting}
        onClick={handleSubmitPhase}
      >
        {phaseSubmitting ? '⏳ Processing...' : `✅ Confirm Phase ${currentPhase}`}
      </button>

      {/* Coach FAB */}
      <button
        className="fab fab-primary"
        aria-label="Open Game Coach"
        onClick={() => openCoach('arena', {
          shockCardId: currentShock?.id,
          shockTitle: currentShock?.title,
          shockCategory: currentShock?.category,
          phase: currentPhase,
          allocation,
        })}
      >
        🤖
      </button>
    </div>
  );
}
