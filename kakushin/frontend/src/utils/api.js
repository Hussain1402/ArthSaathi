/** API utility — centralized fetch wrapper. */

const API_BASE = import.meta.env.VITE_API_URL || 'http://localhost:8000';

/**
 * Makes an API request with standard error handling.
 * All responses are expected to follow { data: ... } or { error: { code, message } } format.
 */
export async function api(path, options = {}) {
  const url = `${API_BASE}/api${path}`;

  const config = {
    headers: {
      'Content-Type': 'application/json',
      ...options.headers,
    },
    ...options,
  };

  // Add auth token if available
  const token = localStorage.getItem('auth_token');
  if (token) {
    config.headers['Authorization'] = `Bearer ${token}`;
  }

  try {
    const res = await fetch(url, config);
    const json = await res.json();

    if (!res.ok) {
      throw new Error(json?.error?.message || json?.detail || `HTTP ${res.status}`);
    }

    return json.data || json;
  } catch (err) {
    console.error(`[API] ${options.method || 'GET'} ${path} failed:`, err.message);
    throw err;
  }
}

/** Shorthand methods */
export const apiGet = (path) => api(path);
export const apiPost = (path, body) => api(path, { method: 'POST', body: JSON.stringify(body) });
export const apiPut = (path, body) => api(path, { method: 'PUT', body: JSON.stringify(body) });
export const apiDelete = (path) => api(path, { method: 'DELETE' });
