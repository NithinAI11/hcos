
// HCOS Design Tokens — Dual-Tone Dark & Light Themes

export const DARK = {
  // ── Canvas Layers ──
  bg00: '#07090D',        // void — deepest background
  bg01: '#0C1117',        // base canvas
  bg02: '#111820',        // panel / sidebar
  bg03: '#161F2C',        // card surface
  bg04: '#1C2737',        // elevated card
  bg05: '#223042',        // hover / active surface

  // ── Borders ──
  border0: 'rgba(255,255,255,0.04)',
  border1: 'rgba(255,255,255,0.07)',
  border2: 'rgba(255,255,255,0.12)',
  borderFocus: 'rgba(56,189,248,0.5)',

  // ── Text ──
  textPrimary:   '#E8EEF5',
  textSecondary: '#8FA3B8',
  textMuted:     '#4B6278',
  textAccent:    '#38BDF8',

  // ── Brand Accents (dual-tone: blue → cyan) ──
  accent1: '#1D6FE8',    // deep blue
  accent2: '#38BDF8',    // sky cyan
  accentGlow: 'rgba(56,189,248,0.18)',
  accentMid:  'rgba(29,111,232,0.25)',

  // ── Semantic ──
  success: '#22C55E',
  successBg: 'rgba(34,197,94,0.1)',
  warning: '#F59E0B',
  warningBg: 'rgba(245,158,11,0.1)',
  danger:  '#EF4444',
  dangerBg:'rgba(239,68,68,0.1)',
  info:    '#A78BFA',
  infoBg:  'rgba(167,139,250,0.1)',

  // ── Vitals / specialty ──
  vitaRed:    '#FF4D6A',
  vitaAmber:  '#FFAA00',
  vitaGreen:  '#00E5A0',
  vitaBlue:   '#38BDF8',
  vitaPurple: '#A78BFA',

  // ── Gradients ──
  gradBrand: 'linear-gradient(135deg, #1D6FE8 0%, #38BDF8 100%)',
  gradCard:  'linear-gradient(145deg, #161F2C 0%, #111820 100%)',
  gradGlass: 'linear-gradient(135deg, rgba(22,31,44,0.8) 0%, rgba(17,24,32,0.9) 100%)',
  gradDanger:'linear-gradient(135deg, #7F1D1D, #EF4444)',
  gradSuccess:'linear-gradient(135deg, #064E3B, #22C55E)',
};

export const LIGHT = {
  // ── Canvas Layers ──
  bg00: '#F0F4FA',
  bg01: '#F7F9FC',
  bg02: '#FFFFFF',
  bg03: '#FFFFFF',
  bg04: '#F0F4FA',
  bg05: '#E5EBF5',

  // ── Borders ──
  border0: 'rgba(0,0,0,0.04)',
  border1: 'rgba(0,0,0,0.08)',
  border2: 'rgba(0,0,0,0.14)',
  borderFocus: 'rgba(29,111,232,0.4)',

  // ── Text ──
  textPrimary:   '#0F1923',
  textSecondary: '#4A5A6B',
  textMuted:     '#8FA3B8',
  textAccent:    '#1D6FE8',

  // ── Brand Accents (dual-tone: navy → cobalt) ──
  accent1: '#1251CC',
  accent2: '#1D6FE8',
  accentGlow: 'rgba(29,111,232,0.12)',
  accentMid:  'rgba(18,81,204,0.15)',

  // ── Semantic ──
  success: '#16A34A',
  successBg: 'rgba(22,163,74,0.08)',
  warning: '#D97706',
  warningBg: 'rgba(217,119,6,0.08)',
  danger:  '#DC2626',
  dangerBg:'rgba(220,38,38,0.08)',
  info:    '#7C3AED',
  infoBg:  'rgba(124,58,237,0.08)',

  // ── Vitals / specialty ──
  vitaRed:    '#E11D48',
  vitaAmber:  '#D97706',
  vitaGreen:  '#059669',
  vitaBlue:   '#1D6FE8',
  vitaPurple: '#7C3AED',

  // ── Gradients ──
  gradBrand: 'linear-gradient(135deg, #1251CC 0%, #1D6FE8 100%)',
  gradCard:  'linear-gradient(145deg, #FFFFFF 0%, #F7F9FC 100%)',
  gradGlass: 'linear-gradient(135deg, rgba(255,255,255,0.9) 0%, rgba(247,249,252,0.95) 100%)',
  gradDanger:'linear-gradient(135deg, #FEE2E2, #DC2626)',
  gradSuccess:'linear-gradient(135deg, #DCFCE7, #16A34A)',
};
