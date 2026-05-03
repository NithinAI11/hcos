// ===== File: hcos-ui/src/components/Dashboard.jsx =====
import React, { useState } from 'react';
import { 
  Box, Typography, Button, CircularProgress, Modal, 
  Fade, Tabs, Tab 
} from '@mui/material';
import { 
  Database, Play, LayoutPanelLeft, FileText, Archive, 
  BrainCircuit, Layers, Users, Server, Cpu, Zap, 
  Network, ShieldCheck, Activity
} from 'lucide-react';
import { motion } from 'framer-motion';

import { hcosApi } from '../api/hcosClient';
import TopBar from './layout/TopBar';
import DossierView from './DossierView';
import DataIngestionPanel from './DataIngestionPanel';
import PatientProfile from './PatientProfile';
import PatientDirectoryModal from './PatientDirectoryModal';
import WhatIfSimulator from './WhatIfSimulator';
import MDTLiveFeed from './MDTLiveFeed';

// Splash Screen Logo
function MedicalTechLogoAnimated({ T }) {
  return (
    <Box sx={{ position: 'relative', width: 140, height: 140, mb: 3, display: 'flex', alignItems: 'center', justifyContent: 'center' }}>
      <motion.svg viewBox="0 0 100 100" style={{ position: 'absolute', inset: 0, filter: `drop-shadow(0 0 8px ${T.accentGlow})` }}
        animate={{ rotate: 360 }} transition={{ repeat: Infinity, duration: 30, ease: "linear" }}>
        <circle cx="50" cy="50" r="48" stroke={T.accentMid} strokeWidth="0.5" fill="none" strokeDasharray="2 4" />
        <circle cx="50" cy="50" r="42" stroke={T.accent2} strokeWidth="1" fill="none" strokeDasharray="15 10 5 10" opacity="0.6" />
      </motion.svg>
      <motion.svg viewBox="0 0 100 100" style={{ position: 'absolute', inset: 0 }}
        animate={{ rotate: -360 }} transition={{ repeat: Infinity, duration: 40, ease: "linear" }}>
        <circle cx="50" cy="50" r="36" stroke={T.success} strokeWidth="0.5" fill="none" strokeDasharray="4 12" opacity="0.8" />
      </motion.svg>
      <motion.svg viewBox="0 0 100 100" style={{ position: 'absolute', inset: 0, zIndex: 2 }}
        animate={{ scale:[0.98, 1.04, 0.98], opacity:[0.8, 1, 0.8] }}
        transition={{ repeat: Infinity, duration: 2.5, ease: "easeInOut" }}>
        <path d="M40,22 h20 v18 h18 v20 h-18 v18 h-20 v-18 h-18 v-20 h18 z" 
              fill={`${T.accent2}15`} stroke={T.accent2} strokeWidth="1.5" />
      </motion.svg>
      <Box sx={{ position: 'relative', zIndex: 4, mt: 0.5 }}>
        <BrainCircuit size={28} color={T.textPrimary} />
      </Box>
    </Box>
  );
}

// Inline System Specs Component for the Right Sidebar
function SystemSpecsPanel({ T }) {
  return (
    <Box sx={{ p: 2 }}>
      {[
        { label: 'Primary DB',    value: 'SQLite / Asyncpg', color: T.accent2, icon: Database },
        { label: 'Vector Store',  value: 'Qdrant Enterprise',color: T.vitaAmber, icon: Server }, // <-- FIXED HERE
        { label: 'Inference',     value: 'LangGraph Swarm',  color: T.success,  icon: Cpu },
        { label: 'Embeddings',    value: 'all-MiniLM-L6',    color: T.vitaPurple, icon: Zap },
        { label: 'Reranker',      value: 'ms-marco-L6',      color: T.vitaPurple, icon: Network },
        { label: 'Guardrails',    value: 'HCOS Trust Layer', color: T.success,  icon: ShieldCheck },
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
          </Box>
        );
      })}
    </Box>
  );
}

export default function Dashboard({ T }) {
  const[patientId, setPatientId] = useState('');
  const [patientData, setPatientData] = useState(null);
  
  const [activeFeed, setActiveFeed] = useState([]); 
  const [historyLogs, setHistoryLogs] = useState([]); 
  
  const [isAnalyzing, setIsAnalyzing] = useState(false);
  const[ingestOpen, setIngestOpen] = useState(false);
  const[directoryOpen, setDirectoryOpen] = useState(false);
  
  const [mainTab, setMainTab] = useState(0);
  const [rightTab, setRightTab] = useState(0);

  const loadWorkspace = async (pid) => {
    if (!pid.trim()) return;
    if (patientData && patientData.patient_id !== pid) {
      setActiveFeed([]);
      setHistoryLogs([]);
      setPatientData(null);
    }
    try {
      const [pData, pHistory] = await Promise.all([
        hcosApi.getPatientData(pid),
        hcosApi.getPatientHistory(pid)
      ]);
      setPatientData(pData);
      
      if (pHistory && pHistory.length > 0) {
        setHistoryLogs(pHistory.map(log => ({
          query: log.raw_input || 'System Baseline Review',
          data: JSON.parse(log.generated_output),
          timestamp: log.created_at
        })));
      } else {
        setHistoryLogs([]);
      }
      setActiveFeed([]); 
      setMainTab(0);
    } catch(e) {
      console.error(e);
      setPatientData(null);
    }
  };

  const handleAnalyze = async (queryOverride = null) => {
    if (!patientId.trim() || isAnalyzing) return;
    if (!patientData) await loadWorkspace(patientId);
    
    setMainTab(1); // Dossier tab
    setRightTab(0); // MDT Swarm tab
    setIsAnalyzing(true);
    
    try {
      const query = queryOverride || "Perform deep clinical assessment and trajectory mapping.";
      const historyContext = activeFeed.map(item =>[
        { role: 'user', content: item.query },
        { role: 'assistant', content: item.data.executive_summary }
      ]).flat();

      const result = await hcosApi.analyzePatient(patientId, 'clinical_review', query, historyContext);
      
      setActiveFeed(prev => [...prev, { query, data: result }]);
      setHistoryLogs(prev => [...prev, { query, data: result, timestamp: new Date().toISOString() }]);
    } catch (err) {
      console.error(err);
    }
    setIsAnalyzing(false);
  };

  return (
    <Box sx={{ display: 'flex', flexDirection: 'column', width: '100%', height: '100%', overflow: 'hidden', bgcolor: T.bg01 }}>
      
      {/* 1. TOP BAR INTEGRATION */}
      <TopBar T={T} onVoiceSubmit={(text) => {
          if (!patientId) {
             alert("Please mount a patient from the Registry first.");
          } else {
             handleAnalyze(text);
          }
      }} />

      <Box sx={{ display: 'flex', flex: 1, overflow: 'hidden' }}>
        
        {/* 2. MAIN WORKSPACE */}
        <Box sx={{ flex: 1, display: 'flex', flexDirection: 'column', overflow: 'hidden', position: 'relative' }}>
          
          <Box sx={{ position: 'absolute', inset: 0, opacity: 0.03, pointerEvents: 'none', backgroundImage: `radial-gradient(${T.textAccent} 1px, transparent 1px)`, backgroundSize: '40px 40px' }} />

          {/* Sub-Action Bar */}
          <Box sx={{ px: 4, py: 2, bgcolor: T.bg02, borderBottom: `1px solid ${T.border1}`, display: 'flex', alignItems: 'center', gap: 2, zIndex: 10 }}>
            <Box 
              onClick={() => setDirectoryOpen(true)}
              sx={{ 
                display: 'flex', alignItems: 'center', bgcolor: T.bg03, border: `1px solid ${T.border1}`, 
                borderRadius: '8px', px: 2, py: 1.2, width: 380, cursor: 'pointer', transition: '0.2s', 
                '&:hover': { borderColor: T.accent2, bgcolor: T.bg04, boxShadow: `0 0 0 3px ${T.accentGlow}` } 
              }}
            >
              <Users size={16} color={T.accent2} style={{ marginRight: 12 }} />
              <Typography sx={{ flex: 1, color: patientId ? T.textPrimary : T.textMuted, fontSize: '0.85rem', fontWeight: patientId ? 700 : 400 }}>
                {patientId ? `Mounted ID: ${patientId.slice(0, 15)}...` : "Browse Patient Registry..."}
              </Typography>
            </Box>

            <Button variant="contained" disabled={!patientData || isAnalyzing} onClick={() => handleAnalyze()} startIcon={isAnalyzing ? <CircularProgress size={14} sx={{ color: '#fff' }} /> : <Play size={14} />}>
              Generate Full Dossier
            </Button>
            <Box sx={{ flex: 1 }} />
            <Button variant="outlined" onClick={() => setIngestOpen(true)} startIcon={<Database size={14} />}>Ingestion Hub</Button>
          </Box>

          {patientData && (
            <Box sx={{ px: 4, pt: 1, borderBottom: `1px solid ${T.border1}`, bgcolor: T.bg02, zIndex: 10 }}>
              <Tabs value={mainTab} onChange={(_, v) => setMainTab(v)} sx={{ minHeight: 45 }}>
                <Tab icon={<LayoutPanelLeft size={18} />} iconPosition="start" label="VIRTUAL_CHART" />
                <Tab icon={<FileText size={18} />} iconPosition="start" label="ACTIVE_DOSSIER" />
                <Tab icon={<Archive size={18} />} iconPosition="start" label={`CLINICAL_ARCHIVE (${historyLogs.length})`} />
              </Tabs>
            </Box>
          )}

          <Box sx={{ flex: 1, overflowY: 'auto', p: 4, zIndex: 1, position: 'relative' }}>
            
            {!patientData && !isAnalyzing && (
              <Box sx={{ display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', height: '100%' }}>
                 <MedicalTechLogoAnimated T={T} />
                 <Typography variant="h4" sx={{ color: T.textPrimary, mb: 1, fontWeight: 700, fontFamily: '"Space Grotesk", sans-serif' }}>HCOS Cognitive Nexus</Typography>
                 <Typography sx={{ color: T.textMuted, mb: 4, fontFamily: '"JetBrains Mono", monospace', letterSpacing: '0.2em' }}>PHASE 4.0 - LANGGRAPH MDT ACTIVE</Typography>
                 <Box sx={{ display: 'flex', gap: 2 }}>
                    {[ {icon: BrainCircuit, label: 'MDT Swarm'}, {icon: Layers, label: 'GraphRAG'}, {icon: Activity, label: 'What-If Engine'} ].map((item, idx) => (
                      <Box key={idx} sx={{ px: 2, py: 1, bgcolor: T.bg03, border: `1px solid ${T.border1}`, borderRadius: '10px', display: 'flex', alignItems: 'center', gap: 1 }}>
                         <item.icon size={14} color={T.accent2} />
                         <Typography sx={{ color: T.textPrimary, fontSize: '0.75rem', fontWeight: 600 }}>{item.label}</Typography>
                      </Box>
                    ))}
                 </Box>
                 
                 <Button 
                   variant="contained" size="large"
                   onClick={() => setDirectoryOpen(true)}
                   sx={{ mt: 5, borderRadius: '20px', px: 4, py: 1.5, background: T.gradBrand, boxShadow: `0 8px 30px ${T.accentGlow}` }}
                   startIcon={<Users />}
                 >
                   Open Patient Registry
                 </Button>
              </Box>
            )}

            {patientData && mainTab === 0 && <PatientProfile data={patientData} T={T} />}

            {patientData && mainTab === 1 && (
              <Box sx={{ maxWidth: 1100, margin: '0 auto', width: '100%' }}>
                
                {activeFeed.length > 0 && (
                  <WhatIfSimulator patientId={patientId} T={T} />
                )}

                {activeFeed.length === 0 && !isAnalyzing && (
                  <Box sx={{ textAlign: 'center', mt: 10, p: 8, bgcolor: T.bg02, borderRadius: '20px', border: `1px dashed ${T.border2}` }}>
                    <Typography sx={{ color: T.textMuted, fontFamily: '"JetBrains Mono", monospace' }}>No active analysis. Use Voice Copilot to begin.</Typography>
                  </Box>
                )}

                {activeFeed.map((item, idx) => (
                  <DossierView key={`active-${idx}`} data={item.data} query={item.query} isCollapsed={false} onAsk={q => handleAnalyze(q)} T={T} />
                ))}

                {isAnalyzing && (
                  <Box sx={{ display: 'flex', alignItems: 'center', justifyContent: 'center', p: 6, bgcolor: T.bg03, borderRadius: '20px', border: `1px solid ${T.border1}`, boxShadow: `0 0 30px ${T.accentGlow}` }}>
                    <CircularProgress size={24} sx={{ color: T.accent2, mr: 2 }} />
                    <Typography sx={{ color: T.textPrimary, fontWeight: 600 }}>LangGraph MDT Swarm is deliberating...</Typography>
                  </Box>
                )}
              </Box>
            )}

            {patientData && mainTab === 2 && (
              <Box sx={{ maxWidth: 1100, margin: '0 auto', width: '100%' }}>
                <Typography sx={{ color: T.textMuted, fontSize: '0.7rem', mb: 3, fontFamily: '"JetBrains Mono", monospace' }}>HISTORICAL_CHART_ENTRIES</Typography>
                {historyLogs.length === 0 ? (
                  <Typography sx={{ color: T.textMuted, textAlign: 'center', mt: 10 }}>Archive empty.</Typography>
                ) : (
                  historyLogs.map((item, idx) => (
                    <DossierView key={`history-${idx}`} data={item.data} query={item.query} isCollapsed={true} T={T} />
                  )).reverse()
                )}
              </Box>
            )}
          </Box>
        </Box>

        {/* 3. RIGHT SIDEBAR */}
        <Box sx={{
          width: 300, minWidth: 300, bgcolor: T.bg02, borderLeft: `1px solid ${T.border1}`,
          display: 'flex', flexDirection: 'column', overflow: 'hidden'
        }}>
          <Box sx={{ borderBottom: `1px solid ${T.border1}` }}>
            <Tabs value={rightTab} onChange={(_, v) => setRightTab(v)}
              sx={{ minHeight: 40, px: 1, '& .MuiTab-root': { minHeight: 40, fontSize: '0.68rem', color: T.textMuted, py: 0, fontFamily: '"JetBrains Mono", monospace', textTransform: 'uppercase' }, '& .Mui-selected': { color: `${T.accent2} !important` }, '& .MuiTabs-indicator': { backgroundColor: T.accent2, height: '1.5px' } }}>
              <Tab label="MDT Swarm" />
              <Tab label="System" />
            </Tabs>
          </Box>

          <Box sx={{ flex: 1, overflowY: 'auto' }}>
            {rightTab === 0 && <MDTLiveFeed patientId={patientId} isAnalyzing={isAnalyzing} T={T} />}
            {rightTab === 1 && <SystemSpecsPanel T={T} />}
          </Box>
        </Box>

      </Box>

      {/* Modals */}
      <Modal open={ingestOpen} onClose={() => setIngestOpen(false)} closeAfterTransition>
        <Fade in={ingestOpen}>
          <Box sx={{ position: 'absolute', top: '50%', left: '50%', transform: 'translate(-50%, -50%)', width: 800, outline: 'none' }}>
            <DataIngestionPanel T={T} onClose={() => setIngestOpen(false)} />
          </Box>
        </Fade>
      </Modal>

      <PatientDirectoryModal 
        open={directoryOpen} 
        onClose={() => setDirectoryOpen(false)} 
        onSelectPatient={(pid) => {
            setPatientId(pid);
            setDirectoryOpen(false);
            loadWorkspace(pid);
        }}
        T={T} 
      />
    </Box>
  );
}