// ===== File: hcos-ui/src/components/HumanBodyModel.jsx =====
import React from 'react';
import { Box, Typography } from '@mui/material';
import { motion } from 'framer-motion';

export default function HumanBodyModel({ conditions =[], T }) {
  const getStatus = (keywords, defaultStatus = 'NOMINAL') => {
    const text = conditions.join(' ').toLowerCase();
    const isCritical = keywords.some(k => text.includes(k));
    
    if (isCritical) return { status: 'CRITICAL', color: T.danger };
    return { status: defaultStatus, color: T.success };
  };

  const organs =[
    { id: 'brain', name: 'NEURAL NET', cx: 150, cy: 65, ...getStatus(['stroke', 'brain', 'alzheimer', 'migraine']) },
    { id: 'heart', name: 'CARDIO', cx: 165, cy: 150, ...getStatus(['hypertension', 'heart', 'cardiac', 'atrial', 'cholesterol']) },
    { id: 'lungs', name: 'PULMONARY', cx: 125, cy: 155, ...getStatus(['asthma', 'bronchitis', 'pulmonary', 'copd', 'lung']) },
    { id: 'liver', name: 'HEPATIC', cx: 135, cy: 200, ...getStatus(['liver', 'hepatic', 'cirrhosis']) },
    { id: 'kidneys', name: 'RENAL', cx: 170, cy: 230, ...getStatus(['kidney', 'renal', 'diabetes']) },
  ];

  return (
    <Box sx={{ 
      width: '100%', height: '100%', 
      bgcolor: T.bg03, // Standard theme background instead of black
      display: 'flex', flexDirection: 'column', overflow: 'hidden'
    }}>
      {/* Container Header */}
      <Box sx={{ 
        px: 2, py: 1.5, borderBottom: `1px solid ${T.border1}`, bgcolor: T.bg02,
        display: 'flex', justifyContent: 'space-between', alignItems: 'center', flexShrink: 0
      }}>
        <Typography sx={{ color: T.textSecondary, fontSize: '0.75rem', fontWeight: 800, letterSpacing: '0.1em' }}>
          ANATOMICAL MAP
        </Typography>
        <Typography sx={{ color: T.success, fontSize: '0.65rem', fontFamily: '"JetBrains Mono", monospace' }}>
          SYNC_STABLE
        </Typography>
      </Box>

      {/* Main 2D SVG Canvas */}
      <Box sx={{ flex: 1, minHeight: 0, position: 'relative', display: 'flex', alignItems: 'center', justifyContent: 'center', p: 2 }}>
        
        <svg width="100%" height="100%" viewBox="0 0 300 480" preserveAspectRatio="xMidYMid meet" style={{ position: 'relative', zIndex: 2 }}>
          
          {/* Human Silhouette Path */}
          <g>
            <path 
              d="M 150 40 C 130 40 120 60 120 80 C 120 100 130 110 140 110 L 140 125 L 160 125 L 160 110 C 170 110 180 100 180 80 C 180 60 170 40 150 40 Z M 140 125 C 90 125 60 145 50 180 L 30 320 L 60 320 L 80 210 L 95 210 L 95 350 L 110 480 L 140 480 L 140 350 L 160 350 L 160 480 L 190 480 L 205 350 L 205 210 L 220 210 L 240 320 L 270 320 L 250 180 C 240 145 210 125 160 125 Z" 
              stroke={T.border2} strokeWidth="1.5" fill={`${T.accent2}08`} 
            />
            {/* Inner Skeletal Framework */}
            <path d="M 150 125 L 150 350" stroke={T.border1} strokeWidth="1" strokeDasharray="4 4" />
            <path d="M 95 210 L 205 210" stroke={T.border1} strokeWidth="1" strokeDasharray="4 4" />
            <path d="M 110 350 L 190 350" stroke={T.border1} strokeWidth="1" strokeDasharray="4 4" />
          </g>

          {/* Render Active Organs */}
          {organs.map((organ, i) => {
            const isRightSide = organ.cx > 150;
            const lx = isRightSide ? 240 : 60;
            const ly = organ.cy + (i % 2 === 0 ? -15 : 15);

            return (
              <g key={organ.id}>
                {/* Connecting Line */}
                <motion.polyline
                  points={`${organ.cx},${organ.cy} ${isRightSide ? organ.cx + 15 : organ.cx - 15},${ly} ${lx},${ly}`}
                  fill="none" stroke={organ.color} strokeWidth="1" opacity="0.6"
                  initial={{ pathLength: 0 }} animate={{ pathLength: 1 }}
                  transition={{ duration: 1.5, delay: i * 0.1 }}
                />
                
                {/* Organ Point Dot */}
                <motion.circle
                  cx={organ.cx} cy={organ.cy} r={organ.status === 'CRITICAL' ? "5" : "3"} fill={organ.color}
                  animate={{ opacity:[0.5, 1, 0.5], scale: [1, 1.2, 1] }}
                  transition={{ repeat: Infinity, duration: organ.status === 'CRITICAL' ? 1 : 2, ease: "easeInOut" }}
                />
                
                {/* Ripple Effect for Critical States */}
                {organ.status === 'CRITICAL' && (
                  <motion.circle
                    cx={organ.cx} cy={organ.cy} r="4" fill="none" stroke={organ.color} strokeWidth="1.5"
                    animate={{ scale: [1, 3], opacity: [0.8, 0] }}
                    transition={{ repeat: Infinity, duration: 1.2, ease: "easeOut" }}
                  />
                )}

                {/* Status Labels */}
                <text 
                  x={isRightSide ? lx + 5 : lx - 5} y={ly + 3} 
                  fill={T.textPrimary} fontSize="9" fontFamily='"JetBrains Mono", monospace' 
                  fontWeight="600" textAnchor={isRightSide ? "start" : "end"}
                >
                  {organ.name}
                </text>
                <text 
                  x={isRightSide ? lx + 5 : lx - 5} y={ly + 13} 
                  fill={organ.color} fontSize="7" fontFamily='"JetBrains Mono", monospace' 
                  textAnchor={isRightSide ? "start" : "end"}
                >
                  [{organ.status}]
                </text>
              </g>
            );
          })}
        </svg>
      </Box>
    </Box>
  );
}