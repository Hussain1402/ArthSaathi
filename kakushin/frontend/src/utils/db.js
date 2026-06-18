/** Dexie.js IndexedDB schema for offline support. */

import Dexie from 'dexie';

const db = new Dexie('ArthSaathi');

db.version(2).stores({
  gardenState:     '&userId, avatarTier, portfolioScore, updatedAt',
  gardenPortfolio: '++id, userId, category, isActive',
  shockCards:      '++id, category, severity',
  personaProfile:  '&userId, incomeType, language',
  arenaResults:    '++id, userId, playedAt, synced',
  ttsBlobs:        '&localeKey, cachedAt',
});

export default db;
