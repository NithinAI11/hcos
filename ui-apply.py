#!/usr/bin/env python3
"""
HCOS UI Deploy Script — v2.0 "Cognitive Nexus"
Can be run from anywhere — it always writes into the correct project folder.
Usage:  python deploy_hcos_ui.py
"""

import os, sys, json

# ── TARGET: your actual project folder ──────────────────────────────
# This path is hardcoded so the script works from anywhere on your machine.
# Change this only if you move the project.
HARDCODED = r"C:\Nithin\AI-Projects\HCOS\hcos-ui"

# If the script is placed INSIDE the project folder, use that location instead.
_script_dir = os.path.dirname(os.path.abspath(__file__))
_is_inside_project = os.path.isfile(os.path.join(_script_dir, "package.json"))

ROOT = _script_dir if _is_inside_project else HARDCODED
SRC  = os.path.join(ROOT, "src")

print(f"\n🎯 Target project: {ROOT}\n")

def write(path, content):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"  ✓  {os.path.relpath(path, ROOT)}")

# ─────────────────────────────────────────────
#  index.html
# ─────────────────────────────────────────────
write(os.path.join(ROOT, "index.html"), r"""<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@300;400;500;600;700&family=Space+Grotesk:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
    <title>HCOS | Cognitive Medical OS</title>
    <style>
      *, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }
      html, body, #root {
        width: 100vw; height: 100vh; overflow: hidden;
        font-family: 'DM Sans', sans-serif;
      }
    </style>
  </head>
  <body>
    <div id="root"></div>
    <script type="module" src="/src/main.jsx"></script>
  </body>
</html>
""")

# ─────────────────────────────────────────────
#  src/theme/tokens.js  — Design tokens & both themes
# ─────────────────────────────────────────────
write(os.path.join(SRC, "theme/tokens.js"), r"""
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
""")

# ─────────────────────────────────────────────
#  src/theme/theme.js  — MUI theme using tokens
# ─────────────────────────────────────────────
write(os.path.join(SRC, "theme/theme.js"), r"""
import { createTheme } from '@mui/material/styles';
import { DARK, LIGHT } from './tokens';

export function buildTheme(mode) {
  const T = mode === 'dark' ? DARK : LIGHT;

  return createTheme({
    palette: {
      mode,
      background: { default: T.bg01, paper: T.bg03 },
      primary:    { main: T.accent2 },
      success:    { main: T.success },
      warning:    { main: T.warning },
      error:      { main: T.danger },
      text: {
        primary:   T.textPrimary,
        secondary: T.textSecondary,
        disabled:  T.textMuted,
      },
      divider: T.border1,
    },
    typography: {
      fontFamily: '"DM Sans", system-ui, sans-serif',
      h1: { fontFamily: '"Space Grotesk", sans-serif', fontWeight: 700, letterSpacing: '-0.03em' },
      h2: { fontFamily: '"Space Grotesk", sans-serif', fontWeight: 600, letterSpacing: '-0.02em' },
      h3: { fontFamily: '"Space Grotesk", sans-serif', fontWeight: 600, letterSpacing: '-0.015em' },
      h4: { fontFamily: '"Space Grotesk", sans-serif', fontWeight: 600 },
      h5: { fontFamily: '"Space Grotesk", sans-serif', fontWeight: 600 },
      h6: { fontFamily: '"Space Grotesk", sans-serif', fontWeight: 600 },
      overline: { fontFamily: '"JetBrains Mono", monospace', fontSize: '0.68rem', letterSpacing: '0.12em' },
      caption:  { fontFamily: '"JetBrains Mono", monospace' },
      body1: { letterSpacing: '-0.01em' },
      body2: { letterSpacing: '-0.01em' },
    },
    shape: { borderRadius: 12 },
    components: {
      MuiCssBaseline: {
        styleOverrides: {
          body: {
            backgroundColor: T.bg01,
            scrollbarWidth: 'thin',
            scrollbarColor: `${T.border2} transparent`,
            '&::-webkit-scrollbar': { width: '5px' },
            '&::-webkit-scrollbar-thumb': { backgroundColor: T.border2, borderRadius: '4px' },
          },
        },
      },
      MuiCard: {
        styleOverrides: {
          root: {
            backgroundImage: 'none',
            backgroundColor: T.bg03,
            border: `1px solid ${T.border1}`,
            boxShadow: 'none',
          },
        },
      },
      MuiButton: {
        styleOverrides: {
          root: { textTransform: 'none', fontWeight: 600, borderRadius: '10px', letterSpacing: '-0.01em' },
          containedPrimary: {
            background: T.gradBrand,
            color: '#fff',
            boxShadow: `0 4px 16px ${T.accentGlow}`,
            '&:hover': { boxShadow: `0 6px 24px ${T.accentGlow}`, opacity: 0.92 },
          },
          outlined: {
            borderColor: T.border2,
            color: T.textPrimary,
            '&:hover': { backgroundColor: T.bg05, borderColor: T.accent2 },
          },
        },
      },
      MuiTextField: {
        styleOverrides: {
          root: {
            '& .MuiOutlinedInput-root': {
              color: T.textPrimary,
              backgroundColor: T.bg02,
              fontFamily: '"DM Sans", sans-serif',
              '& fieldset': { borderColor: T.border1 },
              '&:hover fieldset': { borderColor: T.border2 },
              '&.Mui-focused fieldset': { borderColor: T.accent2, borderWidth: '1.5px' },
            },
          },
        },
      },
      MuiChip: {
        styleOverrides: {
          root: { fontFamily: '"JetBrains Mono", monospace', fontWeight: 500, fontSize: '0.72rem' },
        },
      },
      MuiPaper: {
        styleOverrides: {
          root: {
            backgroundImage: 'none',
            backgroundColor: T.bg03,
            border: `1px solid ${T.border1}`,
          },
        },
      },
      MuiDivider: {
        styleOverrides: { root: { borderColor: T.border1 } },
      },
      MuiTableCell: {
        styleOverrides: {
          root: { borderColor: T.border1, fontFamily: '"DM Sans", sans-serif' },
          head: {
            backgroundColor: T.bg02,
            color: T.textMuted,
            fontFamily: '"JetBrains Mono", monospace',
            fontSize: '0.7rem',
            fontWeight: 500,
            letterSpacing: '0.08em',
          },
        },
      },
      MuiTooltip: {
        styleOverrides: {
          tooltip: {
            backgroundColor: T.bg04,
            border: `1px solid ${T.border2}`,
            color: T.textPrimary,
            fontSize: '0.78rem',
            fontFamily: '"DM Sans", sans-serif',
          },
          arrow: { color: T.bg04 },
        },
      },
    },
  });
}
""")

# ─────────────────────────────────────────────
#  src/context/ThemeContext.jsx
# ─────────────────────────────────────────────
write(os.path.join(SRC, "context/ThemeContext.jsx"), r"""
import React, { createContext, useContext, useState, useMemo } from 'react';
import { ThemeProvider as MuiThemeProvider, CssBaseline } from '@mui/material';
import { buildTheme } from '../theme/theme';

const ThemeCtx = createContext({ mode: 'dark', toggle: () => {} });
export const useThemeMode = () => useContext(ThemeCtx);

export function ThemeProvider({ children }) {
  const [mode, setMode] = useState('dark');
  const toggle = () => setMode(m => m === 'dark' ? 'light' : 'dark');
  const theme = useMemo(() => buildTheme(mode), [mode]);

  return (
    <ThemeCtx.Provider value={{ mode, toggle }}>
      <MuiThemeProvider theme={theme}>
        <CssBaseline />
        {children}
      </MuiThemeProvider>
    </ThemeCtx.Provider>
  );
}
""")

# ─────────────────────────────────────────────
#  src/App.jsx  — Root layout with routing scaffold
# ─────────────────────────────────────────────
write(os.path.join(SRC, "App.jsx"), r"""
import React from 'react';
import { Box } from '@mui/material';
import { ThemeProvider, useThemeMode } from './context/ThemeContext';
import { DARK, LIGHT } from './theme/tokens';
import Sidebar from './components/layout/Sidebar';
import TopBar from './components/layout/TopBar';
import Dashboard from './components/Dashboard';

function AppShell() {
  const { mode } = useThemeMode();
  const T = mode === 'dark' ? DARK : LIGHT;

  return (
    <Box sx={{
      display: 'flex', height: '100vh', width: '100vw',
      overflow: 'hidden', bgcolor: T.bg01,
      fontFamily: '"DM Sans", sans-serif',
    }}>
      <Sidebar T={T} />
      <Box sx={{ display: 'flex', flexDirection: 'column', flex: 1, minWidth: 0 }}>
        <TopBar T={T} />
        <Box sx={{ flex: 1, overflow: 'hidden', display: 'flex' }}>
          <Dashboard T={T} />
        </Box>
      </Box>
    </Box>
  );
}

export default function App() {
  return (
    <ThemeProvider>
      <AppShell />
    </ThemeProvider>
  );
}
""")

# ─────────────────────────────────────────────
#  src/main.jsx
# ─────────────────────────────────────────────
write(os.path.join(SRC, "main.jsx"), r"""
import React from 'react';
import ReactDOM from 'react-dom/client';
import App from './App.jsx';

ReactDOM.createRoot(document.getElementById('root')).render(
  <React.StrictMode>
    <App />
  </React.StrictMode>,
);
""")

# ─────────────────────────────────────────────
#  src/components/layout/Sidebar.jsx
# ─────────────────────────────────────────────
write(os.path.join(SRC, "components/layout/Sidebar.jsx"), r"""
import React, { useState } from 'react';
import { Box, Typography, Tooltip, Badge } from '@mui/material';
import {
  LayoutDashboard, Users, BrainCircuit, Network,
  FlaskConical, BookOpen, ShieldCheck, Settings,
  ChevronRight, Cpu, Activity, Microscope, BarChart3
} from 'lucide-react';

const NAV_ITEMS = [
  { id: 'workspace',  icon: LayoutDashboard, label: 'Patient Workspace',    badge: null,  active: true },
  { id: 'patients',   icon: Users,           label: 'Patient Registry',      badge: '142', active: false },
  { id: 'cognition',  icon: BrainCircuit,    label: 'Clinical Intelligence', badge: null,  active: false },
  { id: 'graph',      icon: Network,         label: 'Knowledge Graph',       badge: null,  active: false, soon: true },
  { id: 'simulate',   icon: FlaskConical,    label: 'What-If Simulator',     badge: null,  active: false, soon: true },
  { id: 'analytics',  icon: BarChart3,       label: 'Population Analytics',  badge: null,  active: false, soon: true },
  { id: 'research',   icon: Microscope,      label: 'Research Copilot',      badge: null,  active: false, soon: true },
];

const BOTTOM_ITEMS = [
  { id: 'knowledge', icon: BookOpen,    label: 'Knowledge Base' },
  { id: 'trust',     icon: ShieldCheck, label: 'Trust & Safety' },
  { id: 'settings',  icon: Settings,    label: 'Settings' },
];

export default function Sidebar({ T }) {
  const [active, setActive] = useState('workspace');

  return (
    <Box sx={{
      width: 240, minWidth: 240,
      bgcolor: T.bg02,
      borderRight: `1px solid ${T.border1}`,
      display: 'flex', flexDirection: 'column',
      position: 'relative', overflow: 'hidden',
    }}>
      {/* Ambient glow */}
      <Box sx={{
        position: 'absolute', top: -60, left: -60,
        width: 200, height: 200, borderRadius: '50%',
        background: T.accentGlow, filter: 'blur(60px)',
        pointerEvents: 'none',
      }} />

      {/* Logo */}
      <Box sx={{
        p: '20px 20px 16px',
        borderBottom: `1px solid ${T.border0}`,
        display: 'flex', alignItems: 'center', gap: 1.5,
      }}>
        <Box sx={{
          width: 32, height: 32, borderRadius: '9px',
          background: T.gradBrand,
          display: 'flex', alignItems: 'center', justifyContent: 'center',
          boxShadow: `0 0 20px ${T.accentGlow}`,
        }}>
          <Activity size={16} color="#fff" />
        </Box>
        <Box>
          <Typography sx={{
            color: T.textPrimary, fontWeight: 700, fontSize: '0.95rem',
            fontFamily: '"Space Grotesk", sans-serif', letterSpacing: '-0.02em',
            lineHeight: 1,
          }}>HCOS</Typography>
          <Typography sx={{
            color: T.textMuted, fontSize: '0.62rem', fontFamily: '"JetBrains Mono", monospace',
            letterSpacing: '0.06em', lineHeight: 1, mt: 0.3
          }}>COGNITIVE OS v2</Typography>
        </Box>
      </Box>

      {/* Status bar */}
      <Box sx={{
        mx: 2, my: 1.5, px: 1.5, py: 1,
        bgcolor: T.successBg, borderRadius: '8px',
        border: `1px solid ${T.success}22`,
        display: 'flex', alignItems: 'center', gap: 1,
      }}>
        <Box sx={{ width: 6, height: 6, borderRadius: '50%', bgcolor: T.success,
          boxShadow: `0 0 6px ${T.success}`, animation: 'pulse 2s infinite',
          '@keyframes pulse': { '0%,100%': { opacity: 1 }, '50%': { opacity: 0.4 } }
        }} />
        <Typography sx={{ color: T.success, fontSize: '0.72rem', fontFamily: '"JetBrains Mono", monospace' }}>
          ALL SYSTEMS NOMINAL
        </Typography>
      </Box>

      {/* Nav */}
      <Box sx={{ flex: 1, overflowY: 'auto', px: 1.5, py: 1 }}>
        <Typography sx={{ color: T.textMuted, fontSize: '0.6rem', fontFamily: '"JetBrains Mono", monospace',
          letterSpacing: '0.12em', px: 1, mb: 1 }}>
          MODULES
        </Typography>
        {NAV_ITEMS.map(item => {
          const Icon = item.icon;
          const isActive = active === item.id;
          return (
            <Tooltip
              key={item.id}
              title={item.soon ? `${item.label} — Coming Soon` : ''}
              placement="right"
              arrow
            >
              <Box
                onClick={() => !item.soon && setActive(item.id)}
                sx={{
                  display: 'flex', alignItems: 'center', gap: 1.5,
                  px: 1.5, py: 1, mb: 0.5, borderRadius: '10px',
                  cursor: item.soon ? 'not-allowed' : 'pointer',
                  opacity: item.soon ? 0.45 : 1,
                  bgcolor: isActive ? T.accentMid : 'transparent',
                  border: isActive ? `1px solid ${T.border2}` : '1px solid transparent',
                  transition: 'all 0.15s ease',
                  '&:hover': !item.soon ? {
                    bgcolor: T.bg05,
                    border: `1px solid ${T.border1}`,
                  } : {},
                }}
              >
                <Icon size={15} color={isActive ? T.accent2 : T.textMuted} />
                <Typography sx={{
                  color: isActive ? T.textPrimary : T.textSecondary,
                  fontSize: '0.83rem', fontWeight: isActive ? 600 : 400,
                  flex: 1, letterSpacing: '-0.01em',
                }}>
                  {item.label}
                </Typography>
                {item.soon && (
                  <Typography sx={{
                    fontSize: '0.56rem', color: T.warning,
                    fontFamily: '"JetBrains Mono", monospace',
                    bgcolor: T.warningBg, px: 0.6, py: 0.2, borderRadius: '4px'
                  }}>SOON</Typography>
                )}
                {item.badge && (
                  <Box sx={{ bgcolor: T.accentMid, borderRadius: '5px', px: 0.8 }}>
                    <Typography sx={{ fontSize: '0.65rem', color: T.accent2, fontFamily: '"JetBrains Mono", monospace' }}>
                      {item.badge}
                    </Typography>
                  </Box>
                )}
                {isActive && !item.soon && <ChevronRight size={12} color={T.accent2} />}
              </Box>
            </Tooltip>
          );
        })}

        {/* Agent feed mini */}
        <Box sx={{ mt: 2, mb: 1 }}>
          <Typography sx={{ color: T.textMuted, fontSize: '0.6rem', fontFamily: '"JetBrains Mono", monospace',
            letterSpacing: '0.12em', px: 1, mb: 1 }}>
            LIVE AGENTS
          </Typography>
          {[
            { icon: Cpu,          label: 'Orchestrator',    color: T.accent2,   status: 'Listening...' },
            { icon: ShieldCheck,  label: 'Trust Layer',     color: T.success,   status: '0 anomalies' },
            { icon: Network,      label: 'Graph Engine',    color: T.vitaAmber, status: '14 new edges' },
          ].map((a, i) => {
            const Icon = a.icon;
            return (
              <Box key={i} sx={{ display: 'flex', alignItems: 'center', gap: 1, px: 1, py: 0.7, mb: 0.3 }}>
                <Icon size={12} color={a.color} />
                <Box sx={{ flex: 1, minWidth: 0 }}>
                  <Typography sx={{ color: T.textSecondary, fontSize: '0.72rem', lineHeight: 1.1 }}>{a.label}</Typography>
                  <Typography sx={{ color: T.textMuted, fontSize: '0.65rem', fontFamily: '"JetBrains Mono", monospace', overflow: 'hidden', textOverflow: 'ellipsis', whiteSpace: 'nowrap' }}>
                    {a.status}
                  </Typography>
                </Box>
                <Box sx={{ width: 5, height: 5, borderRadius: '50%', bgcolor: a.color, flexShrink: 0,
                  boxShadow: `0 0 5px ${a.color}` }} />
              </Box>
            );
          })}
        </Box>
      </Box>

      {/* Bottom items */}
      <Box sx={{ borderTop: `1px solid ${T.border0}`, p: 1.5 }}>
        {BOTTOM_ITEMS.map(item => {
          const Icon = item.icon;
          return (
            <Box key={item.id} sx={{
              display: 'flex', alignItems: 'center', gap: 1.5,
              px: 1.5, py: 0.9, borderRadius: '10px', cursor: 'pointer',
              transition: 'all 0.15s ease',
              '&:hover': { bgcolor: T.bg05 },
            }}>
              <Icon size={14} color={T.textMuted} />
              <Typography sx={{ color: T.textSecondary, fontSize: '0.82rem' }}>{item.label}</Typography>
            </Box>
          );
        })}
        {/* Doctor badge */}
        <Box sx={{
          mt: 1, p: 1.5, bgcolor: T.bg03,
          borderRadius: '10px', border: `1px solid ${T.border1}`,
          display: 'flex', alignItems: 'center', gap: 1.5,
        }}>
          <Box sx={{
            width: 30, height: 30, borderRadius: '8px',
            background: T.gradBrand,
            display: 'flex', alignItems: 'center', justifyContent: 'center',
          }}>
            <Typography sx={{ color: '#fff', fontSize: '0.75rem', fontWeight: 700 }}>DR</Typography>
          </Box>
          <Box>
            <Typography sx={{ color: T.textPrimary, fontSize: '0.78rem', fontWeight: 600 }}>Dr. Resident</Typography>
            <Typography sx={{ color: T.textMuted, fontSize: '0.65rem' }}>Attending Physician</Typography>
          </Box>
        </Box>
      </Box>
    </Box>
  );
}
""")

# ─────────────────────────────────────────────
#  src/components/layout/TopBar.jsx
# ─────────────────────────────────────────────
write(os.path.join(SRC, "components/layout/TopBar.jsx"), r"""
import React, { useState } from 'react';
import { Box, InputBase, Typography, Tooltip, Switch } from '@mui/material';
import { Search, Mic, Moon, Sun, Bell, Zap, Command } from 'lucide-react';
import { useThemeMode } from '../../context/ThemeContext';

export default function TopBar({ T }) {
  const { mode, toggle } = useThemeMode();
  const [voiceActive, setVoiceActive] = useState(false);

  return (
    <Box sx={{
      height: 56, minHeight: 56,
      bgcolor: T.bg02,
      borderBottom: `1px solid ${T.border1}`,
      display: 'flex', alignItems: 'center',
      px: 2.5, gap: 2,
    }}>

      {/* Breadcrumb */}
      <Box sx={{ display: 'flex', alignItems: 'center', gap: 1, mr: 1 }}>
        <Typography sx={{ color: T.textMuted, fontSize: '0.8rem', fontFamily: '"JetBrains Mono", monospace' }}>
          workspace
        </Typography>
        <Typography sx={{ color: T.border2, fontSize: '0.8rem' }}>/</Typography>
        <Typography sx={{ color: T.textPrimary, fontSize: '0.8rem', fontWeight: 600, fontFamily: '"JetBrains Mono", monospace' }}>
          patient-analysis
        </Typography>
      </Box>

      {/* Search bar */}
      <Box sx={{
        flex: 1, maxWidth: 580,
        display: 'flex', alignItems: 'center',
        bgcolor: T.bg03, border: `1px solid ${T.border1}`,
        borderRadius: '10px', px: 1.5, py: 0.5,
        transition: 'all 0.2s ease',
        '&:focus-within': {
          borderColor: T.accent2,
          boxShadow: `0 0 0 3px ${T.accentGlow}`,
        },
      }}>
        <Search size={15} color={T.textMuted} />
        <InputBase
          placeholder='Ask HCOS AI: "Patients with HbA1c > 8 and missed visits this month"'
          sx={{
            ml: 1.5, flex: 1,
            color: T.textPrimary,
            fontSize: '0.83rem',
            fontFamily: '"DM Sans", sans-serif',
            '& input::placeholder': { color: T.textMuted, opacity: 1 },
          }}
        />
        <Box sx={{
          display: 'flex', alignItems: 'center', gap: 0.5,
          bgcolor: T.bg02, border: `1px solid ${T.border1}`,
          borderRadius: '5px', px: 0.7, py: 0.3,
        }}>
          <Command size={11} color={T.textMuted} />
          <Typography sx={{ fontSize: '0.68rem', color: T.textMuted, fontFamily: '"JetBrains Mono", monospace' }}>K</Typography>
        </Box>
      </Box>

      <Box sx={{ flex: 1 }} />

      {/* Voice button */}
      <Tooltip title={voiceActive ? 'Voice Active — Click to Stop' : 'Activate Voice Input'} arrow>
        <Box onClick={() => setVoiceActive(v => !v)} sx={{
          width: 34, height: 34, borderRadius: '10px',
          border: `1px solid ${voiceActive ? T.danger : T.border1}`,
          bgcolor: voiceActive ? T.dangerBg : T.bg03,
          display: 'flex', alignItems: 'center', justifyContent: 'center',
          cursor: 'pointer', transition: 'all 0.2s ease',
          ...(voiceActive ? {
            animation: 'voicePulse 1.5s ease-in-out infinite',
            '@keyframes voicePulse': {
              '0%,100%': { boxShadow: `0 0 0 0 ${T.danger}44` },
              '50%': { boxShadow: `0 0 0 6px transparent` },
            },
          } : {}),
          '&:hover': { bgcolor: T.bg05, borderColor: T.border2 },
        }}>
          <Mic size={15} color={voiceActive ? T.danger : T.textMuted} />
        </Box>
      </Tooltip>

      {/* Notifications */}
      <Tooltip title="3 Clinical Alerts" arrow>
        <Box sx={{
          width: 34, height: 34, borderRadius: '10px',
          border: `1px solid ${T.border1}`, bgcolor: T.bg03,
          display: 'flex', alignItems: 'center', justifyContent: 'center',
          cursor: 'pointer', position: 'relative', transition: 'all 0.2s ease',
          '&:hover': { bgcolor: T.bg05 },
        }}>
          <Bell size={15} color={T.textMuted} />
          <Box sx={{
            position: 'absolute', top: 6, right: 6,
            width: 7, height: 7, borderRadius: '50%',
            bgcolor: T.danger, border: `1.5px solid ${T.bg02}`,
          }} />
        </Box>
      </Tooltip>

      {/* RAG Status */}
      <Box sx={{
        display: 'flex', alignItems: 'center', gap: 0.8,
        bgcolor: T.bg03, border: `1px solid ${T.border1}`,
        borderRadius: '10px', px: 1.5, py: 0.7,
      }}>
        <Zap size={12} color={T.vitaGreen} />
        <Typography sx={{ color: T.textMuted, fontSize: '0.7rem', fontFamily: '"JetBrains Mono", monospace' }}>
          RAG READY
        </Typography>
      </Box>

      {/* Theme switch */}
      <Tooltip title={`Switch to ${mode === 'dark' ? 'Light' : 'Dark'} Mode`} arrow>
        <Box onClick={toggle} sx={{
          display: 'flex', alignItems: 'center', gap: 0.5,
          cursor: 'pointer', opacity: 0.7, transition: 'opacity 0.2s',
          '&:hover': { opacity: 1 },
        }}>
          {mode === 'dark' ? <Moon size={16} color={T.textMuted} /> : <Sun size={16} color={T.textMuted} />}
        </Box>
      </Tooltip>
    </Box>
  );
}
""")

# ─────────────────────────────────────────────
#  src/components/VitalCard.jsx  — Metric strip
# ─────────────────────────────────────────────
write(os.path.join(SRC, "components/VitalCard.jsx"), r"""
import React from 'react';
import { Box, Typography } from '@mui/material';
import { TrendingUp, TrendingDown, Minus } from 'lucide-react';

const trendIcon = (t, color) => {
  if (t === 'up')   return <TrendingUp   size={12} color={color} />;
  if (t === 'down') return <TrendingDown size={12} color={color} />;
  return <Minus size={12} color={color} />;
};

export default function VitalCard({ label, value, unit, trend, trendLabel, color, bg, icon: Icon, T }) {
  return (
    <Box sx={{
      flex: 1, minWidth: 140,
      bgcolor: T.bg03, border: `1px solid ${T.border1}`,
      borderRadius: '12px', p: '14px 16px',
      position: 'relative', overflow: 'hidden',
      transition: 'all 0.2s ease',
      '&:hover': { borderColor: color, boxShadow: `0 0 20px ${color}18` },
    }}>
      {/* Ambient bg glow */}
      <Box sx={{
        position: 'absolute', right: -20, top: -20,
        width: 80, height: 80, borderRadius: '50%',
        background: `${color}18`, filter: 'blur(20px)',
        pointerEvents: 'none',
      }} />

      <Box sx={{ display: 'flex', alignItems: 'flex-start', justifyContent: 'space-between', mb: 1.5 }}>
        <Box sx={{ width: 28, height: 28, borderRadius: '8px', bgcolor: `${color}18`,
          display: 'flex', alignItems: 'center', justifyContent: 'center' }}>
          {Icon && <Icon size={14} color={color} />}
        </Box>
        {trend && (
          <Box sx={{ display: 'flex', alignItems: 'center', gap: 0.3,
            bgcolor: trend === 'up' ? T.dangerBg : T.successBg,
            borderRadius: '5px', px: 0.6, py: 0.2 }}>
            {trendIcon(trend, trend === 'up' ? T.danger : T.success)}
            <Typography sx={{ fontSize: '0.65rem', fontFamily: '"JetBrains Mono", monospace',
              color: trend === 'up' ? T.danger : T.success }}>{trendLabel}</Typography>
          </Box>
        )}
      </Box>

      <Typography sx={{ color, fontSize: '1.55rem', fontFamily: '"Space Grotesk", sans-serif',
        fontWeight: 700, lineHeight: 1 }}>
        {value}
        <Typography component="span" sx={{ color: T.textMuted, fontSize: '0.75rem', ml: 0.5, fontWeight: 400, fontFamily: '"JetBrains Mono", monospace' }}>
          {unit}
        </Typography>
      </Typography>
      <Typography sx={{ color: T.textMuted, fontSize: '0.72rem', mt: 0.5, fontFamily: '"JetBrains Mono", monospace', letterSpacing: '0.04em' }}>
        {label}
      </Typography>
    </Box>
  );
}
""")

# ─────────────────────────────────────────────
#  src/components/DataIngestionPanel.jsx
# ─────────────────────────────────────────────
write(os.path.join(SRC, "components/DataIngestionPanel.jsx"), r"""
import React, { useState } from 'react';
import { Box, Typography, Button, TextField, Chip, Tooltip } from '@mui/material';
import {
  FolderOpen, Wifi, Database, Upload, Link, Cloud, HardDrive,
  FileText, Stethoscope, Activity, Lock, ChevronRight, AlertCircle
} from 'lucide-react';
import { hcosApi } from '../api/hcosClient';

const SOURCE_OPTIONS = [
  {
    id: 'synthea',   label: 'Synthea CSV',    icon: FolderOpen,   active: true,
    desc: 'Local Synthea patient dataset CSVs',   color: '#38BDF8',
  },
  {
    id: 'fhir',      label: 'HL7 / FHIR',     icon: Wifi,         active: false, soon: true,
    desc: 'Live FHIR R4 endpoint stream',          color: '#22C55E',
  },
  {
    id: 'ehr',       label: 'EHR Integration', icon: Database,     active: false, soon: true,
    desc: 'Epic / Cerner direct connector',        color: '#A78BFA',
  },
  {
    id: 'pdf',       label: 'Clinical PDFs',   icon: FileText,     active: false, soon: true,
    desc: 'Discharge summaries, lab reports',      color: '#F59E0B',
  },
  {
    id: 'wearable',  label: 'Wearable Data',   icon: Activity,     active: false, soon: true,
    desc: 'Continuous glucose, vitals telemetry',  color: '#EF4444',
  },
  {
    id: 'dicom',     label: 'DICOM Imaging',   icon: Stethoscope,  active: false, soon: true,
    desc: 'Radiology, pathology image ingestion',  color: '#FF4D6A',
  },
  {
    id: 's3',        label: 'Cloud Storage',   icon: Cloud,        active: false, soon: true,
    desc: 'AWS S3 / GCS bucket integration',       color: '#38BDF8',
  },
  {
    id: 'api',       label: 'REST API Hook',   icon: Link,         active: false, soon: true,
    desc: 'Custom REST data source webhook',       color: '#A78BFA',
  },
];

export default function DataIngestionPanel({ T, onClose }) {
  const [selected, setSelected] = useState('synthea');
  const [path, setPath] = useState('');
  const [ingesting, setIngesting] = useState(false);
  const [done, setDone] = useState(false);

  const src = SOURCE_OPTIONS.find(s => s.id === selected);

  const handleIngest = async () => {
    if (!path) return;
    setIngesting(true);
    try {
      await hcosApi.autoIngestDataset(path);
      setDone(true);
      setTimeout(() => { setDone(false); if (onClose) onClose(); }, 2500);
    } catch(e) {
      console.error(e);
    }
    setIngesting(false);
  };

  return (
    <Box sx={{
      bgcolor: T.bg03, borderRadius: '16px',
      border: `1px solid ${T.border1}`,
      overflow: 'hidden',
    }}>
      {/* Header */}
      <Box sx={{
        px: 3, py: 2.5, borderBottom: `1px solid ${T.border1}`,
        display: 'flex', alignItems: 'center', justifyContent: 'space-between',
        background: `linear-gradient(90deg, ${T.bg03} 0%, ${T.bg04} 100%)`,
      }}>
        <Box>
          <Typography sx={{ color: T.textPrimary, fontFamily: '"Space Grotesk", sans-serif',
            fontWeight: 700, fontSize: '1rem' }}>
            Data Ingestion Hub
          </Typography>
          <Typography sx={{ color: T.textMuted, fontSize: '0.72rem', fontFamily: '"JetBrains Mono", monospace', mt: 0.3 }}>
            SELECT SOURCE → CONFIGURE → INGEST
          </Typography>
        </Box>
        <Box sx={{ display: 'flex', alignItems: 'center', gap: 1 }}>
          <Lock size={13} color={T.success} />
          <Typography sx={{ color: T.success, fontSize: '0.7rem', fontFamily: '"JetBrains Mono", monospace' }}>
            HIPAA COMPLIANT
          </Typography>
        </Box>
      </Box>

      {/* Source grid */}
      <Box sx={{ p: 2.5, display: 'grid', gridTemplateColumns: 'repeat(4, 1fr)', gap: 1.2 }}>
        {SOURCE_OPTIONS.map(src => {
          const Icon = src.icon;
          const isSel = selected === src.id;
          return (
            <Tooltip key={src.id} title={src.soon ? `${src.label} — Coming Soon` : src.desc} arrow>
              <Box
                onClick={() => !src.soon && setSelected(src.id)}
                sx={{
                  p: 1.5, borderRadius: '10px', cursor: src.soon ? 'not-allowed' : 'pointer',
                  border: `1px solid ${isSel ? src.color : T.border1}`,
                  bgcolor: isSel ? `${src.color}12` : T.bg04,
                  opacity: src.soon ? 0.5 : 1,
                  transition: 'all 0.2s ease',
                  '&:hover': !src.soon ? { borderColor: src.color, bgcolor: `${src.color}08` } : {},
                }}
              >
                <Icon size={18} color={isSel ? src.color : T.textMuted} />
                <Typography sx={{ color: isSel ? T.textPrimary : T.textSecondary,
                  fontSize: '0.75rem', fontWeight: 600, mt: 0.8, lineHeight: 1.2 }}>
                  {src.label}
                </Typography>
                {src.soon && (
                  <Typography sx={{ color: T.warning, fontSize: '0.6rem', fontFamily: '"JetBrains Mono", monospace',
                    bgcolor: T.warningBg, px: 0.5, py: 0.1, borderRadius: '4px', display: 'inline-block', mt: 0.3 }}>
                    SOON
                  </Typography>
                )}
              </Box>
            </Tooltip>
          );
        })}
      </Box>

      {/* Config area */}
      {src && !src.soon && (
        <Box sx={{ px: 2.5, pb: 2.5 }}>
          <Box sx={{
            p: 2, borderRadius: '10px', bgcolor: T.bg04,
            border: `1px solid ${T.border1}`, mb: 2,
          }}>
            <Box sx={{ display: 'flex', alignItems: 'center', gap: 1, mb: 1 }}>
              <HardDrive size={14} color={src.color} />
              <Typography sx={{ color: T.textPrimary, fontWeight: 600, fontSize: '0.83rem' }}>
                {src.label} Configuration
              </Typography>
            </Box>
            <Typography sx={{ color: T.textMuted, fontSize: '0.75rem', mb: 1.5 }}>{src.desc}</Typography>
            <TextField
              fullWidth size="small"
              placeholder="e.g. C:\Users\Nithin\Downloads\synthea_csv"
              value={path} onChange={e => setPath(e.target.value)}
              sx={{ mb: 0.5 }}
            />
            <Box sx={{ display: 'flex', alignItems: 'center', gap: 0.5 }}>
              <AlertCircle size={11} color={T.textMuted} />
              <Typography sx={{ color: T.textMuted, fontSize: '0.68rem' }}>
                Requires: patients.csv, conditions.csv, medications.csv, observations.csv
              </Typography>
            </Box>
          </Box>

          <Button
            fullWidth variant="contained"
            disabled={!path || ingesting || done}
            onClick={handleIngest}
            sx={{
              py: 1.2, fontSize: '0.85rem', fontWeight: 700,
              fontFamily: '"Space Grotesk", sans-serif',
              background: done ? T.gradSuccess : T.gradBrand,
            }}
          >
            {done ? '✓ Ingestion Started — Check Terminal'
              : ingesting ? 'Initializing Pipeline...'
              : 'Run Ingestion Pipeline'}
          </Button>
        </Box>
      )}
    </Box>
  );
}
""")

# ─────────────────────────────────────────────
#  src/components/DossierView.jsx  — The main intelligence output
# ─────────────────────────────────────────────
write(os.path.join(SRC, "components/DossierView.jsx"), r"""
import React, { useState } from 'react';
import {
  Box, Typography, Chip, Table, TableBody, TableCell,
  TableHead, TableRow, Divider, Button, TextField, IconButton,
  Collapse, Tooltip, LinearProgress,
} from '@mui/material';
import {
  Sparkles, FileText, AlertTriangle, CheckCircle2, ChevronDown,
  ChevronUp, Send, Brain, GitBranch, Clock, Shield,
  Pill, Heart, Thermometer, Activity, ArrowRight, Eye, Download
} from 'lucide-react';
import VitalCard from './VitalCard';

function SeverityChip({ sev, T }) {
  const map = {
    High:     { bg: T.dangerBg,  color: T.danger,  label: 'HIGH' },
    Medium:   { bg: T.warningBg, color: T.warning, label: 'MED'  },
    Low:      { bg: T.successBg, color: T.success, label: 'LOW'  },
    Critical: { bg: T.dangerBg,  color: T.vitaRed, label: 'CRIT' },
  };
  const c = map[sev] || map.Low;
  return (
    <Box sx={{ display: 'inline-flex', alignItems: 'center', gap: 0.4,
      bgcolor: c.bg, borderRadius: '5px', px: 0.8, py: 0.2 }}>
      <Box sx={{ width: 5, height: 5, borderRadius: '50%', bgcolor: c.color }} />
      <Typography sx={{ fontSize: '0.62rem', color: c.color, fontFamily: '"JetBrains Mono", monospace', fontWeight: 700 }}>
        {c.label}
      </Typography>
    </Box>
  );
}

function FindingRow({ f, T, idx }) {
  const [open, setOpen] = useState(false);
  return (
    <>
      <TableRow
        onClick={() => setOpen(o => !o)}
        sx={{ cursor: 'pointer', '&:hover': { bgcolor: T.bg05 }, transition: 'background 0.15s' }}
      >
        <TableCell sx={{ py: 1.5, width: 28, color: T.textMuted, fontFamily: '"JetBrains Mono", monospace', fontSize: '0.7rem' }}>
          {String(idx+1).padStart(2,'0')}
        </TableCell>
        <TableCell sx={{ py: 1.5 }}>
          <Typography sx={{ color: T.textPrimary, fontSize: '0.85rem', fontWeight: 500 }}>{f.finding}</Typography>
        </TableCell>
        <TableCell sx={{ py: 1.5 }}><SeverityChip sev={f.severity} T={T} /></TableCell>
        <TableCell sx={{ py: 1.5 }}>
          <Typography sx={{ color: T.textSecondary, fontSize: '0.82rem' }}>{f.implication}</Typography>
        </TableCell>
        <TableCell sx={{ py: 1.5, width: 28 }}>
          {open ? <ChevronUp size={14} color={T.textMuted}/> : <ChevronDown size={14} color={T.textMuted}/>}
        </TableCell>
      </TableRow>
      {open && (
        <TableRow>
          <TableCell colSpan={5} sx={{ bgcolor: T.bg02, py: 0, px: 3 }}>
            <Collapse in={open}>
              <Box sx={{ py: 2 }}>
                <Typography sx={{ color: T.textMuted, fontSize: '0.72rem', fontFamily: '"JetBrains Mono", monospace',
                  mb: 1, letterSpacing: '0.08em' }}>REASONING CHAIN</Typography>
                {(f.reasoning || ['Context retrieved from patient records', 'Cross-encoder reranked evidence', 'Clinical pattern matched']).map((step, i) => (
                  <Box key={i} sx={{ display: 'flex', alignItems: 'center', gap: 1, mb: 0.8 }}>
                    <Box sx={{ width: 18, height: 18, borderRadius: '50%', bgcolor: T.accentMid,
                      display: 'flex', alignItems: 'center', justifyContent: 'center', flexShrink: 0 }}>
                      <Typography sx={{ fontSize: '0.6rem', color: T.accent2, fontFamily: '"JetBrains Mono", monospace' }}>{i+1}</Typography>
                    </Box>
                    <Typography sx={{ color: T.textSecondary, fontSize: '0.8rem' }}>{step}</Typography>
                  </Box>
                ))}
                <Box sx={{ mt: 1.5, display: 'flex', gap: 1, flexWrap: 'wrap' }}>
                  {(f.sources || ['patients.csv', 'conditions.csv', 'observations.csv']).map((s, i) => (
                    <Box key={i} sx={{ display: 'flex', alignItems: 'center', gap: 0.5,
                      bgcolor: T.bg03, border: `1px solid ${T.border1}`,
                      borderRadius: '6px', px: 1, py: 0.3 }}>
                      <FileText size={10} color={T.textMuted} />
                      <Typography sx={{ fontSize: '0.68rem', color: T.textSecondary, fontFamily: '"JetBrains Mono", monospace' }}>{s}</Typography>
                    </Box>
                  ))}
                </Box>
              </Box>
            </Collapse>
          </TableCell>
        </TableRow>
      )}
    </>
  );
}

export default function DossierView({ data, patientId, onAsk, T }) {
  const [query, setQuery] = useState('');
  const confidence = Math.round(data.confidence_score * 100);

  const vitals = [
    { label: 'RISK SCORE',   value: confidence, unit: '%',    trend: confidence > 70 ? 'up' : 'down',
      trendLabel: confidence > 70 ? '+12%' : '-5%', color: confidence > 70 ? T.danger : T.success, icon: Activity },
    { label: 'FINDINGS',     value: data.clinical_findings?.length || 0, unit: 'obs', color: T.vitaAmber, icon: Brain },
    { label: 'AI CONFIDENCE', value: confidence, unit: '%',   color: T.accent2, icon: CheckCircle2 },
    { label: 'SOURCES CITED', value: data.sources_count || 12, unit: 'refs', color: T.vitaPurple, icon: Shield },
  ];

  return (
    <Box sx={{ width: '100%' }}>

      {/* Dossier header strip */}
      <Box sx={{
        display: 'flex', alignItems: 'center', justifyContent: 'space-between',
        mb: 3, pb: 2.5, borderBottom: `1px solid ${T.border1}`,
      }}>
        <Box>
          <Box sx={{ display: 'flex', alignItems: 'center', gap: 1.5, mb: 0.5 }}>
            <Box sx={{ width: 32, height: 32, borderRadius: '8px', background: T.gradBrand,
              display: 'flex', alignItems: 'center', justifyContent: 'center' }}>
              <FileText size={16} color="#fff" />
            </Box>
            <Typography sx={{ color: T.textPrimary, fontFamily: '"Space Grotesk", sans-serif',
              fontWeight: 700, fontSize: '1.3rem', letterSpacing: '-0.02em' }}>
              Clinical Intelligence Dossier
            </Typography>
          </Box>
          <Box sx={{ display: 'flex', alignItems: 'center', gap: 1.5, ml: 6 }}>
            <Typography sx={{ color: T.textMuted, fontSize: '0.72rem', fontFamily: '"JetBrains Mono", monospace' }}>
              PID: {patientId}
            </Typography>
            <Box sx={{ width: 3, height: 3, borderRadius: '50%', bgcolor: T.border2 }} />
            <Typography sx={{ color: T.textMuted, fontSize: '0.72rem', fontFamily: '"JetBrains Mono", monospace' }}>
              GENERATED: {new Date().toISOString().slice(0,19).replace('T',' ')}
            </Typography>
            <Box sx={{ width: 3, height: 3, borderRadius: '50%', bgcolor: T.border2 }} />
            <Typography sx={{ color: T.success, fontSize: '0.72rem', fontFamily: '"JetBrains Mono", monospace' }}>
              AI-VERIFIED
            </Typography>
          </Box>
        </Box>
        <Box sx={{ display: 'flex', gap: 1 }}>
          <Tooltip title="Deep Audit Mode — View Source Chunks" arrow>
            <Box sx={{ display: 'flex', alignItems: 'center', gap: 0.8, px: 1.5, py: 0.8,
              bgcolor: T.bg04, border: `1px solid ${T.border1}`, borderRadius: '8px',
              cursor: 'pointer', '&:hover': { borderColor: T.accent2 } }}>
              <Eye size={13} color={T.textMuted} />
              <Typography sx={{ fontSize: '0.73rem', color: T.textSecondary }}>Audit</Typography>
            </Box>
          </Tooltip>
          <Tooltip title="Export Dossier as PDF" arrow>
            <Box sx={{ display: 'flex', alignItems: 'center', gap: 0.8, px: 1.5, py: 0.8,
              bgcolor: T.bg04, border: `1px solid ${T.border1}`, borderRadius: '8px',
              cursor: 'pointer', '&:hover': { borderColor: T.accent2 } }}>
              <Download size={13} color={T.textMuted} />
              <Typography sx={{ fontSize: '0.73rem', color: T.textSecondary }}>Export</Typography>
            </Box>
          </Tooltip>
        </Box>
      </Box>

      {/* Vital metrics strip */}
      <Box sx={{ display: 'flex', gap: 1.5, mb: 3 }}>
        {vitals.map((v, i) => <VitalCard key={i} {...v} T={T} />)}
      </Box>

      {/* Confidence progress bar */}
      <Box sx={{ mb: 3 }}>
        <Box sx={{ display: 'flex', justifyContent: 'space-between', mb: 0.8 }}>
          <Typography sx={{ color: T.textMuted, fontSize: '0.7rem', fontFamily: '"JetBrains Mono", monospace' }}>
            COGNITIVE CERTAINTY INDEX
          </Typography>
          <Typography sx={{ color: T.accent2, fontSize: '0.7rem', fontFamily: '"JetBrains Mono", monospace' }}>
            {confidence}%
          </Typography>
        </Box>
        <LinearProgress
          variant="determinate" value={confidence}
          sx={{
            height: 4, borderRadius: '4px',
            bgcolor: T.bg04,
            '& .MuiLinearProgress-bar': { background: T.gradBrand, borderRadius: '4px' },
          }}
        />
      </Box>

      {/* Executive summary */}
      <Box sx={{
        mb: 3, p: 2.5, borderRadius: '12px',
        bgcolor: T.bg04, border: `1px solid ${T.border1}`,
        borderLeft: `3px solid ${T.accent2}`,
      }}>
        <Typography sx={{ color: T.textMuted, fontSize: '0.68rem', fontFamily: '"JetBrains Mono", monospace',
          letterSpacing: '0.1em', mb: 1.5 }}>EXECUTIVE SUMMARY</Typography>
        <Typography sx={{
          color: T.textPrimary, fontSize: '0.95rem', lineHeight: 1.75,
          fontWeight: 400, letterSpacing: '-0.01em',
        }}>
          {data.executive_summary}
        </Typography>
      </Box>

      {/* Clinical findings table */}
      <Box sx={{ mb: 3 }}>
        <Box sx={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', mb: 1.5 }}>
          <Typography sx={{ color: T.textMuted, fontSize: '0.68rem', fontFamily: '"JetBrains Mono", monospace',
            letterSpacing: '0.1em' }}>
            KEY CLINICAL OBSERVATIONS ({data.clinical_findings?.length || 0})
          </Typography>
          <Typography sx={{ color: T.textMuted, fontSize: '0.68rem', fontFamily: '"JetBrains Mono", monospace' }}>
            CLICK ANY ROW TO EXPAND REASONING
          </Typography>
        </Box>
        <Box sx={{ borderRadius: '12px', border: `1px solid ${T.border1}`, overflow: 'hidden' }}>
          <Table size="small">
            <TableHead>
              <TableRow sx={{ bgcolor: T.bg04 }}>
                <TableCell sx={{ width: 28 }}>#</TableCell>
                <TableCell>Finding</TableCell>
                <TableCell sx={{ width: 80 }}>Severity</TableCell>
                <TableCell>Clinical Implication</TableCell>
                <TableCell sx={{ width: 28 }} />
              </TableRow>
            </TableHead>
            <TableBody>
              {(data.clinical_findings || []).map((f, i) => (
                <FindingRow key={i} f={f} idx={i} T={T} />
              ))}
            </TableBody>
          </Table>
        </Box>
      </Box>

      {/* AI suggestion engine */}
      <Divider sx={{ mb: 3, borderColor: T.border1 }} />
      <Box sx={{
        p: 2.5, borderRadius: '12px',
        bgcolor: T.bg04,
        border: `1px solid ${T.border1}`,
        borderTop: `2px solid ${T.accent2}`,
      }}>
        <Box sx={{ display: 'flex', alignItems: 'center', gap: 1, mb: 2 }}>
          <Box sx={{ width: 28, height: 28, borderRadius: '7px', bgcolor: T.accentMid,
            display: 'flex', alignItems: 'center', justifyContent: 'center' }}>
            <Sparkles size={14} color={T.accent2} />
          </Box>
          <Box>
            <Typography sx={{ color: T.accent2, fontSize: '0.8rem', fontWeight: 700,
              fontFamily: '"Space Grotesk", sans-serif' }}>
              AI Follow-Up Investigations
            </Typography>
            <Typography sx={{ color: T.textMuted, fontSize: '0.68rem' }}>
              Proactively generated by Clinical Agent
            </Typography>
          </Box>
        </Box>
        <Box sx={{ display: 'flex', gap: 1, flexWrap: 'wrap', mb: 2.5 }}>
          {(data.suggested_queries || []).map((q, i) => (
            <Button key={i} variant="outlined" size="small"
              endIcon={<ArrowRight size={12} />}
              onClick={() => onAsk(q)}
              sx={{
                textTransform: 'none', borderColor: T.border2, color: T.textSecondary,
                fontSize: '0.78rem', borderRadius: '8px',
                '&:hover': { color: T.accent2, borderColor: T.accent2, bgcolor: T.accentMid },
              }}>
              {q}
            </Button>
          ))}
        </Box>
        <Box sx={{ display: 'flex', gap: 1 }}>
          <TextField
            fullWidth size="small"
            placeholder="Ask any clinical question about this patient..."
            value={query}
            onChange={e => setQuery(e.target.value)}
            onKeyDown={e => { if (e.key === 'Enter' && query.trim()) { onAsk(query); setQuery(''); } }}
          />
          <IconButton
            onClick={() => { if (query.trim()) { onAsk(query); setQuery(''); } }}
            sx={{
              width: 40, height: 40, borderRadius: '10px',
              background: T.gradBrand, color: '#fff',
              '&:hover': { opacity: 0.88 },
            }}>
            <Send size={16} />
          </IconButton>
        </Box>
      </Box>
    </Box>
  );
}
""")

# ─────────────────────────────────────────────
#  src/components/Dashboard.jsx  — Main workspace
# ─────────────────────────────────────────────
write(os.path.join(SRC, "components/Dashboard.jsx"), r"""
import React, { useState } from 'react';
import {
  Box, Typography, Button, TextField, CircularProgress,
  Modal, Backdrop, Fade, Tabs, Tab,
} from '@mui/material';
import {
  BrainCircuit, Database, Play, ChevronRight,
  FileText, Layers, GitBranch
} from 'lucide-react';
import { hcosApi } from '../api/hcosClient';
import DossierView from './DossierView';
import DataIngestionPanel from './DataIngestionPanel';
import AgentActivityPanel from './AgentActivityPanel';

export default function Dashboard({ T }) {
  const [patientId, setPatientId] = useState('');
  const [insightData, setInsightData] = useState(null);
  const [isAnalyzing, setIsAnalyzing] = useState(false);
  const [ingestOpen, setIngestOpen] = useState(false);
  const [rightTab, setRightTab] = useState(0);

  const handleAnalyze = async (queryOverride = null) => {
    if (!patientId.trim()) return;
    setIsAnalyzing(true);
    try {
      const result = await hcosApi.analyzePatient(patientId, 'clinical_review', queryOverride);
      setInsightData(result);
    } catch (err) {
      console.error(err);
    }
    setIsAnalyzing(false);
  };

  return (
    <Box sx={{ display: 'flex', width: '100%', height: '100%', overflow: 'hidden' }}>

      {/* ── MAIN CANVAS ── */}
      <Box sx={{
        flex: 1, display: 'flex', flexDirection: 'column',
        overflow: 'hidden', minWidth: 0,
      }}>
        {/* Action bar */}
        <Box sx={{
          px: 3, py: 2, bgcolor: T.bg02,
          borderBottom: `1px solid ${T.border1}`,
          display: 'flex', alignItems: 'center', gap: 1.5,
        }}>
          <TextField
            size="small"
            placeholder="Paste Synthea Patient UUID..."
            value={patientId}
            onChange={e => setPatientId(e.target.value)}
            onKeyDown={e => e.key === 'Enter' && handleAnalyze()}
            sx={{ width: 320 }}
            InputProps={{
              startAdornment: (
                <Typography sx={{ color: T.textMuted, fontSize: '0.72rem', mr: 1,
                  fontFamily: '"JetBrains Mono", monospace' }}>PID</Typography>
              ),
            }}
          />

          <Button
            variant="contained"
            disabled={!patientId.trim() || isAnalyzing}
            onClick={() => handleAnalyze()}
            startIcon={isAnalyzing
              ? <CircularProgress size={14} sx={{ color: '#fff' }} />
              : <Play size={14} />
            }
            sx={{ px: 2.5, height: 38, fontSize: '0.83rem' }}
          >
            {isAnalyzing ? 'Analyzing...' : 'Generate Dossier'}
          </Button>

          <Box sx={{ flex: 1 }} />

          <Button
            variant="outlined"
            onClick={() => setIngestOpen(true)}
            startIcon={<Database size={14} />}
            sx={{ height: 38, fontSize: '0.8rem', borderRadius: '10px' }}
          >
            Ingest Dataset
          </Button>

          <Button
            variant="outlined" disabled
            startIcon={<GitBranch size={14} />}
            sx={{ height: 38, fontSize: '0.8rem', borderRadius: '10px', opacity: 0.45 }}
          >
            Graph Mode <Typography component="span" sx={{ ml: 0.5, fontSize: '0.6rem',
              color: T.warning, fontFamily: '"JetBrains Mono", monospace' }}>SOON</Typography>
          </Button>
        </Box>

        {/* Content area */}
        <Box sx={{ flex: 1, overflowY: 'auto', p: 3 }}>
          {!insightData && !isAnalyzing && (
            <Box sx={{ display: 'flex', flexDirection: 'column', alignItems: 'center',
              justifyContent: 'center', height: '100%', gap: 3 }}>
              {/* Animated idle state */}
              <Box sx={{ position: 'relative' }}>
                <Box sx={{
                  width: 100, height: 100, borderRadius: '24px',
                  background: T.gradCard, border: `1px solid ${T.border1}`,
                  display: 'flex', alignItems: 'center', justifyContent: 'center',
                  position: 'relative', overflow: 'hidden',
                }}>
                  <Box sx={{
                    position: 'absolute', inset: 0, borderRadius: '24px',
                    background: `radial-gradient(circle at 50% 50%, ${T.accentGlow} 0%, transparent 70%)`,
                    animation: 'idlePulse 3s ease-in-out infinite',
                    '@keyframes idlePulse': {
                      '0%,100%': { opacity: 0.4 }, '50%': { opacity: 1 },
                    },
                  }} />
                  <BrainCircuit size={42} color={T.accent2} />
                </Box>
                {/* Orbit dots */}
                {[0,1,2].map(i => (
                  <Box key={i} sx={{
                    position: 'absolute', width: 8, height: 8, borderRadius: '50%',
                    bgcolor: [T.accent2, T.success, T.vitaPurple][i],
                    top: '50%', left: '50%',
                    animation: `orbit${i} ${3 + i}s linear infinite`,
                    [`@keyframes orbit${i}`]: {
                      '0%': { transform: `rotate(${i*120}deg) translateX(60px)` },
                      '100%': { transform: `rotate(${i*120 + 360}deg) translateX(60px)` },
                    },
                  }} />
                ))}
              </Box>
              <Box sx={{ textAlign: 'center' }}>
                <Typography sx={{ color: T.textPrimary, fontFamily: '"Space Grotesk", sans-serif',
                  fontWeight: 700, fontSize: '1.1rem', mb: 0.5 }}>
                  Cognitive Layer Ready
                </Typography>
                <Typography sx={{ color: T.textMuted, fontSize: '0.83rem', mb: 2 }}>
                  Enter a Patient UUID to generate an Intelligence Dossier
                </Typography>
                <Box sx={{ display: 'flex', gap: 1, justifyContent: 'center', flexWrap: 'wrap' }}>
                  {[
                    { icon: BrainCircuit, label: 'Hybrid RAG', desc: 'BM25 + Dense Vectors' },
                    { icon: Layers,       label: 'Reranking',  desc: 'Cross-Encoder' },
                    { icon: FileText,     label: 'Dossier',    desc: 'Structured Clinical Report' },
                  ].map((c, i) => {
                    const Icon = c.icon;
                    return (
                      <Box key={i} sx={{
                        px: 2, py: 1.5, borderRadius: '10px',
                        bgcolor: T.bg03, border: `1px solid ${T.border1}`,
                        display: 'flex', alignItems: 'center', gap: 1,
                      }}>
                        <Icon size={14} color={T.accent2} />
                        <Box>
                          <Typography sx={{ color: T.textPrimary, fontSize: '0.78rem', fontWeight: 600 }}>{c.label}</Typography>
                          <Typography sx={{ color: T.textMuted, fontSize: '0.68rem' }}>{c.desc}</Typography>
                        </Box>
                      </Box>
                    );
                  })}
                </Box>
              </Box>
            </Box>
          )}

          {isAnalyzing && (
            <Box sx={{ display: 'flex', flexDirection: 'column', alignItems: 'center',
              justifyContent: 'center', height: '100%', gap: 2 }}>
              <Box sx={{ position: 'relative', width: 60, height: 60 }}>
                <CircularProgress size={60} thickness={2}
                  sx={{ color: T.accent2, position: 'absolute',
                    filter: `drop-shadow(0 0 8px ${T.accent2})` }} />
                <BrainCircuit size={26} color={T.accent2}
                  style={{ position: 'absolute', top: '50%', left: '50%',
                    transform: 'translate(-50%,-50%)' }} />
              </Box>
              <Typography sx={{ color: T.textPrimary, fontFamily: '"Space Grotesk", sans-serif',
                fontWeight: 600, fontSize: '1rem' }}>
                Advanced RAG Pipeline Active
              </Typography>
              {[
                'Hybrid BM25 + Dense Vector Search...',
                'Cross-Encoder Reranking evidence...',
                'Clinical Agent synthesizing dossier...',
                'Trust layer validating output...',
              ].map((step, i) => (
                <Box key={i} sx={{ display: 'flex', alignItems: 'center', gap: 1,
                  animation: `fadeIn 0.4s ease ${i * 0.3}s both`,
                  '@keyframes fadeIn': { from: { opacity: 0, y: 10 }, to: { opacity: 1, y: 0 } },
                }}>
                  <Box sx={{ width: 6, height: 6, borderRadius: '50%', bgcolor: T.accent2,
                    animation: 'blink 1.5s ease-in-out infinite',
                    animationDelay: `${i * 0.3}s`,
                    '@keyframes blink': { '0%,100%': { opacity: 0.3 }, '50%': { opacity: 1 } }
                  }} />
                  <Typography sx={{ color: T.textMuted, fontSize: '0.8rem', fontFamily: '"JetBrains Mono", monospace' }}>
                    {step}
                  </Typography>
                </Box>
              ))}
            </Box>
          )}

          {insightData && !isAnalyzing && (
            <DossierView
              data={insightData}
              patientId={patientId}
              onAsk={q => handleAnalyze(q)}
              T={T}
            />
          )}
        </Box>
      </Box>

      {/* ── RIGHT PANEL: Agent Activity ── */}
      <AgentActivityPanel T={T} rightTab={rightTab} setRightTab={setRightTab} />

      {/* ── INGEST MODAL ── */}
      <Modal open={ingestOpen} onClose={() => setIngestOpen(false)} closeAfterTransition>
        <Fade in={ingestOpen}>
          <Box sx={{
            position: 'absolute', top: '50%', left: '50%',
            transform: 'translate(-50%, -50%)',
            width: { xs: '95vw', sm: 780 }, maxHeight: '90vh', overflowY: 'auto',
            outline: 'none',
          }}>
            <DataIngestionPanel T={T} onClose={() => setIngestOpen(false)} />
          </Box>
        </Fade>
      </Modal>
    </Box>
  );
}
""")

# ─────────────────────────────────────────────
#  src/components/AgentActivityPanel.jsx
# ─────────────────────────────────────────────
write(os.path.join(SRC, "components/AgentActivityPanel.jsx"), r"""
import React, { useEffect, useRef, useState } from 'react';
import { Box, Typography, Tabs, Tab } from '@mui/material';
import {
  Cpu, ShieldCheck, Network, Activity,
  CheckCircle2, AlertCircle, Clock, Zap
} from 'lucide-react';

const EVENTS = [
  { icon: Cpu,         color: '#38BDF8', agent: 'Orchestrator',   msg: 'Routing query to Clinical Agent',   time: '0.12s', type: 'info'    },
  { icon: Zap,         color: '#F59E0B', agent: 'RAG Engine',     msg: 'BM25 search: 48 candidates',        time: '0.34s', type: 'info'    },
  { icon: Zap,         color: '#F59E0B', agent: 'RAG Engine',     msg: 'Dense vector search complete',       time: '0.61s', type: 'info'    },
  { icon: Cpu,         color: '#A78BFA', agent: 'Reranker',       msg: 'Cross-encoder scored 48 → 5',       time: '0.89s', type: 'success' },
  { icon: ShieldCheck, color: '#22C55E', agent: 'Trust Layer',    msg: 'Safety filter applied',             time: '0.91s', type: 'success' },
  { icon: Cpu,         color: '#38BDF8', agent: 'Clinical Agent', msg: 'Generating executive summary',      time: '1.44s', type: 'info'    },
  { icon: CheckCircle2,color: '#22C55E', agent: 'Orchestrator',  msg: 'Dossier compiled, confidence 84%',  time: '2.01s', type: 'success' },
];

function EventItem({ e, idx, T, visible }) {
  const Icon = e.icon;
  const typeColor = e.type === 'success' ? T.success : e.type === 'warn' ? T.warning : T.accent2;
  return (
    <Box sx={{
      display: 'flex', gap: 1.2, mb: 1.5, pl: 1,
      opacity: visible ? 1 : 0, transform: visible ? 'none' : 'translateY(6px)',
      transition: `all 0.3s ease ${idx * 0.1}s`,
    }}>
      <Box sx={{ pt: 0.2 }}><Icon size={12} color={e.color} /></Box>
      <Box sx={{ flex: 1, minWidth: 0 }}>
        <Box sx={{ display: 'flex', alignItems: 'center', gap: 0.8, mb: 0.2 }}>
          <Typography sx={{ color: T.textSecondary, fontSize: '0.72rem', fontWeight: 600 }}>{e.agent}</Typography>
          <Box sx={{ flex: 1, height: '1px', bgcolor: T.border0 }} />
          <Typography sx={{ color: T.textMuted, fontSize: '0.62rem', fontFamily: '"JetBrains Mono", monospace' }}>{e.time}</Typography>
        </Box>
        <Typography sx={{ color: T.textMuted, fontSize: '0.75rem', lineHeight: 1.4 }}>{e.msg}</Typography>
      </Box>
    </Box>
  );
}

export default function AgentActivityPanel({ T, rightTab, setRightTab }) {
  const [visible, setVisible] = useState(false);
  useEffect(() => { setTimeout(() => setVisible(true), 300); }, []);

  return (
    <Box sx={{
      width: 280, minWidth: 280,
      bgcolor: T.bg02,
      borderLeft: `1px solid ${T.border1}`,
      display: 'flex', flexDirection: 'column',
      overflow: 'hidden',
    }}>
      <Box sx={{ borderBottom: `1px solid ${T.border1}` }}>
        <Tabs
          value={rightTab} onChange={(_, v) => setRightTab(v)}
          sx={{
            minHeight: 40, px: 1,
            '& .MuiTab-root': {
              minHeight: 40, fontSize: '0.68rem', color: T.textMuted, py: 0,
              fontFamily: '"JetBrains Mono", monospace', letterSpacing: '0.06em',
              textTransform: 'uppercase',
            },
            '& .Mui-selected': { color: `${T.accent2} !important` },
            '& .MuiTabs-indicator': { backgroundColor: T.accent2, height: '1.5px' },
          }}
        >
          <Tab label="Agent Feed" />
          <Tab label="System" />
        </Tabs>
      </Box>

      <Box sx={{ flex: 1, overflowY: 'auto', p: 2 }}>
        {rightTab === 0 && (
          <>
            {/* Live indicator */}
            <Box sx={{ display: 'flex', alignItems: 'center', gap: 1, mb: 2 }}>
              <Box sx={{ width: 6, height: 6, borderRadius: '50%', bgcolor: T.success,
                animation: 'pulse 2s infinite',
                '@keyframes pulse': { '0%,100%': { opacity: 1 }, '50%': { opacity: 0.3 } } }} />
              <Typography sx={{ color: T.textMuted, fontSize: '0.65rem', fontFamily: '"JetBrains Mono", monospace' }}>
                LAST PIPELINE RUN
              </Typography>
            </Box>
            {EVENTS.map((e, i) => <EventItem key={i} e={e} idx={i} T={T} visible={visible} />)}
          </>
        )}
        {rightTab === 1 && (
          <Box>
            {[
              { label: 'FAISS Index',   value: '14,208 vectors', color: T.accent2, icon: Network },
              { label: 'BM25 Corpus',   value: '3,412 records',  color: T.vitaAmber, icon: Activity },
              { label: 'Model',         value: 'GPT-4o / Claude', color: T.success,  icon: Cpu },
              { label: 'Reranker',      value: 'cross-encoder/ms-marco', color: T.vitaPurple, icon: Zap },
              { label: 'Trust Layer',   value: 'Active',         color: T.success,  icon: ShieldCheck },
              { label: 'Uptime',        value: '99.98%',         color: T.success,  icon: CheckCircle2 },
            ].map((item, i) => {
              const Icon = item.icon;
              return (
                <Box key={i} sx={{
                  display: 'flex', alignItems: 'center', gap: 1.2, mb: 1.5, p: 1.2,
                  bgcolor: T.bg03, borderRadius: '8px', border: `1px solid ${T.border0}`,
                }}>
                  <Icon size={13} color={item.color} />
                  <Box sx={{ flex: 1 }}>
                    <Typography sx={{ color: T.textMuted, fontSize: '0.65rem', fontFamily: '"JetBrains Mono", monospace' }}>
                      {item.label}
                    </Typography>
                    <Typography sx={{ color: T.textSecondary, fontSize: '0.78rem' }}>{item.value}</Typography>
                  </Box>
                  <Box sx={{ width: 6, height: 6, borderRadius: '50%', bgcolor: item.color }} />
                </Box>
              );
            })}

            {/* Future capabilities */}
            <Box sx={{ mt: 2, pt: 1.5, borderTop: `1px solid ${T.border1}` }}>
              <Typography sx={{ color: T.textMuted, fontSize: '0.62rem', fontFamily: '"JetBrains Mono", monospace',
                letterSpacing: '0.1em', mb: 1 }}>ROADMAP FEATURES</Typography>
              {[
                'GraphRAG — Neo4j Integration',
                'FHIR R4 Stream Ingestion',
                'What-If Simulation Engine',
                'Wearable Telemetry',
                'DICOM / Imaging AI',
                'Population-level Risk Heatmap',
              ].map((feat, i) => (
                <Box key={i} sx={{ display: 'flex', alignItems: 'center', gap: 1, mb: 0.8 }}>
                  <Box sx={{ width: 4, height: 4, borderRadius: '50%', bgcolor: T.warning, flexShrink: 0 }} />
                  <Typography sx={{ color: T.textMuted, fontSize: '0.72rem' }}>{feat}</Typography>
                </Box>
              ))}
            </Box>
          </Box>
        )}
      </Box>

      {/* Footer metric */}
      <Box sx={{
        p: 1.5, borderTop: `1px solid ${T.border1}`,
        display: 'flex', alignItems: 'center', gap: 1,
      }}>
        <Clock size={12} color={T.textMuted} />
        <Typography sx={{ color: T.textMuted, fontSize: '0.68rem', fontFamily: '"JetBrains Mono", monospace' }}>
          Avg pipeline: 2.01s
        </Typography>
        <Box sx={{ flex: 1 }} />
        <Typography sx={{ color: T.success, fontSize: '0.68rem', fontFamily: '"JetBrains Mono", monospace' }}>
          HIPAA ✓
        </Typography>
      </Box>
    </Box>
  );
}
""")

# ─────────────────────────────────────────────
#  src/api/hcosClient.js  — unchanged but clean
# ─────────────────────────────────────────────
write(os.path.join(SRC, "api/hcosClient.js"), r"""
const API_BASE = 'http://localhost:8000/api/v1';

export const hcosApi = {
  analyzePatient: async (patientId, taskType = 'clinical_review', customQuery = null) => {
    const response = await fetch(`${API_BASE}/analyze/patient/${patientId}`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ task_type: taskType, custom_query: customQuery }),
    });
    if (!response.ok) throw new Error('Analysis failed');
    return response.json();
  },

  autoIngestDataset: async (folderPath) => {
    const response = await fetch(`${API_BASE}/ingest/dataset/auto`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ folder_path: folderPath }),
    });
    if (!response.ok) throw new Error('Dataset ingestion failed');
    return response.json();
  },

  // FUTURE: uncomment when backend endpoints are ready
  // streamFHIR: async (endpoint) => { ... },
  // getPopulationStats: async () => { ... },
  // runWhatIfSimulation: async (patientId, changes) => { ... },
  // getKnowledgeGraph: async (patientId) => { ... },
};
""")

# ─────────────────────────────────────────────
#  src/index.css  — minimal global resets
# ─────────────────────────────────────────────
write(os.path.join(SRC, "index.css"), r"""
*, *::before, *::after {
  box-sizing: border-box;
}

html, body, #root {
  margin: 0; padding: 0;
  width: 100vw; height: 100vh;
  overflow: hidden;
}

/* Custom scrollbar for all scrollable areas */
* {
  scrollbar-width: thin;
  scrollbar-color: rgba(255,255,255,0.1) transparent;
}
*::-webkit-scrollbar { width: 4px; height: 4px; }
*::-webkit-scrollbar-thumb { background: rgba(255,255,255,0.1); border-radius: 4px; }
*::-webkit-scrollbar-track { background: transparent; }

/* Selection color */
::selection { background: rgba(56,189,248,0.3); }

/* Smooth transitions for theme switching */
*, *::before, *::after {
  transition: background-color 0.2s ease, border-color 0.2s ease, color 0.1s ease;
}
""")

# ─────────────────────────────────────────────
#  vite.config.js
# ─────────────────────────────────────────────
write(os.path.join(ROOT, "vite.config.js"), r"""
import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

export default defineConfig({
  plugins: [react()],
  server: {
    port: 5173,
    host: true,
  },
})
""")

# ─────────────────────────────────────────────
#  Cleanup old files no longer needed
# ─────────────────────────────────────────────
OLD_FILES = [
  os.path.join(SRC, "App.css"),
  os.path.join(SRC, "components/AgentFeed.jsx"),
  os.path.join(SRC, "components/InsightCard.jsx"),
  os.path.join(SRC, "components/PatientSidebar.jsx"),
  os.path.join(SRC, "components/ReasoningStream.jsx"),
  os.path.join(SRC, "components/TopNav.jsx"),
  os.path.join(SRC, "theme/theme.js"),  # will be overwritten
]

removed = []
for f in OLD_FILES:
  if os.path.exists(f) and f not in [os.path.join(SRC, "theme/theme.js")]:
    os.remove(f)
    removed.append(os.path.relpath(f, ROOT))

# ─────────────────────────────────────────────
#  Summary
# ─────────────────────────────────────────────
print("\n" + "═"*55)
print("  HCOS UI v2.0 'Cognitive Nexus' — Deploy Complete")
print("═"*55)
print("\n📁 Files Created/Updated:")
if removed:
  print("\n🗑  Files Removed (superseded):")
  for f in removed: print(f"     {f}")
print("""
╔══════════════════════════════════════════════════╗
║  Design System: Dual-Tone Dark + Light Themes    ║
║  Fonts: Space Grotesk + DM Sans + JetBrains Mono ║
║  Dark: Deep Navy (#07090D) → Sky Cyan (#38BDF8)  ║
║  Light: Slate White (#F7F9FC) → Cobalt (#1D6FE8) ║
╠══════════════════════════════════════════════════╣
║  New Components:                                  ║
║   • Sidebar — live agent feed, nav, status       ║
║   • TopBar — search, voice btn, theme switch     ║
║   • Dashboard — full workspace orchestrator      ║
║   • DossierView — structured clinical report     ║
║   • VitalCard — animated metric cards            ║
║   • DataIngestionPanel — 8-source grid           ║
║   • AgentActivityPanel — live pipeline feed      ║
╠══════════════════════════════════════════════════╣
║  Placeholder features (ready for backend):        ║
║   • GraphRAG / Knowledge Graph view              ║
║   • What-If Simulation Engine                    ║
║   • FHIR R4 Stream Ingestion                     ║
║   • DICOM Imaging, Wearable Telemetry            ║
║   • Population Analytics                         ║
║   • Research Copilot                             ║
║   • Deep Audit Mode (source highlighting)        ║
║   • PDF Export                                   ║
╠══════════════════════════════════════════════════╣
║  Next steps:                                      ║
║   1. cd hcos-ui && npm install                   ║
║   2. npm run dev                                 ║
╚══════════════════════════════════════════════════╝
""")