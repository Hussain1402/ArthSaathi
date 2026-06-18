/** GardenPage — real portfolio dashboard with Tamagotchi avatar. */

import { useEffect, useState } from 'react';
import { useNavigate } from 'react-router-dom';
import useGardenStore from '../stores/useGardenStore';
import useUserStore from '../stores/useUserStore';
import useCoachStore from '../stores/useCoachStore';

const THEME_TIERS = {
  vehicle: ['🚲', '🛵', '🏍️', '🚗', '🏎️'],
  plant: ['🥀', '🌱', '🌿', '🌳', '🌸'],
  pet: ['😿', '🐕', '🐕', '🐕‍🦺', '🦁'],
  home: ['🏚️', '⛺', '🏠', '🏡', '🏰'],
};

const STATE_LABELS = {
  thriving: 'Thriving',
  growing: 'Growing',
  stable: 'Stable',
  struggling: 'Struggling',
  critical: 'Critical',
};

const TIER_GRADIENTS = [
  'linear-gradient(180deg, #1a0e0e, #3a1a1a)',
  'linear-gradient(180deg, #1a1a0e, #3a2a1a)',
  'linear-gradient(180deg, #0e1a1a, #1a2a3a)',
  'linear-gradient(180deg, #0e1a15, #1a3a2a)',
  'linear-gradient(180deg, #1a2a0e, #2a3a1a)',
];

const CATEGORY_LABELS = {
  equity: 'Equity', mutual_fund: 'Mutual Fund', fd: 'FD', insurance: 'Insurance',
  gold: 'Gold', ppf: 'PPF', nps: 'NPS', crypto: 'Crypto', real_estate: 'Real Estate', other: 'Other',
};

export default function GardenPage() {
  const navigate = useNavigate();
  const persona = useUserStore((s) => s.persona);
  const {
    avatarTier, avatarState, portfolioScore, diversificationRatio,
    idleCashPct, totalInvested, totalCurrentValue,
    holdings, holdingsCount, loading, previousTier,
    fetchGarden, addHolding, deleteHolding, clearPreviousTier,
  } = useGardenStore();
  const openCoach = useCoachStore((s) => s.open);

  const [showAddPanel, setShowAddPanel] = useState(false);
  const [newHolding, setNewHolding] = useState({
    asset_name: '', category: 'mutual_fund', amount_invested: '', current_value: '', notes: '',
  });
  const [tierAnimation, setTierAnimation] = useState(null);

  const theme = persona?.avatar_theme || 'plant';
  const tiers = THEME_TIERS[theme] || THEME_TIERS.plant;
  const avatarEmoji = tiers[avatarTier - 1] || tiers[2];

  useEffect(() => {
    fetchGarden();
  }, []);

  // Handle tier transitions
  useEffect(() => {
    if (previousTier !== null && previousTier !== avatarTier) {
      setTierAnimation(previousTier < avatarTier ? 'upgrade' : 'downgrade');
      const timer = setTimeout(() => {
        setTierAnimation(null);
        clearPreviousTier();
      }, 1500);
      return () => clearTimeout(timer);
    }
  }, [previousTier, avatarTier]);

  const handleAddHolding = async () => {
    if (!newHolding.asset_name || !newHolding.amount_invested || !newHolding.current_value) return;
    try {
      await addHolding({
        asset_name: newHolding.asset_name,
        category: newHolding.category,
        amount_invested: parseFloat(newHolding.amount_invested),
        current_value: parseFloat(newHolding.current_value),
        notes: newHolding.notes || null,
      });
      setNewHolding({ asset_name: '', category: 'mutual_fund', amount_invested: '', current_value: '', notes: '' });
      setShowAddPanel(false);
    } catch (err) {
      alert('Failed to add: ' + err.message);
    }
  };

  const profitLoss = totalCurrentValue - totalInvested;
  const profitLossPct = totalInvested > 0 ? ((profitLoss / totalInvested) * 100).toFixed(1) : 0;

  // Score ring calculations
  const ringRadius = 54;
  const ringCircumference = 2 * Math.PI * ringRadius;
  const ringOffset = ringCircumference - (portfolioScore / 100) * ringCircumference;

  return (
    <div className="page" style={{ background: TIER_GRADIENTS[avatarTier - 1], minHeight: '100vh', transition: 'background 0.8s ease' }}>
      {/* Tamagotchi Avatar */}
      <div className="text-center mb-5" style={{ paddingTop: 'var(--space-4)' }}>
        <div
          style={{
            fontSize: 96,
            lineHeight: 1,
            animation: tierAnimation === 'upgrade'
              ? 'tierUpgrade 1.2s ease'
              : tierAnimation === 'downgrade'
              ? 'tierDowngrade 1.2s ease'
              : avatarTier >= 4
              ? 'float 3s ease-in-out infinite'
              : avatarTier <= 1
              ? 'shake 2s ease-in-out infinite'
              : 'pulse 3s ease-in-out infinite',
          }}
          role="img"
          aria-label={`Your ${theme} avatar at tier ${avatarTier} — ${avatarState}`}
        >
          {avatarEmoji}
        </div>

        {/* Score Ring */}
        <div className="flex justify-center mt-3">
          <div style={{ position: 'relative', width: 130, height: 130 }}>
            <svg className="score-ring" width="130" height="130" viewBox="0 0 130 130">
              <circle className="ring-bg" cx="65" cy="65" r={ringRadius} />
              <circle
                className="ring-fill"
                cx="65" cy="65" r={ringRadius}
                strokeDasharray={ringCircumference}
                strokeDashoffset={ringOffset}
                style={{ stroke: portfolioScore >= 61 ? 'var(--color-emerald)' : portfolioScore >= 41 ? 'var(--color-gold)' : 'var(--color-coral)' }}
              />
            </svg>
            <div style={{ position: 'absolute', inset: 0, display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center' }}>
              <span className="text-2xl font-bold">{portfolioScore}</span>
              <span className="text-xs text-secondary">Score</span>
            </div>
          </div>
        </div>

        <div className="mt-2">
          <span className="badge badge-tier">{STATE_LABELS[avatarState] || avatarState} · Tier {avatarTier}</span>
        </div>
      </div>

      {/* Portfolio Summary */}
      <div className="card-glass mb-4">
        <div className="flex justify-between items-center mb-3">
          <div>
            <div className="text-sm text-secondary">Total Invested</div>
            <div className="text-xl font-bold">₹{totalInvested.toLocaleString('en-IN')}</div>
          </div>
          <div className="text-right">
            <div className="text-sm text-secondary">Current Value</div>
            <div className={`text-xl font-bold ${profitLoss >= 0 ? 'text-emerald' : 'text-coral'}`}>
              ₹{totalCurrentValue.toLocaleString('en-IN')}
            </div>
          </div>
        </div>
        <div className="flex justify-between text-sm">
          <span className="text-secondary">P&L: <span className={profitLoss >= 0 ? 'text-emerald' : 'text-coral'}>
            {profitLoss >= 0 ? '+' : ''}₹{profitLoss.toLocaleString('en-IN')} ({profitLossPct}%)
          </span></span>
          <span className="text-secondary">Idle Cash: {idleCashPct.toFixed(0)}%</span>
        </div>
      </div>

      {/* Play Arena Button */}
      <button
        className="btn btn-accent btn-full btn-lg mb-4"
        onClick={() => navigate('/arena')}
        style={{ fontSize: 'var(--font-size-lg)' }}
      >
        ⚔️ Play Arena
      </button>

      {/* Holdings List */}
      <div className="mb-4">
        <div className="flex justify-between items-center mb-3">
          <h2 className="text-lg font-semibold">Your Holdings ({holdingsCount})</h2>
        </div>

        {loading ? (
          <div className="flex flex-col gap-3">
            {[1, 2, 3].map((i) => <div key={i} className="skeleton skeleton-card" />)}
          </div>
        ) : holdings.length === 0 ? (
          <div className="card-glass text-center" style={{ padding: 'var(--space-7)' }}>
            <div style={{ fontSize: 48, marginBottom: 8 }}>📊</div>
            <p className="text-secondary">No investments logged yet</p>
            <p className="text-muted text-sm mt-2">Tap + to add your first holding</p>
          </div>
        ) : (
          <div className="flex flex-col gap-3">
            {holdings.map((h) => (
              <div key={h.id} className="holding-card" onClick={() => {}}>
                <div className="holding-info">
                  <span className="holding-name">{h.asset_name}</span>
                  <span className="holding-category">
                    <span className="badge badge-category">{CATEGORY_LABELS[h.category] || h.category}</span>
                  </span>
                </div>
                <div className="text-right">
                  <div className={h.profit_loss >= 0 ? 'holding-value--profit' : 'holding-value--loss'}>
                    {h.profit_loss >= 0 ? '+' : ''}₹{h.profit_loss.toLocaleString('en-IN')}
                  </div>
                  <div className="text-xs text-muted">
                    {h.profit_loss_pct >= 0 ? '+' : ''}{h.profit_loss_pct}%
                  </div>
                </div>
              </div>
            ))}
          </div>
        )}
      </div>

      {/* FABs */}
      <button
        className="fab fab-secondary"
        aria-label="Upload document for verification"
        onClick={() => alert('Document Verifier — Coming in M6')}
      >
        📄
      </button>

      <button
        className="fab fab-accent"
        aria-label="Add investment holding"
        onClick={() => setShowAddPanel(true)}
      >
        +
      </button>

      <button
        className="fab fab-primary"
        aria-label="Open Portfolio Advisor coach"
        onClick={() => openCoach('garden', {
          portfolioScore,
          avatarTier,
          idleCashPct,
        })}
      >
        🤖
      </button>

      {/* Add Holding Panel */}
      <div className={`panel-overlay ${showAddPanel ? 'active' : ''}`} onClick={() => setShowAddPanel(false)} />
      <div className={`panel ${showAddPanel ? 'active' : ''}`}>
        <div className="panel-handle" />
        <h3 className="text-xl font-semibold mb-4">Add Investment</h3>

        <label className="label">Asset Name</label>
        <input
          className="input mb-3"
          placeholder="e.g. Nifty 50 Index Fund"
          value={newHolding.asset_name}
          onChange={(e) => setNewHolding({ ...newHolding, asset_name: e.target.value })}
        />

        <label className="label">Category</label>
        <select
          className="select mb-3"
          value={newHolding.category}
          onChange={(e) => setNewHolding({ ...newHolding, category: e.target.value })}
        >
          {Object.entries(CATEGORY_LABELS).map(([val, label]) => (
            <option key={val} value={val}>{label}</option>
          ))}
        </select>

        <div className="flex gap-3 mb-3">
          <div style={{ flex: 1 }}>
            <label className="label">Amount Invested (₹)</label>
            <input
              className="input"
              type="number"
              placeholder="10000"
              value={newHolding.amount_invested}
              onChange={(e) => setNewHolding({ ...newHolding, amount_invested: e.target.value })}
            />
          </div>
          <div style={{ flex: 1 }}>
            <label className="label">Current Value (₹)</label>
            <input
              className="input"
              type="number"
              placeholder="12000"
              value={newHolding.current_value}
              onChange={(e) => setNewHolding({ ...newHolding, current_value: e.target.value })}
            />
          </div>
        </div>

        <label className="label">Notes (optional)</label>
        <textarea
          className="textarea mb-4"
          placeholder="Any notes about this investment..."
          value={newHolding.notes}
          onChange={(e) => setNewHolding({ ...newHolding, notes: e.target.value })}
        />

        <button
          className="btn btn-primary btn-full btn-lg"
          disabled={!newHolding.asset_name || !newHolding.amount_invested || !newHolding.current_value}
          onClick={handleAddHolding}
        >
          💾 Save Holding
        </button>
      </div>

      {/* Garden Disclaimer */}
      <div className="garden-disclaimer">
        📊 Self-tracking tool — not financial advice. Values are self-reported.
      </div>
    </div>
  );
}
