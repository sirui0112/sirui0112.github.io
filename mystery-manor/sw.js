/* Mystery Manor Service Worker
 *
 * BUILD 由 build.py 自动写入（index.html 的内容哈希），内容一变缓存名就变，
 * 旧缓存在 activate 时清掉。
 */
const BUILD = "f0c830987e79";
const CACHE = "mystery-manor-" + BUILD;

const SHELL = [
  "./", "./index.html", "./manifest.json",
  "./icon-180.png", "./icon-192.png", "./icon-512.png"
];

self.addEventListener("install", function(e){
  e.waitUntil(
    caches.open(CACHE)
      .then(function(c){ return c.addAll(SHELL); })
      .then(function(){ return self.skipWaiting(); })
  );
});

self.addEventListener("activate", function(e){
  e.waitUntil(
    caches.keys()
      .then(function(keys){
        return Promise.all(keys.filter(function(k){ return k.indexOf("mystery-manor-") === 0 && k !== CACHE; })
                               .map(function(k){ return caches.delete(k); }));
      })
      .then(function(){ return self.clients.claim(); })
  );
});

/* 页面本体网络优先：联网时永远是最新版，断网退回缓存 */
function networkFirst(req){
  var timeout = new Promise(function(res){ setTimeout(function(){ res(null); }, 3500); });
  /* no-cache：每次都带 ETag 问服务器。GitHub Pages 给页面 max-age=600，
     不加这个的话发布后 10 分钟内拿到的可能还是浏览器缓存里的旧页面 */
  var net = fetch(req, {cache:"no-cache"}).then(function(r){
    var copy = r.clone();
    caches.open(CACHE).then(function(c){ c.put(req, copy); });
    return r;
  })["catch"](function(){ return null; });
  return Promise.race([net, timeout]).then(function(r){
    if(r) return r;
    return caches.match(req).then(function(hit){ return hit || caches.match("./index.html"); });
  });
}

function cacheFirst(req){
  return caches.match(req).then(function(hit){ return hit || fetch(req); });
}

self.addEventListener("fetch", function(e){
  var req = e.request;
  if(req.method !== "GET") return;
  var url = new URL(req.url);
  if(url.origin !== self.location.origin) return;
  if(req.mode === "navigate" || url.pathname.slice(-5) === ".html"){
    e.respondWith(networkFirst(req));
  } else {
    e.respondWith(cacheFirst(req));
  }
});
