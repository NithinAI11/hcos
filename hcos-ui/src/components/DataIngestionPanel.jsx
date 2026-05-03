// ===== File: hcos-ui/src/components/DataIngestionPanel.jsx =====
import React, { useState } from 'react';
import { Box, Typography, Button, TextField, Tooltip, IconButton, Chip } from '@mui/material';
import {
  FolderOpen, Wifi, Database, Cloud, FileText, Stethoscope, 
  Activity, Lock, AlertCircle, Server, UploadCloud, X, CheckCircle
} from 'lucide-react';
import { hcosApi } from '../api/hcosClient';

const SOURCE_OPTIONS =[
  { id: 'synthea', label: 'Synthea CSV', icon: FolderOpen, active: true, desc: 'Drag & Drop Synthea structured datasets', color: '#38BDF8' },
  { id: 'pdf', label: 'Clinical PDFs', icon: FileText, active: true, desc: 'Upload multiple Medical Guidelines for Vector DB', color: '#F59E0B' },
  { id: 'fhir', label: 'HL7 / FHIR', icon: Wifi, active: false, soon: true, desc: 'Live FHIR R4 endpoint stream', color: '#22C55E' },
  { id: 'ehr', label: 'EHR Integration', icon: Database, active: false, soon: true, desc: 'Epic / Cerner direct connector', color: '#A78BFA' },
  { id: 'wearable', label: 'Wearable Data', icon: Activity, active: false, soon: true, desc: 'Continuous glucose, vitals telemetry', color: '#EF4444' },
  { id: 'dicom', label: 'DICOM Imaging', icon: Stethoscope, active: false, soon: true, desc: 'Radiology, pathology image ingestion', color: '#FF4D6A' },
  { id: 's3', label: 'Cloud Storage', icon: Cloud, active: false, soon: true, desc: 'AWS S3 / GCS bucket integration', color: '#38BDF8' },
];

export default function DataIngestionPanel({ T, onClose }) {
  const [selected, setSelected] = useState('synthea');
  
  // State for Synthea CSVs
  const [csvFiles, setCsvFiles] = useState({ patients: null, conditions: null, medications: null });
  const [maxRecords, setMaxRecords] = useState('');
  
  // State for PDF Uploads
  const [pdfFiles, setPdfFiles] = useState([]);
  const [documentTitle, setDocumentTitle] = useState('');
  
  // Global Process States
  const[isDragging, setIsDragging] = useState(false);
  const [ingesting, setIngesting] = useState(false);
  const [done, setDone] = useState(false);

  const src = SOURCE_OPTIONS.find(s => s.id === selected);

  // --- DRAG AND DROP HANDLERS ---
  const onDragOver = (e) => { e.preventDefault(); setIsDragging(true); };
  const onDragLeave = (e) => { e.preventDefault(); setIsDragging(false); };
  
  const processFiles = (files) => {
    if (selected === 'pdf') {
      // 1. Better Detection: Check mime type OR file extension
      const newPdfs = Array.from(files).filter(f => 
        f.type === 'application/pdf' || f.name.toLowerCase().endsWith('.pdf')
      );
      
      setPdfFiles(prev => {
        const updated = [...prev, ...newPdfs];
        // 2. UX Fix: Auto-fill the required Topic/Title from the first file name
        if (updated.length > 0 && documentTitle.trim() === '') {
           setDocumentTitle(updated[0].name.replace(/\.[^/.]+$/, "")); 
        }
        return updated;
      });

    } else if (selected === 'synthea') {
      const newCsvs = { ...csvFiles };
      Array.from(files).forEach(f => {
        const name = f.name.toLowerCase();
        if (name.includes('patient')) newCsvs.patients = f;
        if (name.includes('condition')) newCsvs.conditions = f;
        if (name.includes('medication')) newCsvs.medications = f;
      });
      setCsvFiles(newCsvs);
    }
  };

  const onDrop = (e) => {
    e.preventDefault();
    setIsDragging(false);
    processFiles(e.dataTransfer.files);
  };

  const handleFileInput = (e) => {
    processFiles(e.target.files);
    // Clear the input value so the same file can be selected again if needed
    e.target.value = null; 
  };

  // --- SUBMIT LOGIC ---
  const handleIngest = async () => {
    setIngesting(true);
    try {
      if (selected === 'synthea') {
        await hcosApi.uploadSyntheaCSVs(csvFiles.patients, csvFiles.conditions, csvFiles.medications, maxRecords);
      } else if (selected === 'pdf') {
        await hcosApi.uploadGuidelinePDFs(pdfFiles, documentTitle);
      }
      setDone(true);
      setTimeout(() => { setDone(false); if (onClose) onClose(); }, 2500);
    } catch(e) {
      console.error(e);
      alert("Ingestion failed: " + e.message);
    }
    setIngesting(false);
  };

  // 3. Validation Logic (Checks for files + non-empty title)
  const isFormValid = () => {
      if (selected === 'synthea') return csvFiles.patients !== null;
      if (selected === 'pdf') return pdfFiles.length > 0 && documentTitle.trim().length > 0;
      return false;
  };

  return (
    <Box sx={{ bgcolor: T.bg03, borderRadius: '16px', border: `1px solid ${T.border1}`, overflow: 'hidden' }}>
      
      {/* Header */}
      <Box sx={{ px: 3, py: 2.5, borderBottom: `1px solid ${T.border1}`, display: 'flex', alignItems: 'center', justifyContent: 'space-between', background: `linear-gradient(90deg, ${T.bg03} 0%, ${T.bg04} 100%)` }}>
        <Box>
          <Typography sx={{ color: T.textPrimary, fontFamily: '"Space Grotesk", sans-serif', fontWeight: 700, fontSize: '1rem' }}>Data Ingestion Hub</Typography>
          <Typography sx={{ color: T.textMuted, fontSize: '0.72rem', fontFamily: '"JetBrains Mono", monospace', mt: 0.3 }}>SELECT SOURCE → DRAG & DROP → INGEST</Typography>
        </Box>
        <Box sx={{ display: 'flex', alignItems: 'center', gap: 1 }}>
          <Lock size={13} color={T.success} />
          <Typography sx={{ color: T.success, fontSize: '0.7rem', fontFamily: '"JetBrains Mono", monospace' }}>HIPAA COMPLIANT</Typography>
        </Box>
      </Box>

      {/* Source grid */}
      <Box sx={{ p: 2.5, display: 'grid', gridTemplateColumns: 'repeat(4, 1fr)', gap: 1.2 }}>
        {SOURCE_OPTIONS.map(source => {
          const Icon = source.icon;
          const isSel = selected === source.id;
          return (
            <Tooltip key={source.id} title={source.soon ? `${source.label} — Coming Soon` : source.desc} arrow>
              <Box onClick={() => !source.soon && setSelected(source.id)}
                sx={{
                  p: 1.5, borderRadius: '10px', cursor: source.soon ? 'not-allowed' : 'pointer', border: `1px solid ${isSel ? source.color : T.border1}`,
                  bgcolor: isSel ? `${source.color}12` : T.bg04, opacity: source.soon ? 0.5 : 1, transition: 'all 0.2s ease',
                  '&:hover': !source.soon ? { borderColor: source.color, bgcolor: `${source.color}08` } : {},
                }}>
                <Icon size={18} color={isSel ? source.color : T.textMuted} />
                <Typography sx={{ color: isSel ? T.textPrimary : T.textSecondary, fontSize: '0.75rem', fontWeight: 600, mt: 0.8, lineHeight: 1.2 }}>{source.label}</Typography>
                {source.soon && <Typography sx={{ color: T.warning, fontSize: '0.6rem', fontFamily: '"JetBrains Mono", monospace', bgcolor: T.warningBg, px: 0.5, py: 0.1, borderRadius: '4px', display: 'inline-block', mt: 0.3 }}>SOON</Typography>}
              </Box>
            </Tooltip>
          );
        })}
      </Box>

      {/* Config area */}
      {src && !src.soon && (
        <Box sx={{ px: 2.5, pb: 2.5 }}>
          
          {/* Universal Drag & Drop Zone */}
          <Box
            onDragOver={onDragOver} onDragLeave={onDragLeave} onDrop={onDrop}
            sx={{
              p: 3, borderRadius: '12px', border: `2px dashed ${isDragging ? T.accent2 : T.border2}`,
              bgcolor: isDragging ? T.accentMid : T.bg04, transition: 'all 0.2s', mb: 2,
              display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', textAlign: 'center', minHeight: 140
            }}
          >
            <UploadCloud size={32} color={isDragging ? T.accent2 : T.textMuted} style={{ marginBottom: 12 }} />
            <Typography sx={{ color: T.textPrimary, fontWeight: 600, fontSize: '0.9rem', mb: 0.5 }}>
              Drag & Drop {selected === 'pdf' ? 'PDF Guidelines' : 'Synthea CSVs'} Here
            </Typography>
            <Typography sx={{ color: T.textMuted, fontSize: '0.75rem', mb: 2 }}>
              {selected === 'pdf' ? 'Supports multiple PDF selection' : 'Auto-detects patients.csv, conditions.csv, etc.'}
            </Typography>
            
            <Button component="label" variant="outlined" sx={{ borderColor: T.border2, color: T.textSecondary, borderRadius: '8px' }}>
              Browse Files
              <input type="file" hidden multiple accept={selected === 'pdf' ? '.pdf' : '.csv'} onChange={handleFileInput} />
            </Button>
          </Box>

          {/* Dynamic Configuration Forms */}
          <Box sx={{ mb: 2 }}>
            {selected === 'synthea' && (
                <Box>
                  <Box sx={{ display: 'flex', gap: 1, mb: 2, flexWrap: 'wrap' }}>
                     {[
                       { label: 'Patients (Required)', file: csvFiles.patients },
                       { label: 'Conditions', file: csvFiles.conditions },
                       { label: 'Medications', file: csvFiles.medications }
                     ].map((item, idx) => (
                       <Chip key={idx} icon={item.file ? <CheckCircle size={12} /> : <AlertCircle size={12} />} 
                             label={item.file ? item.file.name : item.label} 
                             sx={{ bgcolor: item.file ? T.successBg : T.bg02, color: item.file ? T.success : T.textMuted, border: `1px solid ${item.file ? T.success : T.border1}`, fontSize: '0.7rem', fontWeight: 600 }} />
                     ))}
                  </Box>
                  <TextField size="small" fullWidth placeholder="Processing Limit (Empty = All Records)" type="number" value={maxRecords} onChange={e => setMaxRecords(e.target.value)} InputProps={{ startAdornment: <Server size={14} color={T.textMuted} style={{ marginRight: 8 }} /> }} sx={{ '& .MuiOutlinedInput-root': { bgcolor: T.bg02 } }} />
                </Box>
            )}

            {selected === 'pdf' && (
                <Box>
                  {/* Topic field with validation feedback */}
                  <TextField 
                    fullWidth size="small" 
                    placeholder="Knowledge Base Topic (e.g., ADA Diabetes 2024)" 
                    value={documentTitle} 
                    onChange={e => setDocumentTitle(e.target.value)} 
                    error={pdfFiles.length > 0 && documentTitle.trim() === ''}
                    helperText={pdfFiles.length > 0 && documentTitle.trim() === '' ? "Document Title is required for the Vector Index" : ""}
                    sx={{ mb: 2, '& .MuiOutlinedInput-root': { bgcolor: T.bg02 } }} 
                  />
                  
                  {pdfFiles.length > 0 && (
                    <Box sx={{ display: 'flex', flexDirection: 'column', gap: 1, maxHeight: 100, overflowY: 'auto', p: 1, bgcolor: T.bg02, borderRadius: '8px', border: `1px solid ${T.border1}` }}>
                      {pdfFiles.map((file, idx) => (
                        <Box key={idx} sx={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', pl: 1 }}>
                          <Typography sx={{ color: T.textSecondary, fontSize: '0.75rem', fontWeight: 600 }}>{file.name}</Typography>
                          <IconButton size="small" onClick={() => {
                              const newFiles = pdfFiles.filter((_, i) => i !== idx);
                              setPdfFiles(newFiles);
                              // Auto-clear title if all files are removed
                              if(newFiles.length === 0) setDocumentTitle('');
                          }}>
                              <X size={14} color={T.danger} />
                          </IconButton>
                        </Box>
                      ))}
                    </Box>
                  )}
                </Box>
            )}
          </Box>

          <Button
            fullWidth variant="contained" disabled={!isFormValid() || ingesting || done} onClick={handleIngest}
            sx={{ py: 1.2, fontSize: '0.85rem', fontWeight: 700, fontFamily: '"Space Grotesk", sans-serif', background: done ? T.gradSuccess : T.gradBrand, color: '#fff' }}
          >
            {done ? '✓ Processing Complete' : ingesting ? 'Uploading & Vectorizing...' : 'Run Distributed Ingestion'}
          </Button>
        </Box>
      )}
    </Box>
  );
}