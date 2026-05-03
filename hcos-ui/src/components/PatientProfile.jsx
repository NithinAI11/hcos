// ===== File: hcos-ui/src/components/PatientProfile.jsx =====
import React from 'react';
import { Box, Typography, Chip, Divider, Paper } from '@mui/material';
import { Activity, ShieldAlert, HeartPulse, User, MapPin, CreditCard, Fingerprint } from 'lucide-react';
import HumanBodyModel from './HumanBodyModel';
import VitalCard from './VitalCard';

export default function PatientProfile({ data, T }) {
  if (!data) return null;
  const d = data.demographics || {};
  const conditions = data.conditions ||[];
  const medications = data.medications ||[];
  
  const fullName = `${d.PREFIX || ''} ${d.FIRST || ''} ${d.LAST || ''}`.trim();
  const age = d.BIRTHDATE ? (new Date().getFullYear() - new Date(d.BIRTHDATE).getFullYear()) : 'N/A';
  const fullAddress = `${d.ADDRESS || ''}, ${d.CITY || ''}, ${d.STATE || ''} ${d.ZIP || ''}`;

  const identityInfo =[
    { label: 'SSN', value: d.SSN, icon: Fingerprint },
    { label: 'PASSPORT', value: d.PASSPORT, icon: CreditCard },
  ];

  const demographics =[
    { label: 'RACE', value: d.RACE },
    { label: 'ETHNICITY', value: d.ETHNICITY },
    { label: 'BIRTHPLACE', value: d.BIRTHPLACE },
    { label: 'COUNTY', value: d.COUNTY },
  ];

  return (
    <Box sx={{ 
      width: '100%', 
      display: 'flex', 
      flexDirection: 'column', 
      gap: 2,
      mb: 6 // Extra margin at bottom for smooth scroll
      // REMOVED: height: '100%', overflow: 'hidden' -> Allows natural vertical scroll
    }}>
       
       <Paper sx={{ 
         p: 3, 
         borderRadius: '16px', 
         background: `linear-gradient(135deg, ${T.bg03} 0%, ${T.bg04} 100%)`, 
         border: `1px solid ${T.border1}`, 
         display: 'flex', alignItems: 'center', justifyContent: 'space-between',
         flexWrap: 'wrap', gap: 2
       }}>
         <Box sx={{ display: 'flex', alignItems: 'center', gap: 2.5 }}>
           <Box sx={{ 
             width: 54, height: 54, borderRadius: '12px', background: T.gradBrand, 
             display: 'flex', alignItems: 'center', justifyContent: 'center',
             boxShadow: `0 0 15px ${T.accentGlow}`
           }}>
             <User color="#fff" size={28} />
           </Box>
           <Box>
             <Typography sx={{ color: T.textPrimary, fontSize: '1.6rem', fontWeight: 800, fontFamily: '"Space Grotesk", sans-serif', lineHeight: 1 }}>
               {fullName}
             </Typography>
             <Box sx={{ display: 'flex', alignItems: 'center', gap: 2, mt: 0.8 }}>
               <Typography sx={{ color: T.textMuted, fontSize: '0.75rem', fontFamily: '"JetBrains Mono", monospace' }}>UUID: {data.patient_id}</Typography>
               <Chip label="SECURE_EMR_ACCESS" size="small" sx={{ height: 18, fontSize: '0.6rem', bgcolor: T.successBg, color: T.success, fontWeight: 700 }} />
             </Box>
           </Box>
         </Box>
         
         <Box sx={{ display: 'flex', gap: 6, pr: 2 }}>
            <Box sx={{ textAlign: 'right' }}>
              <Typography sx={{ color: T.textMuted, fontSize: '0.65rem', letterSpacing: '0.2em', fontWeight: 600 }}>AGE</Typography>
              <Typography sx={{ color: T.textPrimary, fontSize: '1.6rem', fontWeight: 800, fontFamily: '"Space Grotesk", sans-serif' }}>{age}</Typography>
            </Box>
            <Box sx={{ textAlign: 'right' }}>
              <Typography sx={{ color: T.textMuted, fontSize: '0.65rem', letterSpacing: '0.2em', fontWeight: 600 }}>GENDER</Typography>
              <Typography sx={{ color: T.textPrimary, fontSize: '1.6rem', fontWeight: 800, fontFamily: '"Space Grotesk", sans-serif' }}>{d.GENDER}</Typography>
            </Box>
         </Box>
       </Paper>

       {/* Changed to row layout that wraps nicely if screen is too small */}
       <Box sx={{ display: 'flex', gap: 2, width: '100%', flexWrap: 'wrap' }}>
         
         <Paper sx={{ 
           width: { xs: '100%', md: '30%' }, 
           minHeight: 500, // Replaced height: 100% with minHeight to prevent squishing
           borderRadius: '16px', overflow: 'hidden', border: `1px solid ${T.border1}`
         }}>
            <HumanBodyModel conditions={conditions} T={T} />
         </Paper>

         <Box sx={{ flex: 1, display: 'flex', flexDirection: 'column', gap: 2, minWidth: '300px' }}>
            
            {/* Vitals */}
            <Box sx={{ display: 'flex', gap: 2, flexWrap: 'wrap', width: '100%' }}>
              <VitalCard label="HEALTHCARE_EXPENSES" value={`$${parseFloat(d.HEALTHCARE_EXPENSES || 0).toLocaleString()}`} color={T.vitaAmber} icon={Activity} T={T} />
              <VitalCard label="COVERAGE_STRENGTH" value={`$${parseFloat(d.HEALTHCARE_COVERAGE || 0).toLocaleString()}`} color={T.success} icon={ShieldAlert} T={T} />
              <VitalCard label="ADHERENCE_SCORE" value="94%" color={T.accent2} icon={HeartPulse} T={T} />
            </Box>

            {/* Address & Demographics */}
            <Box sx={{ display: 'flex', gap: 2, flexWrap: 'wrap', width: '100%' }}>
              
              <Paper sx={{ flex: 1, p: 3, borderRadius: '16px', border: `1px solid ${T.border1}`, minWidth: 250 }}>
                <Box sx={{ display: 'flex', alignItems: 'center', gap: 1, mb: 2 }}>
                  <MapPin size={16} color={T.accent2} />
                  <Typography sx={{ fontSize: '0.75rem', fontWeight: 800, color: T.textSecondary, letterSpacing: '0.1em' }}>REGIONAL_LOGISTICS</Typography>
                </Box>
                <Typography sx={{ color: T.textPrimary, fontSize: '0.95rem', fontWeight: 600, mb: 2, lineHeight: 1.4 }}>
                  {fullAddress}
                </Typography>
                <Divider sx={{ mb: 2, opacity: 0.5 }} />
                <Box sx={{ display: 'flex', gap: 3 }}>
                  {identityInfo.map((item, i) => (
                    <Box key={i} sx={{ flex: 1 }}>
                      <Typography sx={{ color: T.textMuted, fontSize: '0.65rem', mb: 0.3 }}>{item.label}</Typography>
                      <Typography sx={{ color: T.textPrimary, fontSize: '0.85rem', fontWeight: 700, fontFamily: '"JetBrains Mono", monospace' }}>{item.value || '---'}</Typography>
                    </Box>
                  ))}
                </Box>
              </Paper>

              <Paper sx={{ flex: 1, p: 3, borderRadius: '16px', border: `1px solid ${T.border1}`, minWidth: 250 }}>
                <Typography sx={{ fontSize: '0.75rem', fontWeight: 800, color: T.textSecondary, mb: 2, letterSpacing: '0.1em' }}>BIO_DEMOGRAPHICS</Typography>
                <Box sx={{ display: 'flex', flexWrap: 'wrap', gap: 2 }}>
                  {demographics.map((item, i) => (
                    <Box key={i} sx={{ width: '45%' }}>
                      <Typography sx={{ color: T.textMuted, fontSize: '0.65rem', mb: 0.3 }}>{item.label}</Typography>
                      <Typography sx={{ color: T.textPrimary, fontSize: '0.85rem', fontWeight: 700, whiteSpace: 'nowrap', overflow: 'hidden', textOverflow: 'ellipsis' }}>
                        {item.value || '---'}
                      </Typography>
                    </Box>
                  ))}
                </Box>
              </Paper>
            </Box>

            {/* Conditions & Medications Lists */}
            <Box sx={{ display: 'flex', gap: 2, flexWrap: 'wrap', width: '100%' }}>
              
              <Paper sx={{ 
                flex: 1, p: 3, borderRadius: '16px', minWidth: 250, minHeight: 250,
                bgcolor: T.dangerBg, border: `1px solid ${T.danger}22`,
                display: 'flex', flexDirection: 'column'
              }}>
                <Typography sx={{ color: T.danger, fontSize: '0.75rem', fontWeight: 800, mb: 2, letterSpacing: '0.1em', flexShrink: 0 }}>ACTIVE_DIAGNOSES</Typography>
                <Box sx={{ display: 'flex', flexDirection: 'column', gap: 1.5 }}>
                  {conditions.length > 0 ? conditions.map((c, i) => (
                    <Box key={i} sx={{ display: 'flex', alignItems: 'center', gap: 1.5 }}>
                      <Box sx={{ width: 6, height: 6, borderRadius: '50%', bgcolor: T.danger, flexShrink: 0 }} />
                      <Typography sx={{ color: T.textPrimary, fontSize: '0.85rem', fontWeight: 600 }}>{c}</Typography>
                    </Box>
                  )) : <Typography sx={{ color: T.textMuted, fontSize: '0.8rem' }}>No active conditions</Typography>}
                </Box>
              </Paper>

              <Paper sx={{ 
                flex: 1, p: 3, borderRadius: '16px', minWidth: 250, minHeight: 250,
                bgcolor: T.infoBg, border: `1px solid ${T.info}22`,
                display: 'flex', flexDirection: 'column'
              }}>
                <Typography sx={{ color: T.info, fontSize: '0.75rem', fontWeight: 800, mb: 2, letterSpacing: '0.1em', flexShrink: 0 }}>MEDICATION_REGIMEN</Typography>
                <Box sx={{ display: 'flex', flexDirection: 'column', gap: 1.5 }}>
                  {medications.length > 0 ? medications.map((m, i) => (
                    <Box key={i} sx={{ display: 'flex', alignItems: 'center', gap: 1.5 }}>
                      <Box sx={{ width: 6, height: 6, borderRadius: '50%', bgcolor: T.info, flexShrink: 0 }} />
                      <Typography sx={{ color: T.textPrimary, fontSize: '0.85rem', fontWeight: 600 }}>{m}</Typography>
                    </Box>
                  )) : <Typography sx={{ color: T.textMuted, fontSize: '0.8rem' }}>No active medications</Typography>}
                </Box>
              </Paper>
              
            </Box>

         </Box>
       </Box>
    </Box>
  );
}