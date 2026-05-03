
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
