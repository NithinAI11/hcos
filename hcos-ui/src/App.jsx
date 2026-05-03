// ===== File: hcos-ui/src/App.jsx =====
import React from 'react';
import { Box } from '@mui/material';
import { ThemeProvider, useThemeMode } from './context/ThemeContext';
import { DARK, LIGHT } from './theme/tokens';
import Sidebar from './components/layout/Sidebar';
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
      <Box sx={{ flex: 1, overflow: 'hidden', display: 'flex' }}>
        <Dashboard T={T} />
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