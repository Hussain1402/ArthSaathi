/** Garden store — real portfolio + Tamagotchi avatar. Separate from Arena store. */

import { create } from 'zustand';
import { apiGet, apiPost, apiPut, apiDelete } from '../utils/api';

const useGardenStore = create((set, get) => ({
  // State
  avatarTier: 3,
  avatarState: 'stable',
  portfolioScore: 50,
  diversificationRatio: 0,
  idleCashPct: 100,
  totalInvested: 0,
  totalCurrentValue: 0,
  streakDays: 0,
  holdings: [],
  holdingsCount: 0,
  loading: false,
  error: null,

  // Previous tier for transition animation
  previousTier: null,

  // Fetch garden state — always fresh from DB, never cached
  fetchGarden: async () => {
    const userId = localStorage.getItem('user_id');
    if (!userId) return;

    set({ loading: true, error: null });
    try {
      const data = await apiGet(`/garden/${userId}`);
      const prevTier = get().avatarTier;
      set({
        avatarTier: data.avatar_tier,
        avatarState: data.avatar_state,
        portfolioScore: data.portfolio_score,
        diversificationRatio: data.diversification_ratio,
        idleCashPct: data.idle_cash_pct,
        totalInvested: data.total_invested,
        totalCurrentValue: data.total_current_value,
        streakDays: data.streak_days,
        holdings: data.holdings,
        holdingsCount: data.holdings_count,
        loading: false,
        previousTier: prevTier !== data.avatar_tier ? prevTier : null,
      });
    } catch (err) {
      set({ loading: false, error: err.message });
    }
  },

  addHolding: async (holding) => {
    const userId = localStorage.getItem('user_id');
    const data = await apiPost('/garden/holding', { user_id: userId, ...holding });
    // Refresh the entire garden state
    await get().fetchGarden();
    return data;
  },

  updateHolding: async (holdingId, updates) => {
    const data = await apiPut(`/garden/holding/${holdingId}`, updates);
    await get().fetchGarden();
    return data;
  },

  deleteHolding: async (holdingId) => {
    const data = await apiDelete(`/garden/holding/${holdingId}`);
    await get().fetchGarden();
    return data;
  },

  clearPreviousTier: () => set({ previousTier: null }),
}));

export default useGardenStore;
