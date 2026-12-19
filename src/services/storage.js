/* Local data repository. Same key as V3–V27; no backend or automatic reset. */
(function(BP){
'use strict';
const key='nuestro-rincon-v3';
const initial=()=>({tasks:[],events:[],expenses:[],groceries:[],money:{maria:{liquid:0,saved:0,goal:0,investments:[]},miguel:{liquid:0,saved:0,goal:0,investments:[]}},media:[],plans:[]});
const valid=value=>Boolean(value && typeof value==='object' && Array.isArray(value.tasks) && value.money && Array.isArray(value.media));
function load(storage=window.localStorage){
  const raw=storage.getItem(key);
  if(raw===null || raw==='')return initial();
  const parsed=JSON.parse(raw);
  if(!valid(parsed))throw Error('Formato de datos no reconocido');
  return parsed;
}
function save(data,storage=window.localStorage){
  if(!valid(data))throw Error('Formato de datos no reconocido');
  storage.setItem(key,JSON.stringify(data));
}
BP.storage=Object.freeze({key,initial,valid,load,save});
})(window.BP=window.BP||{});
