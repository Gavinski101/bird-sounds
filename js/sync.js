// Sign-in (email + password, optional Google) and progress sync with Supabase,
// using its REST API directly (no client library).
// Email + password needs no outgoing email: "Confirm email" is off in the Supabase project,
// because Supabase's built-in mailer only reaches the project owner's own address.
import { SUPABASE_URL, SUPABASE_KEY, GOOGLE_ENABLED } from './config.js';

export const googleEnabled = !!GOOGLE_ENABLED;

const AUTH_KEY = 'bird-sounds-auth';

export const configured = !!(SUPABASE_URL && SUPABASE_KEY);

function loadAuth() {
  try { return JSON.parse(localStorage.getItem(AUTH_KEY)) || null; } catch { return null; }
}

let auth = loadAuth();

function saveAuth(a) {
  auth = a;
  try {
    if (a) localStorage.setItem(AUTH_KEY, JSON.stringify(a));
    else localStorage.removeItem(AUTH_KEY);
  } catch { /* storage blocked */ }
}

export const signedIn = () => !!auth;
export const email = () => auth?.email || '';

async function call(path, { method = 'GET', body, token, headers = {} } = {}) {
  const res = await fetch(`${SUPABASE_URL}${path}`, {
    method,
    headers: {
      apikey: SUPABASE_KEY,
      'Content-Type': 'application/json',
      ...(token ? { Authorization: `Bearer ${token}` } : {}),
      ...headers,
    },
    body: body ? JSON.stringify(body) : undefined,
  });
  const text = await res.text();
  let data = null;
  try { data = text ? JSON.parse(text) : null; } catch { data = text; }
  if (!res.ok) {
    const msg = data?.msg || data?.message || data?.error_description || data?.error || `HTTP ${res.status}`;
    const err = new Error(msg);
    err.status = res.status;
    throw err;
  }
  return data;
}

function keepSession(d) {
  const meta = d.user?.user_metadata || {};
  saveAuth({
    access: d.access_token,
    refresh: d.refresh_token,
    exp: Date.now() + (d.expires_in || 3600) * 1000,
    email: d.user?.email || auth?.email || '',
    uid: d.user?.id || auth?.uid,
    name: meta.full_name || meta.name || auth?.name || '',
    avatar: meta.avatar_url || meta.picture || auth?.avatar || '',
  });
}

// { name, email, avatar } of the signed-in person (name/avatar only for Google sign-in).
export const profile = () => (auth ? { name: auth.name || '', email: auth.email || '', avatar: auth.avatar || '' } : null);

// Sessions saved before name/photo were kept: fetch them once.
export async function refreshProfile() {
  if (!auth || auth.name !== undefined) return;
  const user = await call('/auth/v1/user', { token: await token() });
  const meta = user?.user_metadata || {};
  saveAuth({ ...auth, name: meta.full_name || meta.name || '', avatar: meta.avatar_url || meta.picture || '' });
}

export async function signIn(address, password) {
  const d = await call('/auth/v1/token?grant_type=password', { method: 'POST', body: { email: address, password } });
  keepSession(d);
}

// Returns true when signed in straight away; false if the project still requires email confirmation.
export async function signUp(address, password) {
  const d = await call('/auth/v1/signup', { method: 'POST', body: { email: address, password } });
  if (d?.access_token) {
    keepSession(d);
    return true;
  }
  return false;
}

// Google: send the browser to Supabase, which returns to this page with tokens in the URL hash.
export function googleSignInUrl() {
  const back = location.href.split('#')[0];
  return `${SUPABASE_URL}/auth/v1/authorize?provider=google&redirect_to=${encodeURIComponent(back)}`;
}

// Password reset: Supabase emails a link back to this page, which signs the person in
// for long enough to choose a new password (see takeRedirect and setPassword).
export async function requestReset(address) {
  const back = location.href.split('#')[0];
  await call(`/auth/v1/recover?redirect_to=${encodeURIComponent(back)}`, { method: 'POST', body: { email: address } });
}

// Sign-in code: Supabase emails a one-time code (the Magic Link template shows {{ .Token }}).
// Creates the account if the address has none, so it works for new and existing people alike.
export async function requestCode(address) {
  await call('/auth/v1/otp', { method: 'POST', body: { email: address, create_user: true } });
}

export async function verifyCode(address, code) {
  const d = await call('/auth/v1/verify', { method: 'POST', body: { type: 'email', email: address, token: code } });
  keepSession(d);
}

export async function setPassword(password) {
  await call('/auth/v1/user', { method: 'PUT', token: await token(), body: { password } });
}

// Call once on load. Returns 'google' or 'recovery' when this page load is the return from a
// Google sign-in or a password-reset link, otherwise false. Throws with Supabase's message
// when the link failed (for example an expired reset link).
export async function takeRedirect() {
  const h = new URLSearchParams(location.hash.slice(1));
  if (h.get('error') || h.get('error_description')) {
    history.replaceState(null, '', location.href.split('#')[0]);
    throw new Error((h.get('error_description') || h.get('error')).replace(/\+/g, ' '));
  }
  if (!h.get('access_token')) return false;
  history.replaceState(null, '', location.href.split('#')[0]);
  const access = h.get('access_token');
  const user = await call('/auth/v1/user', { token: access });
  keepSession({
    access_token: access,
    refresh_token: h.get('refresh_token'),
    expires_in: +h.get('expires_in') || 3600,
    user,
  });
  return h.get('type') === 'recovery' ? 'recovery' : 'google';
}

async function token() {
  if (!auth) throw new Error('Not signed in');
  if (Date.now() < auth.exp - 60_000) return auth.access;
  try {
    const d = await call('/auth/v1/token?grant_type=refresh_token', { method: 'POST', body: { refresh_token: auth.refresh } });
    keepSession(d);
    return auth.access;
  } catch (e) {
    if (e.status === 400 || e.status === 401) saveAuth(null); // session revoked or expired
    throw e;
  }
}

// Deletes the account and its saved progress (database function delete_my_account).
export async function deleteAccount() {
  await call('/rest/v1/rpc/delete_my_account', { method: 'POST', token: await token(), body: {} });
  saveAuth(null);
}

// Everyone's flags and star ratings per recording, totalled in the database (rec_scores in
// supabase/3-shared-recording-scores.sql). Only totals, never who voted, so it works signed out too.
export async function recScores() {
  return call('/rest/v1/rpc/rec_scores', { method: 'POST', body: {} });
}

// Shared difficulty totals (supabase/9-shared-bird-difficulty.sql): per bird, how many
// people struggle with it; per pair, how many people mix it up. Totals only.
export async function birdStats() {
  return call('/rest/v1/rpc/bird_stats', { method: 'POST', body: {} });
}

export async function mixStats() {
  return call('/rest/v1/rpc/mix_stats', { method: 'POST', body: {} });
}

// Feedback (supabase/19-feedback.sql): anyone can add, only the owner can read.
export async function sendFeedback(row) {
  let t;
  if (auth) t = await token().catch(() => undefined);
  await call('/rest/v1/feedback', { method: 'POST', token: t, headers: { Prefer: 'return=minimal' }, body: row });
}

export async function feedbackList(limit = 100) {
  return call(`/rest/v1/feedback?select=id,created_at,message,reply_email,details&order=created_at.desc&limit=${limit}`, { token: await token() });
}

export async function signOut() {
  try { await call('/auth/v1/logout', { method: 'POST', token: await token() }); } catch { /* sign out locally anyway */ }
  saveAuth(null);
}

// Returns { data, updated_at } or null if nothing saved yet.
export async function pull() {
  const rows = await call('/rest/v1/progress?select=data,updated_at', { token: await token() });
  return rows && rows.length ? rows[0] : null;
}

export async function push(data) {
  const updated_at = new Date().toISOString();
  await call('/rest/v1/progress?on_conflict=user_id', {
    method: 'POST',
    token: await token(),
    headers: { Prefer: 'resolution=merge-duplicates,return=minimal' },
    body: { user_id: auth.uid, data, updated_at },
  });
  return updated_at;
}
