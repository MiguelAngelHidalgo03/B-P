(function(BP){'use strict';
const elapsed=(timer,now=Date.now())=>Math.max(0,Math.min(now,timer.end)-timer.start);
function stage(t){if(!t)return 4;const ratio=t.focusMode==='stopwatch'?elapsed(t)/3600000:elapsed(t)/Math.max(1,t.end-t.start);return Math.min(4,Math.floor(ratio*4)+1);}
function format(ms){const n=Math.max(0,Math.ceil(ms/1000));return [Math.floor(n/3600),Math.floor(n%3600/60),n%60].map(x=>String(x).padStart(2,'0')).join(':');}
function segments(start,end){const out=[];while(start<end){const d=new Date(start);const boundary=new Date(d.getFullYear(),d.getMonth(),d.getDate()+1).getTime();const stop=Math.min(end,boundary);const date=d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0');out.push({date,minutes:Math.round((stop-start)/600)/100});start=stop;}return out;}
BP.study={elapsed,stage,format,segments};})(window.BP);
