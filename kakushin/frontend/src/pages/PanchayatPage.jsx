/** PanchayatPage — placeholder for Financial Panchayat debate. */

import { useNavigate } from 'react-router-dom';

export default function PanchayatPage() {
  const navigate = useNavigate();

  return (
    <div className="page flex flex-col items-center justify-center" style={{ minHeight: '100vh' }}>
      <div style={{ maxWidth: 480, width: '100%' }}>
        <div className="text-center mb-5">
          <div style={{ fontSize: 64 }}>🗣️</div>
          <h1 className="text-3xl font-bold mt-3">Financial Panchayat</h1>
          <p className="text-secondary mt-2">AI Debate Analysis — Coming in M5</p>
        </div>

        <div className="card-glass mb-4">
          <p className="text-secondary text-center">
            After your Arena round, two AI agents — the Skeptic 🔴 and the Growth Agent 🟢 — will debate your investment decisions in a lively exchange.
          </p>
          <div className="flex gap-4 justify-center mt-4">
            <div className="text-center">
              <div style={{ fontSize: 48 }}>😤</div>
              <div className="text-xs text-coral mt-1">Skeptic</div>
            </div>
            <div className="text-center" style={{ alignSelf: 'center' }}>
              <span className="badge badge-virtual">VS</span>
            </div>
            <div className="text-center">
              <div style={{ fontSize: 48 }}>😊</div>
              <div className="text-xs text-emerald mt-1">Growth</div>
            </div>
          </div>
        </div>

        <button className="btn btn-ghost btn-full" onClick={() => navigate('/garden')}>
          ← Back to Garden
        </button>
      </div>
    </div>
  );
}
