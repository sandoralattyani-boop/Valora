const ROOT=new URL('./',self.location.href).href;
const PREFIX='valora-shell-'+ROOT+'-';
const CACHE=PREFIX+'v0.8.10';
const FILES=['./index.html','./manifest.webmanifest','./icon-192.png','./icon-512.png','./icon-maskable.png'].map(x=>new URL(x,ROOT).href);
self.addEventListener('install',e=>e.waitUntil(caches.open(CACHE).then(c=>c.addAll(FILES))));
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(keys=>Promise.all(keys.filter(k=>k.startsWith(PREFIX)&&k!==CACHE).map(k=>caches.delete(k)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{const u=new URL(e.request.url);if(e.request.method!=='GET'||u.origin!==self.location.origin||!u.href.startsWith(ROOT))return;
if(e.request.mode==='navigate'){if(![new URL(ROOT).pathname,new URL('index.html',ROOT).pathname].includes(u.pathname))return;e.respondWith((async()=>{try{const response=await fetch(e.request,{cache:'no-cache'});if(response.ok){const c=await caches.open(CACHE);await c.put(new URL('index.html',ROOT).href,response.clone());}return response;}catch(err){return (await caches.match(new URL('index.html',ROOT).href))||Response.error();}})());return;}
if(FILES.includes(u.href))e.respondWith((async()=>{const hit=await caches.match(e.request);return hit||fetch(e.request);})());});

self.addEventListener('message',e=>{if(e.data?.type==='VALORA_SKIP_WAITING')e.waitUntil(self.skipWaiting());});
