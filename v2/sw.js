// Version 2. Sparar appen i telefonen så att den startar även utan nät.
// Hämtar ny version när nätet svarar inom 3 sekunder, annars startar appen direkt från telefonen.
const C='skyddsrum2-23';
self.addEventListener('install',e=>{e.waitUntil(caches.open(C).then(c=>c.addAll(['./','index.html','manifest.webmanifest','icon-192.png','ai-config.js','i18n.js'])));self.skipWaiting()});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==C&&x.startsWith('skyddsrum2-')).map(x=>caches.delete(x)))));self.clients.claim()});
self.addEventListener('fetch',e=>{const u=new URL(e.request.url);if(e.request.method!=='GET'||u.origin!==location.origin)return;
 const key=e.request.url.split('?')[0];
 // no-cache: fråga alltid GitHub om filen har ändrats, annars kan telefonen visa en gammal version i upp till 10 minuter
 const net=fetch(new Request(e.request.url,{cache:'no-cache',credentials:'same-origin'})).then(r=>{if(r.ok){const cp=r.clone();caches.open(C).then(c=>c.put(key,cp))}return r});
 e.waitUntil(net.catch(()=>{}));
 const cached=()=>caches.match(key).then(r=>r||caches.match('index.html'));
 // nätet först, men vänta högst 3 sekunder om det finns en sparad kopia
 e.respondWith(new Promise(res=>{let done=false;const ok=r=>{if(!done&&r){done=true;res(r)}};
  const t=setTimeout(()=>caches.match(key).then(ok),3000);
  net.then(r=>{clearTimeout(t);ok(r)}).catch(()=>{clearTimeout(t);cached().then(r=>ok(r||Response.error()))})}))});
