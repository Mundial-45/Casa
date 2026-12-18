// Caché independiente por instalación y versión. No afecta a otras aplicaciones del dominio.
const scope=self.registration.scope;
const prefix='mireforma:'+scope+':';
const version=prefix+'20261218-instalaciones-211';
const files=['./','index.html','manifest.json','icon-192.png','icon-512.png'];
self.addEventListener('install',event=>{
  event.waitUntil(caches.open(version).then(cache=>cache.addAll(
    files.map(file=>new Request(new URL(file,scope),{cache:'reload'}))
  )));
});
self.addEventListener('activate',event=>{
  event.waitUntil((async()=>{
    for(const key of await caches.keys())if(key.startsWith(prefix)&&key!==version)await caches.delete(key);
    await self.clients.claim();
  })());
});
self.addEventListener('fetch',event=>{
  const req=event.request;
  if(req.method!=='GET'||!req.url.startsWith(scope))return;
  const url=new URL(req.url);
  const page=req.mode==='navigate'&&['./','index.html'].some(p=>new URL(p,scope).pathname===url.pathname);
  const key=page?new URL('./',scope).href:req;
  event.respondWith((async()=>{
    const cache=await caches.open(version);
    try{
      const response=await fetch(req);
      if(response.ok&&response.status===200&&!response.redirected){
        try{await cache.put(key,response.clone())}catch{}
      }
      return response;
    }catch{
      return await cache.match(key)||Response.error();
    }
  })());
});
