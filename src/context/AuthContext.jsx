import { useEffect, useState, useCallback } from 'react';
import { onAuthStateChanged } from 'firebase/auth';
import { auth } from '../firebase/config';
import { getUserProfile, updateUserTheme, updateUserCorners } from '../firebase/auth';
import { AuthContext } from './authContext';

function normalizeTheme(t) {
  if (t === 'dark') return 'midnight';
  if (t === 'light') return 'dawn';
  if (t === 'aurora' || t === 'midnight' || t === 'dawn' || t === 'forest' || t === 'ember') return t;
  return 'aurora';
}

function normalizeCorners(c) {
  return c === 'rounded' || c === 'square' ? c : 'rounded';
}

const LOCAL_MOCK_USER = {
  uid: 'local-test-user',
  displayName: 'Scholarship Student',
  email: 'student@strata.local',
};

const LOCAL_MOCK_PROFILE = {
  uid: 'local-test-user',
  displayName: 'Scholarship Student',
  email: 'student@strata.local',
  theme: 'aurora',
  corners: 'rounded',
  totalQuizzes: 0,
  totalCorrect: 0,
  totalQuestions: 0,
  longestStreak: 0
};

export function AuthProvider({ children }) {
  const [user, setUser] = useState(LOCAL_MOCK_USER);
  const [profile, setProfile] = useState(LOCAL_MOCK_PROFILE);
  const [loading, setLoading] = useState(false);

  const applyTheme = useCallback((theme) => {
    document.documentElement.setAttribute('data-theme', normalizeTheme(theme));
  }, []);

  const applyCorners = useCallback((corners) => {
    document.documentElement.setAttribute('data-corners', normalizeCorners(corners));
  }, []);

  useEffect(() => {
    applyTheme(profile?.theme || 'aurora');
    applyCorners(profile?.corners || 'rounded');
  }, [profile?.theme, profile?.corners, applyTheme, applyCorners]);

  useEffect(() => {
    try {
      return onAuthStateChanged(auth, async (u) => {
        if (u) {
          setUser(u);
          const p = await getUserProfile(u.uid);
          const normalized = p ? { ...p, theme: normalizeTheme(p.theme), corners: normalizeCorners(p.corners) } : { ...LOCAL_MOCK_PROFILE, displayName: u.displayName || 'Scholarship Student', email: u.email };
          setProfile(normalized);
          applyTheme(normalized?.theme);
          applyCorners(normalized?.corners);
        } else {
          // Keep local mock user active by default so testing is smooth without forced login
          setUser(LOCAL_MOCK_USER);
          setProfile(LOCAL_MOCK_PROFILE);
        }
        setLoading(false);
      });
    } catch {
      setUser(LOCAL_MOCK_USER);
      setProfile(LOCAL_MOCK_PROFILE);
      setLoading(false);
    }
  }, [applyTheme, applyCorners]);

  async function setTheme(theme) {
    const normalized = normalizeTheme(theme);
    setProfile(prev => ({ ...prev, theme: normalized }));
    applyTheme(normalized);
    if (user && user.uid !== 'local-test-user') {
      try { await updateUserTheme(user.uid, normalized); } catch {}
    }
  }

  async function setCorners(corners) {
    const normalized = normalizeCorners(corners);
    setProfile(prev => ({ ...prev, corners: normalized }));
    applyCorners(normalized);
    if (user && user.uid !== 'local-test-user') {
      try { await updateUserCorners(user.uid, normalized); } catch {}
    }
  }

  return (
    <AuthContext.Provider value={{ user, profile, loading, setProfile, setTheme, setCorners }}>
      {children}
    </AuthContext.Provider>
  );
}
