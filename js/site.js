(function () {
  var toggle = document.querySelector("[data-nav-toggle]");
  var nav = document.querySelector("[data-nav]");
  if (toggle && nav) {
    toggle.addEventListener("click", function () {
      var open = nav.classList.toggle("is-open");
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
    });
  }

  var site = window.SITE || {};
  var ns = site.counterNamespace || "jadentrig-av-deck-repair";
  var host = site.counterHost || "https://abacus.jasoncameron.dev";
  var base = site.basePath || "/av-deck-balcony-repair";

  function counterKey(pathname) {
    var path = pathname || "/";
    if (path === base || path.indexOf(base + "/") === 0) {
      path = path.slice(base.length) || "/";
    }
    var trimmed = path.replace(/^\/+|\/+$/g, "");
    if (!trimmed) return "home";
    return trimmed
      .toLowerCase()
      .replace(/[^a-z0-9]+/g, "-")
      .replace(/^-|-$/g, "")
      .slice(0, 80);
  }

  function remember(key) {
    var storageKey = "avdeck_hit_" + key;
    try {
      if (sessionStorage.getItem(storageKey) === "1") return true;
      sessionStorage.setItem(storageKey, "1");
    } catch (err) {
      return false;
    }
    return false;
  }

  function hit(key) {
    var url = host + "/hit/" + ns + "/" + key;
    if (navigator.sendBeacon) {
      try {
        navigator.sendBeacon(url);
        return;
      } catch (err) {}
    }
    fetch(url, { method: "GET", mode: "cors", keepalive: true }).catch(function () {});
  }

  var hostname = window.location.hostname;
  if (hostname === "localhost" || hostname === "127.0.0.1") return;
  var key = counterKey(window.location.pathname);
  if (!key) return;
  if (!remember(key)) hit(key);
  if (key !== "all" && !remember("all")) hit("all");
})();
