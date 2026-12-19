/* Abrir la versión nueva, cerrar otras pestañas de Bigotes & Plumas, F12 > Consola. Ejecutar este archivo. */
(() => {
  const keys=['nuestro-rincon-v3','rincon-profile','rincon-theme','rincon-companion-position'];
  const input=document.createElement('input');input.type='file';input.accept='.json,application/json';
  input.addEventListener('change',async()=>{
    const file=input.files[0];if(!file)return;
    try{
      const backup=JSON.parse(await file.text()),entries=backup.entries;
      if(backup.format!=='bigotes-plumas-local-v1'||!entries||!keys.every(k=>entries[k]===null||typeof entries[k]==='string'))throw Error('Formato de copia no reconocido.');
      const data=JSON.parse(entries[keys[0]]);
      if(!data?.v3||!Array.isArray(data.tasks)||!Array.isArray(data.media)||!data.money||!data.study||!data.garden||!data.pet)throw Error('Datos incompletos o de una versión no compatible.');
      if(!confirm('¿Restaurar esta copia y reemplazar los datos locales de esta dirección?'))return;
      const before=Object.fromEntries(keys.map(k=>[k,localStorage.getItem(k)]));
      try{for(const k of keys){if(entries[k]===null)localStorage.removeItem(k);else localStorage.setItem(k,entries[k]);}}
      catch(err){for(const k of keys){try{if(before[k]===null)localStorage.removeItem(k);else localStorage.setItem(k,before[k]);}catch{}}throw err;}
      location.reload();
    }catch(err){alert('No se pudo restaurar: '+err.message);}
  },{once:true});input.click();
})();
