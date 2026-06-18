/** Arena store — simulation game state. Completely separate from Garden store. */

import { create } from 'zustand';
import { apiPost } from '../utils/api';

const useArenaStore = create((set, get) => ({
  // Round state
  roundNumber: 0,
  shockCards: [],
  currentPhase: 0,
  userValue: 25000,
  shashiValue: 25000,
  phases: [],
  isPlaying: false,
  roundComplete: false,
  roundResult: null,

  // Current phase state
  currentShock: null,
  timeRemaining: 60,
  allocation: { growth: 34, rainy_day: 33, safety: 33 },

  // Actions
  startRound: async () => {
    const userId = localStorage.getItem('user_id');
    const data = await apiPost('/arena/start', { user_id: userId });
    set({
      roundNumber: data.round_number,
      shockCards: data.shock_cards,
      currentPhase: 1,
      userValue: data.starting_purse,
      shashiValue: data.starting_purse,
      phases: [],
      isPlaying: true,
      roundComplete: false,
      roundResult: null,
      currentShock: data.shock_cards[0],
      timeRemaining: 60,
      allocation: { growth: 34, rainy_day: 33, safety: 33 },
    });
    return data;
  },

  setAllocation: (bucket, value) => {
    const { allocation } = get();
    const newAlloc = { ...allocation, [bucket]: value };
    // Normalize: adjust others proportionally
    const total = Object.values(newAlloc).reduce((a, b) => a + b, 0);
    if (total !== 100) {
      const others = Object.keys(newAlloc).filter(k => k !== bucket);
      const diff = 100 - value;
      const otherTotal = others.reduce((a, k) => a + newAlloc[k], 0);
      if (otherTotal > 0) {
        others.forEach(k => {
          newAlloc[k] = Math.round((newAlloc[k] / otherTotal) * diff);
        });
      }
    }
    set({ allocation: newAlloc });
  },

  submitPhase: async () => {
    const { currentPhase, shockCards, allocation, userValue, shashiValue, phases } = get();
    const shock = shockCards[currentPhase - 1];

    const data = await apiPost('/arena/phase', {
      shock_card_id: shock.id,
      user_allocation: allocation,
      user_value: userValue,
      shashi_value: shashiValue,
    });

    const phaseResult = {
      phase: currentPhase,
      shock_card_id: shock.id,
      user_allocation: data.user_allocation,
      shashi_allocation: data.shashi_allocation,
      user_value_after: data.user_value,
      shashi_value_after: data.shashi_value,
    };

    const newPhases = [...phases, phaseResult];

    if (currentPhase >= 5) {
      // Round complete
      set({
        userValue: data.user_value,
        shashiValue: data.shashi_value,
        phases: newPhases,
        currentPhase: 5,
        isPlaying: false,
        roundComplete: true,
      });
    } else {
      // Next phase
      const nextPhase = currentPhase + 1;
      set({
        userValue: data.user_value,
        shashiValue: data.shashi_value,
        phases: newPhases,
        currentPhase: nextPhase,
        currentShock: shockCards[nextPhase - 1],
        timeRemaining: 60,
        allocation: { growth: 34, rainy_day: 33, safety: 33 },
      });
    }

    return data;
  },

  endRound: async () => {
    const { roundNumber, phases, userValue, shashiValue } = get();
    const userId = localStorage.getItem('user_id');

    const data = await apiPost('/arena/end', {
      user_id: userId,
      round_number: roundNumber,
      phases,
      final_user_value: userValue,
      final_shashi_value: shashiValue,
    });

    set({ roundResult: data });
    return data;
  },

  setTimeRemaining: (time) => set({ timeRemaining: time }),

  resetArena: () => set({
    roundNumber: 0,
    shockCards: [],
    currentPhase: 0,
    userValue: 25000,
    shashiValue: 25000,
    phases: [],
    isPlaying: false,
    roundComplete: false,
    roundResult: null,
    currentShock: null,
    timeRemaining: 60,
    allocation: { growth: 34, rainy_day: 33, safety: 33 },
  }),
}));

export default useArenaStore;
