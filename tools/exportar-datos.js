/* Abrir la versión antigua, F12 > Consola, ejecutar el contenido de este archivo. */
(() => {
  const keys=['nuestro-rincon-v3','rincon-profile','rincon-theme','rincon-companion-position'];
  const entries=Object.fromEntries(keys.map(key=>[key,localStorage.getItem(key)]));
  if(!entries['nuestro-rincon-v3']){alert('No hay datos de Bigotes & Plumas en esta dirección del navegador.');return;}
  const file=new Blob([JSON.stringify({format:'bigotes-plumas-local-v1',exportedAt:new Date().toISOString(),entries},null,2)],{type:'application/json'});
  const url=URL.createObjectURL(file),a=document.createElement('a');a.href=url;a.download='bigotes-plumas-copia-'+new Date().toISOString().slice(0,10)+'.json';a.click();setTimeout(()=>URL.revokeObjectURL(url),1000);
})();
