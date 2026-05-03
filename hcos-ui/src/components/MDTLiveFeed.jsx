// ===== File: hcos-ui/src/components/MDTLiveFeed.jsx =====
import React, { useEffect, useState, useRef } from 'react';
import { Box, Typography } from '@mui/material';
import { Activity, Stethoscope, Heart, Pill, ShieldCheck } from 'lucide-react';

const agentIcons = {
    "Orchestrator": { icon: Activity, color: '#A78BFA' },
    "Dr. Osler": { icon: Stethoscope, color: '#38BDF8' },
    "Dr. Heart": { icon: Heart, color: '#EF4444' },
    "PharmD": { icon: Pill, color: '#F59E0B' },
    "CMO": { icon: ShieldCheck, color: '#22C55E' }
};

export default function MDTLiveFeed({ patientId, isAnalyzing, T }) {
    const [messages, setMessages] = useState([]);
    const ws = useRef(null);
    const endRef = useRef(null);

    // Watch isAnalyzing to trigger the WebSocket
    useEffect(() => {
        if (isAnalyzing && patientId) {
            setMessages([]); // Clear previous run
            
            ws.current = new WebSocket(`ws://localhost:8000/api/v1/ws/mdt/${patientId}`);
            
            ws.current.onmessage = (event) => {
                const data = JSON.parse(event.data);
                setMessages(prev => [...prev, data]);
            };
        }

        // Cleanup WebSocket when analysis finishes or component unmounts
        return () => {
            if (ws.current) {
                ws.current.close();
            }
        };
    }, [isAnalyzing, patientId]);

    // Auto-scroll to bottom
    useEffect(() => {
        endRef.current?.scrollIntoView({ behavior: "smooth" });
    }, [messages]);

    return (
        <Box sx={{ flex: 1, display: 'flex', flexDirection: 'column', p: 2, overflowY: 'auto' }}>
            <Typography sx={{ color: T.textMuted, fontSize: '0.65rem', letterSpacing: '0.1em', mb: 2 }}>
                LIVE MDT SWARM THOUGHTS
            </Typography>
            
            {messages.length === 0 && !isAnalyzing && (
                <Typography sx={{ color: T.textMuted, fontSize: '0.75rem', fontStyle: 'italic' }}>
                    Waiting for case generation...
                </Typography>
            )}
            
            {messages.map((m, i) => {
                const Agent = agentIcons[m.agent] || agentIcons["Orchestrator"];
                const Icon = Agent.icon;
                return (
                    <Box key={i} sx={{ display: 'flex', gap: 1.5, mb: 2, animation: 'fadeIn 0.3s ease-out' }}>
                        <Box sx={{ mt: 0.5 }}><Icon size={14} color={Agent.color} /></Box>
                        <Box sx={{ bgcolor: T.bg03, p: 1.5, borderRadius: '8px', border: `1px solid ${T.border1}`, flex: 1 }}>
                            <Typography sx={{ color: Agent.color, fontSize: '0.7rem', fontWeight: 700, mb: 0.5 }}>
                                {m.agent}
                            </Typography>
                            <Typography sx={{ color: T.textSecondary, fontSize: '0.8rem', lineHeight: 1.4 }}>
                                {m.msg}
                            </Typography>
                        </Box>
                    </Box>
                )
            })}
            <div ref={endRef} />
        </Box>
    );
}