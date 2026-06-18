/** User store — auth, persona profile, onboarding status. */

import { create } from 'zustand';
import { apiGet, apiPost } from '../utils/api';

const useUserStore = create((set, get) => ({
  // Auth state
  userId: localStorage.getItem('user_id') || null,
  token: localStorage.getItem('auth_token') || null,
  isAuthenticated: !!localStorage.getItem('auth_token'),

  // Persona profile
  persona: null,
  hasCompletedOnboarding: false,

  // Actions
  setAuth: (userId, token) => {
    localStorage.setItem('user_id', userId);
    localStorage.setItem('auth_token', token);
    set({ userId, token, isAuthenticated: true });
  },

  logout: () => {
    localStorage.removeItem('user_id');
    localStorage.removeItem('auth_token');
    set({ userId: null, token: null, isAuthenticated: false, persona: null, hasCompletedOnboarding: false });
  },

  // For hackathon demo — quick login without OTP
  demoLogin: (userId) => {
    const demoToken = 'demo-token-' + userId;
    localStorage.setItem('user_id', userId);
    localStorage.setItem('auth_token', demoToken);
    set({ userId, token: demoToken, isAuthenticated: true });
  },

  fetchPersona: async () => {
    const { userId } = get();
    if (!userId) return;
    try {
      const data = await apiGet(`/persona/${userId}`);
      set({ persona: data, hasCompletedOnboarding: true });
    } catch (err) {
      // 404 = not onboarded yet
      if (err.message.includes('404')) {
        set({ hasCompletedOnboarding: false });
      }
    }
  },

  savePersona: async (quizData) => {
    const { userId } = get();
    const payload = { user_id: userId, ...quizData };
    const data = await apiPost('/onboarding/persona', payload);
    set({ persona: data, hasCompletedOnboarding: true });
    return data;
  },
}));

export default useUserStore;
