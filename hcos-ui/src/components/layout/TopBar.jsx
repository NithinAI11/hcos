// ===== File: hcos-ui/src/components/layout/TopBar.jsx =====
import React, { useState, useRef, useEffect } from 'react';
import { Box, InputBase, Typography, Tooltip, Popover, Button } from '@mui/material';
import { Search, Mic, Moon, Sun, Bell, Command, Radio } from 'lucide-react';
import { useThemeMode } from '../../context/ThemeContext';
import { hcosApi } from '../../api/hcosClient';

export default function TopBar({ T, onVoiceSubmit }) {
  const { mode, toggle } = useThemeMode();
  
  const[voiceActive, setVoiceActive] = useState(false);
  const [transcript, setTranscript] = useState("");
  const[nerHtml, setNerHtml] = useState("");
  const anchorRef = useRef(null);
  const recognitionRef = useRef(null);

  // Initialize Web Speech API
  useEffect(() => {
    const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
    if (SpeechRecognition) {
      recognitionRef.current = new SpeechRecognition();
      recognitionRef.current.continuous = true;
      recognitionRef.current.interimResults = true;

      recognitionRef.current.onresult = async (event) => {
        let currentTranscript = '';
        for (let i = event.resultIndex; i < event.results.length; i++) {
          currentTranscript += event.results[i][0].transcript;
        }
        setTranscript(currentTranscript);
        // Live NER Backend Call
        const nerRes = await hcosApi.processVoiceNER(currentTranscript);
        setNerHtml(nerRes.html);
      };
    }
  },[]);

  const toggleVoice = () => {
    if (voiceActive) {
      recognitionRef.current?.stop();
      setVoiceActive(false);
    } else {
      setTranscript("");
      setNerHtml("");
      recognitionRef.current?.start();
      setVoiceActive(true);
    }
  };

  const handleVoiceSubmit = () => {
    toggleVoice();
    if (onVoiceSubmit && transcript) onVoiceSubmit(transcript);
  };

  return (
    <Box sx={{ height: 56, minHeight: 56, bgcolor: T.bg02, borderBottom: `1px solid ${T.border1}`, display: 'flex', alignItems: 'center', px: 2.5, gap: 2 }}>
      <Box sx={{ flex: 1, maxWidth: 580, display: 'flex', alignItems: 'center', bgcolor: T.bg03, border: `1px solid ${T.border1}`, borderRadius: '10px', px: 1.5, py: 0.5 }}>
        <Search size={15} color={T.textMuted} />
        <InputBase placeholder='Ask HCOS AI...' sx={{ ml: 1.5, flex: 1, color: T.textPrimary, fontSize: '0.83rem' }} />
      </Box>

      <Box sx={{ flex: 1 }} />

      {/* Ambient Voice Mic */}
      <Tooltip title={voiceActive ? 'Listening...' : 'Ambient Voice Copilot'} arrow>
        <Box ref={anchorRef} onClick={toggleVoice} sx={{
          width: 34, height: 34, borderRadius: '10px', border: `1px solid ${voiceActive ? T.danger : T.border1}`,
          bgcolor: voiceActive ? T.dangerBg : T.bg03, display: 'flex', alignItems: 'center', justifyContent: 'center',
          cursor: 'pointer', transition: 'all 0.2s ease',
          ...(voiceActive && { animation: 'pulse 1.5s infinite', '@keyframes pulse': { '0%,100%': { boxShadow: `0 0 0 0 ${T.danger}44` }, '50%': { boxShadow: `0 0 0 6px transparent` } } })
        }}>
          <Mic size={15} color={voiceActive ? T.danger : T.textMuted} />
        </Box>
      </Tooltip>

      {/* Live Voice Popover */}
      <Popover
        open={voiceActive} anchorEl={anchorRef.current}
        anchorOrigin={{ vertical: 'bottom', horizontal: 'center' }}
        transformOrigin={{ vertical: 'top', horizontal: 'center' }}
        sx={{ mt: 2, '& .MuiPopover-paper': { bgcolor: T.bg02, border: `1px solid ${T.border1}`, borderRadius: '16px', width: 350, p: 2, boxShadow: `0 10px 40px rgba(0,0,0,0.5)` } }}
      >
        <Box sx={{ display: 'flex', alignItems: 'center', gap: 1, mb: 1 }}>
            <Radio size={14} color={T.danger} style={{ animation: 'pulse 1s infinite' }} />
            <Typography sx={{ color: T.textPrimary, fontSize: '0.8rem', fontWeight: 600 }}>Ambient Copilot Active</Typography>
        </Box>
        <Typography sx={{ color: T.textMuted, fontSize: '0.65rem', mb: 2 }}>Speak naturally. Auto-routing to MDT Swarm.</Typography>
        
        <Box sx={{ minHeight: 60, bgcolor: T.bg01, p: 2, borderRadius: '8px', border: `1px solid ${T.border0}`, mb: 2 }}>
            {nerHtml ? <div dangerouslySetInnerHTML={{ __html: nerHtml }} style={{ color: T.textSecondary, fontSize: '0.85rem' }} /> 
                     : <Typography sx={{ color: T.textMuted, fontSize: '0.85rem', fontStyle: 'italic' }}>Listening for symptoms and meds...</Typography>}
        </Box>
        <Button fullWidth variant="contained" onClick={handleVoiceSubmit} sx={{ background: T.gradBrand, fontSize: '0.75rem' }}>Send to MDT</Button>
      </Popover>

      <Tooltip title="Toggle Theme" arrow>
        <Box onClick={toggle} sx={{ cursor: 'pointer' }}>
          {mode === 'dark' ? <Moon size={16} color={T.textMuted} /> : <Sun size={16} color={T.textMuted} />}
        </Box>
      </Tooltip>
    </Box>
  );
}