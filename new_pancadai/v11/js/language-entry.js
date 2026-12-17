/* Static mirror fallback. Production entry URLs redirect at the edge. */
(function () {
  'use strict';
  var current = new URL(window.location.href);
  var lang = current.searchParams.get('lang');
  var base = new URL(document.currentScript.src);
  var dest = new URL(lang === 'zh' ? '../zh.html' : lang === 'ja' ? '../jp/' : '../en/product.html',base);
  if (['en','zh','ja'].indexOf(lang) !== -1) current.searchParams.delete('lang');
  dest.search = current.search;
  dest.hash = current.hash;
  window.location.replace(dest.href);
})();
