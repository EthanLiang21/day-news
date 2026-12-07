const fs=require('fs');
const html=fs.readFileSync('C:/Users/Administrator/WorkBuddy/automation-2026-11-20-13-38-24/每日重点资讯与行情日报_2026-12-07.html','utf8');
const m=html.match(/var\s+DATA=(\{.*?\});\s*\n/);
if(!m){console.error('DATA not found');process.exit(1)}
const DATA=eval('('+m[1]+')');
const p='src/data.json';
const d=JSON.parse(fs.readFileSync(p,'utf8'));
d.chartData=DATA;
fs.writeFileSync(p,JSON.stringify(d,null,1));
console.log('chartData keys:',Object.keys(DATA).join(','),'| points:',Object.values(DATA).map(x=>x.values.length).join('/'));
