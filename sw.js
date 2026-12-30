// Con señal trae siempre la última versión; sin señal (o si tarda más de 3 s) usa la guardada.
const C='guia-austral',F=['./','datos.bin','manifest.webmanifest','icon-192.png','icon-512.png','icon-180.png','cueva.html'];
self.addEventListener('install',e=>e.waitUntil(caches.open(C).then(c=>c.addAll(F)).then(()=>self.skipWaiting())));
self.addEventListener('activate',e=>e.waitUntil(self.clients.claim()));
self.addEventListener('fetch',e=>{
  const u=new URL(e.request.url);
  if(e.request.method!=='GET'||u.origin!==location.origin)return;
  if(u.pathname.endsWith('version.txt'))return;
  const k=u.pathname.endsWith('/cueva.html')?'cueva.html':e.request.mode==='navigate'?'./':e.request;
  const net=(async()=>{const r=await fetch(e.request,{cache:'no-cache'});if(r.ok)await(await caches.open(C)).put(k,r.clone());return r})();
  e.waitUntil(net.catch(()=>{}));
  e.respondWith((async()=>{
    const old=await(await caches.open(C)).match(k);
    if(!old)return net;
    return Promise.race([net.then(r=>r.ok?r:old).catch(()=>old),new Promise(s=>setTimeout(()=>s(old),3000))]);
  })());
});
