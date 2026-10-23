// Each page holds every language the game has. Show one: #xx in the address
// wins, otherwise the first of the browser's languages that the page has
// (the phone's language on an iPhone), otherwise English. Without JavaScript
// all versions stay visible.
(function () {
  var root = document.documentElement;
  var langs = (root.getAttribute("data-langs") || "en").split(" ");
  var style = document.createElement("style");
  document.head.appendChild(style);
  root.classList.remove("nojs");
  root.classList.add("js");

  function norm(tag) {
    tag = (tag || "").toLowerCase().replace("_", "-");
    if (tag.indexOf("zh") === 0) return /hant|-tw|-hk|-mo/.test(tag) ? "zh-Hant" : "zh-Hans";
    var base = tag.split("-")[0];
    if (base === "in") base = "id";
    return langs.indexOf(base) >= 0 ? base : null;
  }

  function pick() {
    var h = norm(decodeURIComponent((location.hash || "").slice(1)));
    if (h) return h;
    var list = navigator.languages && navigator.languages.length ? navigator.languages : [navigator.language];
    for (var i = 0; i < list.length; i++) {
      var l = norm(list[i]);
      if (l) return l;
    }
    return "en";
  }

  function apply(lang) {
    style.textContent = '[data-lang]:not([data-lang="' + lang + '"]){display:none!important}';
    root.lang = lang;
    var title = root.getAttribute("data-title-" + lang);
    if (title) document.title = title;
    var select = document.getElementById("lang");
    if (select) select.value = lang;
    var links = document.querySelectorAll("a[data-keep-lang]");
    for (var j = 0; j < links.length; j++)
      links[j].href = links[j].getAttribute("href").split("#")[0] + "#" + lang;
  }

  apply(pick());
  document.addEventListener("DOMContentLoaded", function () {
    apply(pick());
    var select = document.getElementById("lang");
    if (select) select.addEventListener("change", function () {
      history.replaceState(null, "", "#" + this.value);
      apply(this.value);
    });
  });
  window.addEventListener("hashchange", function () { apply(pick()); });
})();
