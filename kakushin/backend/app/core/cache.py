"""ArthSaathi Backend — Cache instances."""

from cachetools import TTLCache

# TTS audio blobs — 24h TTL, max 500 entries
tts_cache = TTLCache(maxsize=500, ttl=86400)

# Shock card translations — 24h TTL, max 200 entries
translation_cache = TTLCache(maxsize=200, ttl=86400)

# Coach tips — Arena mode ONLY, 1h TTL, max 1000 entries
# Key: "income_type:shock_category:phase"
# Garden mode is NEVER cached (freeform always hits Claude)
coach_cache = TTLCache(maxsize=1000, ttl=3600)

# Panchayat debate scripts — 6h TTL, max 300 entries
# Key: MD5 hash of sorted round summary JSON
panchayat_cache = TTLCache(maxsize=300, ttl=21600)
