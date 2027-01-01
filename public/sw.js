// Built by build.py. Keeps the calculators working offline in the installed app.
const CACHE = "pm-530245caaf";
const PRECACHE = ["/", "/offline", "/mortgage-calculator", "/home-affordability-calculator", "/auto-loan-calculator", "/personal-loan-calculator", "/credit-card-payoff-calculator", "/debt-to-income-calculator", "/paycheck-calculator", "/salary-to-hourly-calculator", "/401k-calculator", "/compound-interest-calculator", "/savings-goal-calculator", "/bmi-calculator", "/calorie-calculator", "/due-date-calculator", "/percentage-calculator", "/tip-calculator", "/age-calculator", "/gpa-calculator", "/assets/common.js?v=1973859b", "/assets/fonts/PublicSans-5-latin.woff2", "/assets/fonts/Archivo-0-latin.woff2", "/assets/states.js?v=eea6815e", "/assets/mortgage.js?v=0927bae5", "/assets/affordability.js?v=cba8d7d8", "/assets/auto.js?v=48ac1056", "/assets/personal-loan.js?v=e9f4a39b", "/assets/credit-card.js?v=838c1fde", "/assets/dti.js?v=483d58e9", "/assets/paycheck.js?v=cf6e1d89", "/assets/salary.js?v=dfb7554f", "/assets/k401.js?v=ea5bd953", "/assets/compound.js?v=fbc125b4", "/assets/savings-goal.js?v=509c7677", "/assets/bmi.js?v=5373219a", "/assets/calories.js?v=aebd4728", "/assets/due-date.js?v=80f79e2c", "/assets/percentage.js?v=20056f76", "/assets/tip.js?v=c2a0e6d6", "/assets/age.js?v=01cb3ec6", "/assets/gpa.js?v=ccc14d9b"];
self.addEventListener("install", (e) => {
  e.waitUntil(caches.open(CACHE).then((c) => c.addAll(PRECACHE)).then(() => self.skipWaiting()));
});
self.addEventListener("activate", (e) => {
  e.waitUntil(caches.keys().then((keys) => Promise.all(keys.filter((k) => k !== CACHE).map((k) => caches.delete(k))))
    .then(() => self.clients.claim()));
});
self.addEventListener("fetch", (e) => {
  const req = e.request;
  const url = new URL(req.url);
  // Ads, analytics and /api/geo always go to the network untouched.
  if (req.method !== "GET" || url.origin !== location.origin || url.pathname.startsWith("/api/")) return;
  if (req.mode === "navigate") {
    // Pages: the network first, so the app always shows the latest figures; the saved copy when offline.
    e.respondWith(fetch(req).then((res) => {
      if (res.ok) { const copy = res.clone(); caches.open(CACHE).then((c) => c.put(url.pathname, copy)); }
      return res;
    }).catch(() => caches.match(url.pathname).then((hit) => hit || caches.match("/offline"))));
    return;
  }
  if (url.pathname.startsWith("/assets/")) {
    // Scripts and fonts carry a content hash in their URL, so a saved copy never goes stale.
    e.respondWith(caches.match(req).then((hit) => hit || fetch(req).then((res) => {
      if (res.ok) { const copy = res.clone(); caches.open(CACHE).then((c) => c.put(req, copy)); }
      return res;
    })));
  }
});
