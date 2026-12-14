const ROOT=new URL('./',self.location.href).href;
const PREFIX='valora-shell-'+ROOT+'-';
const CACHE=PREFIX+'v0.9.13-cloud';
const FILES=['./index.html','./manifest.webmanifest','./icon-192.png','./icon-512.png','./icon-maskable.png'].map(x=>new URL(x,ROOT).href);
self.addEventListener('install',e=>e.waitUntil(caches.open(CACHE).then(c=>c.addAll(FILES.map(url=>new Request(url,{cache:"reload"}))))));
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(keys=>Promise.all(keys.filter(k=>k.startsWith(PREFIX)&&k!==CACHE).map(k=>caches.delete(k)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{const u=new URL(e.request.url);if(e.request.method!=='GET'||u.origin!==self.location.origin||!u.href.startsWith(ROOT))return;
if(e.request.mode==='navigate'){if(![new URL(ROOT).pathname,new URL('index.html',ROOT).pathname].includes(u.pathname))return;e.respondWith((async()=>{try{const response=await fetch(e.request,{cache:'no-cache'});if(response.ok){const c=await caches.open(CACHE);await c.put(new URL('index.html',ROOT).href,response.clone());}return response;}catch(err){return (await caches.match(new URL('index.html',ROOT).href))||Response.error();}})());return;}
if(FILES.includes(u.href))e.respondWith((async()=>{const hit=await caches.match(e.request);return hit||fetch(e.request);})());});

self.addEventListener('message',e=>{if(e.data?.type==='VALORA_SKIP_WAITING')e.waitUntil(self.skipWaiting());});

self.addEventListener('push',e=>{let p={};try{p=e.data?.json()||{}}catch{}const target=['daily','weekly','monthly','quarterly','annual','bill','test'].includes(p.target)?p.target:'monthly',period=/^20\d\d-\d\d(?:-\d\d)?$/.test(p.period||'')?p.period:'';e.waitUntil(self.registration.showNotification(String(p.title||'VALORA').slice(0,120),{body:String(p.body||'').slice(0,240),icon:new URL('icon-192.png',ROOT).href,badge:new URL('icon-192.png',ROOT).href,tag:String(p.tag||'valora-reminder').slice(0,90),data:{target,period}}));});
self.addEventListener('notificationclick',e=>{e.notification.close();const d=e.notification.data||{},u=new URL(ROOT),target=['daily','weekly','monthly','quarterly','annual','bill','test'].includes(d.target)?d.target:'monthly';if(target!=='test'){u.searchParams.set('reminder',target);if(/^20\d\d-\d\d(?:-\d\d)?$/.test(d.period||''))u.searchParams.set('period',d.period);}e.waitUntil((async()=>{const clients=await self.clients.matchAll({type:'window',includeUncontrolled:true}),client=clients.find(c=>{const p=new URL(c.url);return p.origin===u.origin&&[new URL(ROOT).pathname,new URL('index.html',ROOT).pathname].includes(p.pathname)});if(client){await client.focus();if(target!=='test')client.postMessage({type:'VALORA_REMINDER_OPEN',target,period:d.period||''});}else await self.clients.openWindow(u.href);})());});
