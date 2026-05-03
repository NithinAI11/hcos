// ===== File: hcos-ui/src/components/layout/Sidebar.jsx =====
import React, { useState } from 'react';
import { Box, Typography, Tooltip } from '@mui/material';
import {
  LayoutDashboard, Users, BrainCircuit, Network,
  BookOpen, ShieldCheck, Settings,
  ChevronRight, Cpu, Activity, Microscope, BarChart3, Database
} from 'lucide-react';

// 'simulate' (What-If Simulator) removed completely. 
// Unfinished features properly locked to 'soon: true'.
const NAV_ITEMS =[
  { id: 'workspace',  icon: LayoutDashboard, label: 'Patient Workspace',    badge: null,  active: true,  soon: false },
  { id: 'patients',   icon: Users,           label: 'Patient Registry',      badge: null,  active: false, soon: true },
  { id: 'cognition',  icon: BrainCircuit,    label: 'Clinical Intelligence', badge: null,  active: false, soon: true },
  { id: 'graph',      icon: Network,         label: 'Knowledge Graph',       badge: null,  active: false, soon: true },
  { id: 'analytics',  icon: BarChart3,       label: 'Population Analytics',  badge: null,  active: false, soon: true },
  { id: 'research',   icon: Microscope,      label: 'Research Copilot',      badge: null,  active: false, soon: true },
];

const BOTTOM_ITEMS =[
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
          SYSTEMS NOMINAL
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

        {/* Agent feed mini - Updated with real backend agents */}
        <Box sx={{ mt: 2, mb: 1 }}>
          <Typography sx={{ color: T.textMuted, fontSize: '0.6rem', fontFamily: '"JetBrains Mono", monospace',
            letterSpacing: '0.12em', px: 1, mb: 1 }}>
            ACTIVE AGENTS
          </Typography>
          {[
            { icon: Cpu,          label: 'Orchestrator',    color: T.accent2,   status: 'Awaiting Query...' },
            { icon: BrainCircuit, label: 'Clinical Agent',  color: T.vitaPurple,status: 'Standby' },
            { icon: ShieldCheck,  label: 'Trust Layer',     color: T.success,   status: 'Guardrails Active' },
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