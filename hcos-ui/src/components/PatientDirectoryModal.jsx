// ===== File: hcos-ui/src/components/PatientDirectoryModal.jsx =====
import React, { useState, useEffect, useMemo } from 'react';
import { Box, Typography, Modal, Fade, InputBase, Table, TableBody, TableCell, TableHead, TableRow, Chip, CircularProgress, IconButton } from '@mui/material';
import { Search, X, Users, Activity, Filter, Hash } from 'lucide-react';
import { hcosApi } from '../api/hcosClient';

export default function PatientDirectoryModal({ open, onClose, onSelectPatient, T }) {
    const [patients, setPatients] = useState([]);
    const [loading, setLoading] = useState(false);
    const [searchQuery, setSearchQuery] = useState("");
    const [activeCategory, setActiveCategory] = useState("All Patients");

    useEffect(() => {
        if (open) fetchPatients(searchQuery);
    }, [open, searchQuery]);

    const fetchPatients = async (query) => {
        setLoading(true);
        try {
            const data = await hcosApi.getPatients(query);
            setPatients(data);
        } catch (e) {
            console.error(e);
        }
        setLoading(false);
    };

    // Auto-Group Categorization Engine based on the data available
    const categories = useMemo(() => {
        const counts = { 'All Patients': patients.length };
        patients.forEach(p => {
            const c = p.primary_condition;
            if (c && c !== 'None Recorded') {
                counts[c] = (counts[c] || 0) + 1;
            }
        });
        
        return Object.entries(counts)
            .sort((a, b) => b[1] - a[1]) // Sort by frequency
            .map(([name, count]) => ({ name, count }));
    }, [patients]);

    // Apply Active Group Filter
    const filteredPatients = useMemo(() => {
        if (activeCategory === "All Patients") return patients;
        return patients.filter(p => p.primary_condition === activeCategory);
    },[patients, activeCategory]);

    return (
        <Modal open={open} onClose={onClose} closeAfterTransition>
            <Fade in={open}>
                <Box sx={{
                    position: 'absolute', top: '5vh', left: '5vw', right: '5vw', bottom: '5vh',
                    bgcolor: T.bg01, borderRadius: '24px', border: `1px solid ${T.border1}`,
                    boxShadow: `0 30px 80px rgba(0,0,0,0.6)`, overflow: 'hidden', 
                    display: 'flex', flexDirection: 'column', outline: 'none'
                }}>
                    
                    {/* Header */}
                    <Box sx={{ 
                        px: 4, py: 3, borderBottom: `1px solid ${T.border1}`, bgcolor: T.bg02,
                        display: 'flex', alignItems: 'center', justifyContent: 'space-between', flexShrink: 0 
                    }}>
                        <Box sx={{ display: 'flex', alignItems: 'center', gap: 2 }}>
                            <Box sx={{ width: 42, height: 42, borderRadius: '12px', background: T.gradBrand, display: 'flex', alignItems: 'center', justifyContent: 'center', boxShadow: `0 0 20px ${T.accentGlow}` }}>
                                <Users size={20} color="#fff" />
                            </Box>
                            <Box>
                                <Typography sx={{ color: T.textPrimary, fontSize: '1.4rem', fontWeight: 800, fontFamily: '"Space Grotesk", sans-serif', letterSpacing: '-0.02em', lineHeight: 1.1 }}>
                                    Enterprise Patient Registry
                                </Typography>
                                <Typography sx={{ color: T.textMuted, fontSize: '0.72rem', fontFamily: '"JetBrains Mono", monospace', mt: 0.5 }}>
                                    {patients.length} RECORDS ACCESSIBLE
                                </Typography>
                            </Box>
                        </Box>
                        <IconButton onClick={onClose} sx={{ color: T.textMuted, '&:hover': { color: T.danger, bgcolor: T.dangerBg } }}>
                            <X size={22} />
                        </IconButton>
                    </Box>

                    {/* Body */}
                    <Box sx={{ display: 'flex', flex: 1, minHeight: 0 }}>
                        
                        {/* Intelligent Sidebar Grouping */}
                        <Box sx={{ 
                            width: 280, borderRight: `1px solid ${T.border1}`, bgcolor: T.bg02, 
                            display: 'flex', flexDirection: 'column', p: 2, overflowY: 'auto' 
                        }}>
                            <Typography sx={{ color: T.textSecondary, fontSize: '0.65rem', fontWeight: 800, letterSpacing: '0.12em', mb: 2, px: 1, display: 'flex', alignItems: 'center', gap: 1 }}>
                                <Filter size={12} /> DYNAMIC CATEGORIZATION
                            </Typography>
                            
                            {categories.map((cat, idx) => {
                                const isActive = activeCategory === cat.name;
                                return (
                                    <Box 
                                        key={idx} onClick={() => setActiveCategory(cat.name)}
                                        sx={{ 
                                            display: 'flex', alignItems: 'center', justifyContent: 'space-between',
                                            px: 2, py: 1.5, mb: 0.5, borderRadius: '10px', cursor: 'pointer',
                                            bgcolor: isActive ? T.accentMid : 'transparent',
                                            border: `1px solid ${isActive ? T.accent2 : 'transparent'}`,
                                            transition: 'all 0.2s', '&:hover': { bgcolor: isActive ? T.accentMid : T.bg04 }
                                        }}
                                    >
                                        <Typography sx={{ color: isActive ? T.accent2 : T.textSecondary, fontSize: '0.8rem', fontWeight: isActive ? 700 : 500, whiteSpace: 'nowrap', overflow: 'hidden', textOverflow: 'ellipsis', pr: 1 }}>
                                            {cat.name}
                                        </Typography>
                                        <Chip label={cat.count} size="small" sx={{ height: 20, fontSize: '0.65rem', fontFamily: '"JetBrains Mono", monospace', bgcolor: isActive ? T.accent2 : T.bg04, color: isActive ? '#fff' : T.textMuted }} />
                                    </Box>
                                );
                            })}
                        </Box>

                        {/* Data Grid Area */}
                        <Box sx={{ flex: 1, display: 'flex', flexDirection: 'column', p: 3, bgcolor: T.bg01 }}>
                            
                            {/* Search Bar */}
                            <Box sx={{ display: 'flex', alignItems: 'center', bgcolor: T.bg03, border: `1px solid ${T.border1}`, borderRadius: '12px', px: 2, py: 1.5, mb: 3, boxShadow: `0 4px 20px rgba(0,0,0,0.05)`, transition: '0.2s', '&:focus-within': { borderColor: T.accent2, boxShadow: `0 0 0 3px ${T.accentGlow}` } }}>
                                <Search size={18} color={T.accent2} />
                                <InputBase 
                                    placeholder="Search by Patient Name, Diagnosis, or UUID..." 
                                    value={searchQuery} onChange={(e) => setSearchQuery(e.target.value)}
                                    sx={{ flex: 1, ml: 2, color: T.textPrimary, fontSize: '0.95rem', fontFamily: '"DM Sans", sans-serif' }} 
                                />
                                {loading && <CircularProgress size={16} sx={{ color: T.accent2 }} />}
                            </Box>

                            {/* Table */}
                            <Box sx={{ flex: 1, borderRadius: '16px', border: `1px solid ${T.border1}`, bgcolor: T.bg03, overflow: 'hidden', display: 'flex', flexDirection: 'column' }}>
                                <Box sx={{ overflow: 'auto', flex: 1 }}>
                                    <Table stickyHeader>
                                        <TableHead>
                                            <TableRow>
                                                <TableCell sx={{ bgcolor: T.bg02, color: T.textMuted, fontSize: '0.7rem', fontWeight: 700, letterSpacing: '0.05em' }}>PATIENT_NAME</TableCell>
                                                <TableCell sx={{ bgcolor: T.bg02, color: T.textMuted, fontSize: '0.7rem', fontWeight: 700, letterSpacing: '0.05em' }}>AGE</TableCell>
                                                <TableCell sx={{ bgcolor: T.bg02, color: T.textMuted, fontSize: '0.7rem', fontWeight: 700, letterSpacing: '0.05em' }}>GENDER</TableCell>
                                                <TableCell sx={{ bgcolor: T.bg02, color: T.textMuted, fontSize: '0.7rem', fontWeight: 700, letterSpacing: '0.05em' }}>PRIMARY_CONDITION</TableCell>
                                                <TableCell sx={{ bgcolor: T.bg02, color: T.textMuted, fontSize: '0.7rem', fontWeight: 700, letterSpacing: '0.05em' }}>UUID / REF</TableCell>
                                            </TableRow>
                                        </TableHead>
                                        <TableBody>
                                            {filteredPatients.length === 0 ? (
                                                <TableRow>
                                                    <TableCell colSpan={5} sx={{ textAlign: 'center', py: 8 }}>
                                                        <Activity size={40} color={T.border2} style={{ marginBottom: 10 }} />
                                                        <Typography sx={{ color: T.textMuted }}>No patients found for your query.</Typography>
                                                    </TableCell>
                                                </TableRow>
                                            ) : (
                                                filteredPatients.map((p) => (
                                                    <TableRow 
                                                        key={p.patient_id} hover 
                                                        onClick={() => onSelectPatient(p.patient_id)}
                                                        sx={{ cursor: 'pointer', '&:hover': { bgcolor: T.bg04, '& td': { color: T.accent2 } }, transition: '0.2s' }}
                                                    >
                                                        <TableCell sx={{ color: T.textPrimary, fontWeight: 700 }}>{p.name}</TableCell>
                                                        <TableCell sx={{ color: T.textSecondary }}>{p.age}</TableCell>
                                                        <TableCell sx={{ color: T.textSecondary }}>{p.gender}</TableCell>
                                                        <TableCell>
                                                            <Chip label={p.primary_condition} size="small" sx={{ bgcolor: T.bg02, color: T.textSecondary, border: `1px solid ${T.border1}`, fontFamily: '"JetBrains Mono", monospace', fontSize: '0.65rem' }} />
                                                        </TableCell>
                                                        <TableCell sx={{ color: T.textMuted, fontFamily: '"JetBrains Mono", monospace', fontSize: '0.7rem' }}>
                                                            <Box sx={{ display: 'flex', alignItems: 'center', gap: 1 }}>
                                                                <Hash size={10} />
                                                                {p.patient_id.slice(0, 13)}...
                                                            </Box>
                                                        </TableCell>
                                                    </TableRow>
                                                ))
                                            )}
                                        </TableBody>
                                    </Table>
                                </Box>
                            </Box>

                        </Box>
                    </Box>
                </Box>
            </Fade>
        </Modal>
    );
}