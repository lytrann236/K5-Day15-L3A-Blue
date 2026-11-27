const fs = require('fs');
const h = fs.readFileSync('C:/Users/LENOVO/AppData/Local/Temp/opencode/nexus-inner.js', 'utf8');
console.log('Guardrail check:', h.includes("'guarded'") === false);
console.log('Guardrail blocked:', h.includes('guard.blocked'));
console.log('Deterministic engine:', h.includes('mulberry32') && h.includes('buildSeries') && h.includes('ENGINE.confidence'));
console.log('Human-in-loop:', h.includes('logAction') && h.includes('audit'));
console.log('Deterministic seed:', h.includes('hashSeed'));