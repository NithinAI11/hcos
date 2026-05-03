// ===== File: hcos-ui/src/components/WhatIfSimulator.jsx =====
import React, { useState } from 'react';
import { Box, Typography, Slider, Button, Paper } from '@mui/material'; // Fixed import source!
import { LineChart, Line, XAxis, YAxis, Tooltip, ResponsiveContainer, CartesianGrid } from 'recharts';
import { hcosApi } from '../api/hcosClient';

export default function WhatIfSimulator({ patientId, T }) {
    const[target, setTarget] = useState(6.5);
    const [data, setData] = useState(null);
    const [loading, setLoading] = useState(false);

    const handleSimulate = async () => {
        setLoading(true);
        try {
            const res = await hcosApi.runSimulation(patientId, 'a1c', target);
            // Merge data for Recharts
            const chartData = res.current.map((c, i) => ({
                name: c.month,
                Current: c.val,
                Simulated: res.simulated[i].val
            }));
            setData({ chartData, insight: res.insight });
        } catch (error) {
            console.error("Simulation error:", error);
        }
        setLoading(false);
    };

    return (
        <Box sx={{ p: 3, bgcolor: T.bg02, borderRadius: '16px', border: `1px solid ${T.border1}`, mb: 3 }}>
            <Typography sx={{ color: T.textPrimary, fontWeight: 700, mb: 1 }}>What-If Scenario Simulator</Typography>
            <Typography sx={{ color: T.textMuted, fontSize: '0.8rem', mb: 3 }}>Target A1C (%)</Typography>
            
            <Box sx={{ display: 'flex', alignItems: 'center', gap: 3, mb: 3 }}>
                <Slider 
                    value={target} onChange={(e, v) => setTarget(v)} 
                    min={5.0} max={10.0} step={0.1} valueLabelDisplay="auto"
                    sx={{ color: T.accent2, flex: 1 }}
                />
                <Button variant="contained" onClick={handleSimulate} disabled={loading} sx={{ bgcolor: T.accent2, color: '#fff' }}>
                    {loading ? 'Simulating...' : 'Run Simulation'}
                </Button>
            </Box>

            {data && (
                <Box sx={{ height: 250, mt: 4, animation: 'fadeIn 0.5s ease-out' }}>
                    <Typography sx={{ color: T.success, fontSize: '0.85rem', mb: 2, p: 1.5, bgcolor: T.successBg, borderRadius: '8px' }}>
                        {data.insight}
                    </Typography>
                    <ResponsiveContainer width="100%" height="100%">
                        <LineChart data={data.chartData}>
                            <CartesianGrid strokeDasharray="3 3" stroke={T.border1} />
                            <XAxis dataKey="name" stroke={T.textMuted} fontSize={12} />
                            <YAxis domain={['dataMin - 1', 'dataMax + 1']} stroke={T.textMuted} fontSize={12} />
                            <Tooltip contentStyle={{ backgroundColor: T.bg03, borderColor: T.border1, borderRadius: 8 }} />
                            <Line type="monotone" dataKey="Current" stroke={T.danger} strokeWidth={2} dot={{ r: 4 }} />
                            <Line type="monotone" dataKey="Simulated" stroke={T.success} strokeWidth={2} dot={{ r: 4 }} strokeDasharray="5 5" />
                        </LineChart>
                    </ResponsiveContainer>
                </Box>
            )}
        </Box>
    );
}