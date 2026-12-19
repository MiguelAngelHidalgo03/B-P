/* Pure helpers shared by modules; no DOM or storage dependency. */
(function(BP){
'use strict';
const h = (value) => String(value ?? '').replace(/[&<>"']/g, (c) => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const dateISO = (d) => `${d.getFullYear()}-${String(d.getMonth()+1).padStart(2,'0')}-${String(d.getDate()).padStart(2,'0')}`;
const parseDate = (s) => {const [y,m,d]=String(s).split('-').map(Number);return new Date(y,m-1,d);};
const shiftDays = (d,n) => {const x=new Date(d.getFullYear(),d.getMonth(),d.getDate());x.setDate(x.getDate()+n);return x;};
const monthKey = (d) => dateISO(d).slice(0,7);
const cash = (n) => new Intl.NumberFormat('es-ES',{style:'currency',currency:'EUR',maximumFractionDigits:2}).format(Number(n)||0);
const readableDate = (s, opts={day:'numeric',month:'short'}) => parseDate(s).toLocaleDateString('es-ES',opts);
const uid = () => Math.random().toString(36).slice(2,9)+Date.now().toString(36);
const firstMonday = (d) => shiftDays(d,-(d.getDay()+6)%7);
const within = (value,a,b) => value>=a&&value<=b;
const clamp = (n,min,max) => Math.min(max,Math.max(min,n));
BP.utils=Object.freeze({h,dateISO,parseDate,shiftDays,monthKey,cash,readableDate,uid,firstMonday,within,clamp});
})(window.BP=window.BP||{});
