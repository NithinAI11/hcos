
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
