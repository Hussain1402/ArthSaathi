/** Coach store — dual-mode AI coaching state. */

import { create } from 'zustand';
import { apiPost } from '../utils/api';

const useCoachStore = create((set, get) => ({
  messages: [],
  isOpen: false,
  isLoading: false,
  currentScreen: 'garden', // 'arena' | 'garden'

  // Arena context (set by ArenaPage when coach is opened)
  arenaContext: null,

  // Garden context (set by GardenPage)
  gardenContext: null,

  open: (screen, context = null) => {
    set({
      isOpen: true,
      currentScreen: screen,
      ...(screen === 'arena' ? { arenaContext: context } : { gardenContext: context }),
    });
  },

  close: () => set({ isOpen: false }),

  setArenaContext: (ctx) => set({ arenaContext: ctx }),
  setGardenContext: (ctx) => set({ gardenContext: ctx }),

  sendMessage: async (query) => {
    const { currentScreen, arenaContext, gardenContext, messages } = get();
    const userId = localStorage.getItem('user_id');

    // Add user message
    const userMsg = { role: 'user', text: query, timestamp: Date.now() };
    set({ messages: [...messages, userMsg], isLoading: true });

    try {
      const payload = {
        user_id: userId,
        screen: currentScreen,
        query,
      };

      // Add screen-specific context
      if (currentScreen === 'arena' && arenaContext) {
        payload.shock_card_id = arenaContext.shockCardId;
        payload.shock_card_title = arenaContext.shockTitle;
        payload.shock_category = arenaContext.shockCategory;
        payload.phase = arenaContext.phase;
        payload.allocation = arenaContext.allocation;
      } else if (currentScreen === 'garden' && gardenContext) {
        payload.portfolio_score = gardenContext.portfolioScore;
        payload.avatar_tier = gardenContext.avatarTier;
        payload.idle_cash_pct = gardenContext.idleCashPct;
      }

      const data = await apiPost('/coach/message', payload);

      const coachMsg = {
        role: 'coach',
        text: data.response,
        mode: data.mode,
        cached: data.cached,
        timestamp: Date.now(),
      };

      set((state) => ({
        messages: [...state.messages, coachMsg],
        isLoading: false,
      }));

      return data;
    } catch (err) {
      const errMsg = {
        role: 'coach',
        text: 'Coach is thinking... try again.',
        error: true,
        timestamp: Date.now(),
      };
      set((state) => ({
        messages: [...state.messages, errMsg],
        isLoading: false,
      }));
    }
  },

  clearMessages: () => set({ messages: [] }),
}));

export default useCoachStore;
