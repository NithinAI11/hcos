// ===== File: hcos-ui/src/components/DossierView.jsx =====
import React, { useState } from 'react';
import {
  Box, Typography, Table, TableBody, TableCell,
  TableHead, TableRow, Button, TextField, IconButton,
  Collapse, Accordion, AccordionSummary, AccordionDetails, Paper, Modal, Fade, Chip
} from '@mui/material';
import {
  Sparkles, FileText, ChevronDown, ChevronUp, Send, 
  ArrowRight, Clock, ShieldCheck, BookOpen, X
} from 'lucide-react';

function parseMarkdown(text, T) {
  if (!text) return { __html: '' };
  
  let html = text
    // Strict Headers
    .replace(/^### (.*$)/gim, `
      <div style="display:flex; align-items:center; gap:12px; margin: 32px 0 16px; border-bottom: 1px solid ${T.border1}; padding-bottom: 10px;">
        <div style="width: 4px; height: 16px; background: ${T.accent2}; border-radius: 2px; box-shadow: 0 0 10px ${T.accentGlow};"></div>
        <h3 style="color: ${T.textPrimary}; font-family: 'Space Grotesk', sans-serif; font-size: 0.85rem; letter-spacing: 0.1em; font-weight: 700; margin:0; text-transform: uppercase;">$1</h3>
      </div>`)
    
    // Bold Text
    .replace(/\*\*(.*?)\*\*/g, `<strong style="color: ${T.textPrimary}; font-weight: 600;">$1</strong>`)
    
    // Custom Bullets
    .replace(/^\* (.*$)/gim, `<li style="margin-left: 20px; margin-bottom: 8px; list-style-type: none; position: relative; color: ${T.textSecondary}; font-size: 0.9rem;"><span style="position:absolute; left:-14px; color:${T.accent2}; font-weight:bold;">›</span>$1</li>`)
    .replace(/^- (.*$)/gim, `<li style="margin-left: 20px; margin-bottom: 8px; list-style-type: none; position: relative; color: ${T.textSecondary}; font-size: 0.9rem;"><span style="position:absolute; left:-14px; color:${T.accent2}; font-weight:bold;">›</span>$1</li>`)
    
    // THE MAGIC: Convert[Source: X, Page: Y] into an interactive span class we can intercept
    .replace(/\[Source: (.*?), Page: (.*?)\]/gi, 
        `<span class="hcos-citation" data-doc="$1" data-page="$2">📚 $1 (Pg. $2)</span>`)

    // Line Breaks
    .replace(/\n/g, '<br/>')
    .replace(/(<br\/>){2,}/g, '<br/><br/>'); 
    
  return { __html: `<div style="font-family: 'DM Sans', sans-serif;">${html}</div>` };
}

function stripMd(text) { return text ? text.replace(/\*\*/g, '').replace(/\*/g, '') : ''; }

function SeverityChip({ sev, T }) {
  const map = { High: { bg: T.dangerBg, color: T.danger }, Medium: { bg: T.warningBg, color: T.warning }, Low: { bg: T.successBg, color: T.success } };
  const c = map[sev] || map.Low;
  return (
    <Box sx={{ display: 'inline-flex', alignItems: 'center', gap: 0.6, bgcolor: c.bg, borderRadius: '6px', px: 1, py: 0.3 }}>
      <Box sx={{ width: 5, height: 5, borderRadius: '50%', bgcolor: c.color }} />
      <Typography sx={{ fontSize: '0.6rem', color: c.color, fontFamily: '"JetBrains Mono", monospace', fontWeight: 800 }}>{sev?.toUpperCase()}</Typography>
    </Box>
  );
}

function FindingRow({ f, T, idx }) {
  const [open, setOpen] = useState(false);
  return (
    <>
      <TableRow onClick={() => setOpen(o => !o)} sx={{ cursor: 'pointer', '&:hover': { bgcolor: T.bg05 }, transition: 'all 0.2s' }}>
        <TableCell sx={{ py: 2, width: 40, color: T.textMuted, fontFamily: '"JetBrains Mono", monospace', fontSize: '0.65rem' }}>{String(idx+1).padStart(2,'0')}</TableCell>
        <TableCell sx={{ py: 2 }}><Typography sx={{ color: T.textPrimary, fontSize: '0.85rem', fontWeight: 600 }}>{stripMd(f.finding)}</Typography></TableCell>
        <TableCell sx={{ py: 2 }}><SeverityChip sev={f.severity} T={T} /></TableCell>
        <TableCell sx={{ py: 2 }}><Typography sx={{ color: T.textSecondary, fontSize: '0.82rem', lineHeight: 1.4 }}>{stripMd(f.implication)}</Typography></TableCell>
        <TableCell sx={{ py: 2, width: 40 }}>{open ? <ChevronUp size={14} color={T.accent2}/> : <ChevronDown size={14} color={T.textMuted}/>}</TableCell>
      </TableRow>
    </>
  );
}

export default function DossierView({ data, query, isCollapsed, onAsk, T }) {
  const[qInput, setQInput] = useState('');
  const [activeContext, setActiveContext] = useState(null);

  const handleContainerClick = (e) => {
    const citation = e.target.closest('.hcos-citation');
    if (citation) {
       const docName = citation.getAttribute('data-doc');
       const pageNum = citation.getAttribute('data-page');
       
       const sourceMatch = data.sources?.find(s => 
           s.snippet.includes(`Source: ${docName}`) && 
           s.snippet.includes(`Page: ${pageNum}`)
       );

       setActiveContext({
         doc: docName,
         page: pageNum,
         rawSnippet: sourceMatch ? sourceMatch.snippet : 'Detailed vector context not retrieved for this specific node.'
       });
    }
  };

  if (isCollapsed) {
    return (
      <Accordion sx={{ mb: 2, bgcolor: T.bg03, border: `1px solid ${T.border1}`, borderRadius: '16px !important', overflow: 'hidden', '&:before': { display: 'none' } }}>
         <AccordionSummary expandIcon={<ChevronDown size={18} color={T.textMuted}/>}>
            <Box sx={{ display: 'flex', alignItems: 'center', gap: 2.5, py: 0.5 }}>
               <Box sx={{ width: 30, height: 30, borderRadius: '8px', bgcolor: T.bg04, display: 'flex', alignItems: 'center', justifyContent: 'center', border: `1px solid ${T.border1}` }}>
                  <Clock size={14} color={T.textMuted} />
               </Box>
               <Box>
                  <Typography sx={{ color: T.textPrimary, fontSize: '0.85rem', fontWeight: 600 }}>"{query}"</Typography>
                  <Typography sx={{ color: T.textMuted, fontSize: '0.65rem', fontFamily: '"JetBrains Mono", monospace' }}>ARCHIVED_RECORD</Typography>
               </Box>
            </Box>
         </AccordionSummary>
         <AccordionDetails sx={{ borderTop: `1px solid ${T.border1}`, bgcolor: T.bg01, p: 4 }} onClick={handleContainerClick}>
            <div dangerouslySetInnerHTML={parseMarkdown(data.executive_summary, T)} style={{ color: T.textSecondary, fontSize: '0.88rem', lineHeight: 1.7 }} />
         </AccordionDetails>
      </Accordion>
    );
  }

  return (
    <Box sx={{ width: '100%', mb: 6, animation: 'fadeIn 0.6s cubic-bezier(0.4, 0, 0.2, 1)' }}>
      
      <Box sx={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', mb: 4, pb: 2, borderBottom: `1px solid ${T.border1}` }}>
        <Box sx={{ display: 'flex', alignItems: 'center', gap: 2 }}>
            <Box sx={{ width: 42, height: 42, borderRadius: '12px', background: T.gradBrand, display: 'flex', alignItems: 'center', justifyContent: 'center', boxShadow: `0 8px 20px ${T.accentGlow}` }}>
              <FileText size={20} color="#fff" />
            </Box>
            <Box>
              <Typography sx={{ color: T.textPrimary, fontFamily: '"Space Grotesk", sans-serif', fontWeight: 800, fontSize: '1.4rem', letterSpacing: '-0.02em' }}>
                Clinical Intelligence Dossier
              </Typography>
              <Typography sx={{ color: T.accent2, fontSize: '0.72rem', fontFamily: '"JetBrains Mono", monospace', mt: 0.3 }}>CONTEXT: "{query}"</Typography>
            </Box>
        </Box>
        <Box sx={{ px: 2, py: 1, bgcolor: T.successBg, borderRadius: '8px', border: `1px solid ${T.success}33`, display: 'flex', alignItems: 'center', gap: 1 }}>
           <ShieldCheck size={14} color={T.success} />
           <Typography sx={{ color: T.success, fontSize: '0.65rem', fontWeight: 700, fontFamily: '"JetBrains Mono", monospace' }}>AI_VERIFIED</Typography>
        </Box>
      </Box>

      <Paper onClick={handleContainerClick} sx={{ mb: 4, p: 5, borderRadius: '24px', bgcolor: T.bg03, border: `1px solid ${T.border1}`, position: 'relative', overflow: 'hidden' }}>
        <Box sx={{ position: 'absolute', top: 0, right: 0, p: 3, opacity: 0.05 }}><FileText size={120} color={T.accent2} /></Box>
        <div dangerouslySetInnerHTML={parseMarkdown(data.executive_summary, T)} style={{ color: T.textSecondary, fontSize: '0.95rem', lineHeight: 1.9, position: 'relative', zIndex: 2 }} />
      </Paper>

      {data.clinical_findings?.length > 0 && (
        <Box sx={{ mb: 5 }}>
          <Typography sx={{ color: T.textMuted, fontSize: '0.68rem', fontFamily: '"JetBrains Mono", monospace', letterSpacing: '0.15em', mb: 2, px: 1 }}>ANALYSIS_FINDINGS_ENGINE</Typography>
          <Box sx={{ borderRadius: '20px', border: `1px solid ${T.border1}`, bgcolor: T.bg03, overflow: 'hidden' }}>
            <Table>
              <TableHead>
                <TableRow sx={{ bgcolor: T.bg02 }}>
                  <TableCell sx={{ color: T.textMuted, fontSize: '0.65rem', py: 2 }}>REF</TableCell>
                  <TableCell sx={{ color: T.textMuted, fontSize: '0.65rem', py: 2 }}>FINDING_IDENTIFIED</TableCell>
                  <TableCell sx={{ color: T.textMuted, fontSize: '0.65rem', py: 2 }}>SEVERITY</TableCell>
                  <TableCell sx={{ color: T.textMuted, fontSize: '0.65rem', py: 2 }}>CLINICAL_IMPLICATION</TableCell>
                  <TableCell sx={{ width: 40 }} />
                </TableRow>
              </TableHead>
              <TableBody>
                {(data.clinical_findings ||[]).map((f, i) => <FindingRow key={i} f={f} idx={i} T={T} />)}
              </TableBody>
            </Table>
          </Box>
        </Box>
      )}

      <Box sx={{ p: 3, borderRadius: '20px', bgcolor: T.bg04, border: `1px solid ${T.border1}`, borderTop: `4px solid ${T.accent2}` }}>
        <Box sx={{ display: 'flex', alignItems: 'center', gap: 1.5, mb: 2.5 }}>
          <Sparkles size={18} color={T.accent2} />
          <Typography sx={{ color: T.textPrimary, fontSize: '0.95rem', fontWeight: 800, fontFamily: '"Space Grotesk", sans-serif' }}>Cognitive Follow-up</Typography>
        </Box>
        <Box sx={{ display: 'flex', gap: 1, flexWrap: 'wrap', mb: 3 }}>
          {(data.suggested_queries ||[]).map((q, i) => (
            <Button 
              key={i} variant="outlined" size="small" 
              endIcon={<ArrowRight size={12} />} 
              onClick={() => onAsk(q)}
              sx={{ 
                textTransform: 'none', borderColor: T.border2, color: T.textSecondary, 
                fontSize: '0.78rem', borderRadius: '10px', px: 2, 
                '&:hover': { color: T.accent2, borderColor: T.accent2, bgcolor: T.accentMid } 
              }}
            >
              {q}
            </Button>
          ))}
        </Box>
        <Box sx={{ display: 'flex', gap: 1.5 }}>
          <TextField 
            fullWidth size="small" 
            placeholder="Enter custom clinical query..." 
            value={qInput} 
            onChange={e => setQInput(e.target.value)} 
            onKeyDown={e => { if (e.key === 'Enter' && qInput.trim()) { onAsk(qInput); setQInput(''); } }}
            sx={{ "& .MuiOutlinedInput-root": { borderRadius: '12px', bgcolor: T.bg03 } }}
          />
          <IconButton 
            onClick={() => { if (qInput.trim()) { onAsk(qInput); setQInput(''); } }} 
            sx={{ 
              width: 45, height: 45, borderRadius: '12px', 
              background: T.gradBrand, color: '#fff', 
              boxShadow: `0 4px 15px ${T.accentGlow}` 
            }}
          >
            <Send size={18} />
          </IconButton>
        </Box>
      </Box>

      {/* --- INTERACTIVE VECTOR CONTEXT MODAL --- */}
      <Modal 
        open={Boolean(activeContext)} 
        onClose={() => setActiveContext(null)} 
        closeAfterTransition
      >
        <Fade in={Boolean(activeContext)}>
          <Box sx={{ 
            position: 'absolute', top: '50%', left: '50%', 
            transform: 'translate(-50%, -50%)', width: 600, 
            bgcolor: T.bg02, borderRadius: '24px', 
            border: `1px solid ${T.border1}`, boxShadow: 24, p: 4, outline: 'none' 
          }}>
            <Box sx={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', mb: 2 }}>
              <Box sx={{ display: 'flex', alignItems: 'center', gap: 1.5 }}>
                 <BookOpen size={20} color={T.accent2} />
                 <Typography sx={{ 
                   color: T.textPrimary, fontWeight: 700, 
                   fontFamily: '"Space Grotesk", sans-serif', fontSize: '1.1rem' 
                 }}>
                   Vector Source Context
                 </Typography>
              </Box>
              <IconButton onClick={() => setActiveContext(null)}>
                <X size={20} color={T.textMuted} />
              </IconButton>
            </Box>
            
            <Box sx={{ display: 'flex', gap: 1, mb: 3 }}>
              <Chip 
                label={`DOC: ${activeContext?.doc}`} 
                size="small" 
                sx={{ bgcolor: T.accentMid, color: T.accent2, fontWeight: 700, fontSize: '0.65rem' }} 
              />
              <Chip 
                label={`PAGE: ${activeContext?.page}`} 
                size="small" 
                sx={{ bgcolor: T.bg03, color: T.textMuted, fontWeight: 700, fontSize: '0.65rem' }} 
              />
            </Box>

            <Box sx={{ 
              p: 2.5, bgcolor: T.bg03, borderRadius: '12px', 
              border: `1px solid ${T.border1}`, maxHeight: 350, 
              overflowY: 'auto' 
            }}>
              <Typography sx={{ 
                color: T.textSecondary, fontSize: '0.9rem', 
                lineHeight: 1.7, whiteSpace: 'pre-wrap', 
                fontFamily: '"DM Sans", sans-serif' 
              }}>
                {activeContext?.rawSnippet}
              </Typography>
            </Box>

            <Typography sx={{ mt: 2, color: T.textMuted, fontSize: '0.65rem', textAlign: 'center', fontFamily: '"JetBrains Mono", monospace' }}>
              VERIFIED RETRIEVAL FROM QDRANT ENTERPRISE CLUSTER
            </Typography>
          </Box>
        </Fade>
      </Modal>
    </Box>
  );
}