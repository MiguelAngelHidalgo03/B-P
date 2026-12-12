(function(BP){'use strict';
function stats(rows){const amount=x=>Number(x.amount)||0;const inc=rows.filter(x=>x.type==='Ingresos').reduce((n,x)=>n+amount(x),0);const out=rows.filter(x=>x.type!=='Ingresos').reduce((n,x)=>n+amount(x),0);return {inc,out,net:inc-out};}
function monthly(rows,key){const [y,m]=key.split('-').map(Number);return Array.from({length:6},(_,i)=>{const d=new Date(y,m-1-5+i,1);const k=d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0');return {label:d.toLocaleDateString('es-ES',{month:'short'}),key:k,...stats(rows.filter(r=>r.date.startsWith(k)))};});}
BP.finance={stats,monthly};})(window.BP);
