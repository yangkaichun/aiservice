/* ============================================================
   PANCREASaver 助胰見® — 多語言框架 (i18n)
   首頁自動導向：language-entry.js；頁面介面語言依 zh/en/jp 路徑決定
   手動切換：記住使用者選擇，並導向對應語言首頁
   字典：window.PANCAD_I18N = { zh: {...}, en: {...}, ja: {...} }
   標記：data-i18n（文字）/ data-i18n-html（含 HTML）/ data-i18n-ph（placeholder）
   ============================================================ */
(function () {
  'use strict';
  var LANG_KEY = 'pancad-lang';
  var SUPPORTED = ['zh', 'en', 'ja'];
  var NAMES = { zh: 'TW', en: 'EN', ja: 'JP' };

  function detect() {
    /* v11.2.44：主站強制中文——路徑無 en/jp 段即 zh（不受 localStorage/瀏覽器語言影響；
       zh-only 深耕計畫連結依 html[lang=zh-TW] 顯示——避免被舊 localStorage 切成英文而隱藏）
       子目錄語言版優先：掃描路徑任一段為 en/jp（支援 GH Pages 子路徑 /new_pancadai/v11/en/ 與 CF 根域 /en/） */
    var p = (window.location.pathname || '');
    var segs = p.split('/').filter(Boolean);
    var hasLang = false;
    for (var k = 0; k < segs.length; k++) {
      if (segs[k] === 'en') { return 'en'; }
      if (segs[k] === 'jp') { return 'ja'; }
    }
    return 'zh'; // 主站＝中文版（英文/日文使用者請用右上角語言切換）
  }

  /* Keep readers on the same localized story or news list when possible. */
  function langRedirect(target) {
    if (detect() === target) return null;
    // The research pages share stable section IDs in each language.
    var page = window.location.pathname.match(/\/(publications|about)(\.html)?$/);
    if (page) {
      var base = detect() === 'zh' ? '' : '../';
      var folder = target === 'zh' ? '' : target === 'ja' ? 'jp/' : 'en/';
      var hash = window.location.hash;
      var section = hash && document.getElementById(hash.slice(1));
      return base + folder + page[1] + (page[2] || '') + (section ? hash : '');
    }
    if (/\/(news|duns-registered)(?:\.html)?$/.test(window.location.pathname)) {
      var code = target === 'zh' ? 'zh-TW' : target;
      var link = document.querySelector('link[rel="alternate"][hreflang="' + code + '"]');
      if (link) return link.href;
    }
    if (target === 'ja') return 'https://www.pancad.ai/jp/';
    if (target === 'zh') return 'https://www.pancad.ai/zh';
    return 'https://www.pancad.ai/en/product';
  }

  function apply(lang) {
    var dict = (window.PANCAD_I18N || {})[lang] || {};
    document.documentElement.lang = lang === 'zh' ? 'zh-TW' : lang;
    if (dict.meta_title) document.title = dict.meta_title;
    var md = document.querySelector('meta[name="description"]');
    if (md && dict.meta_desc) md.setAttribute('content', dict.meta_desc);
    var og = document.querySelector('meta[property="og:title"]');
    if (og && dict.meta_title) og.setAttribute('content', dict.meta_title);

    document.querySelectorAll('[data-i18n]').forEach(function (el) {
      var k = el.getAttribute('data-i18n');
      if (dict[k] !== undefined) el.textContent = dict[k];
    });
    document.querySelectorAll('[data-i18n-html]').forEach(function (el) {
      var k = el.getAttribute('data-i18n-html');
      if (dict[k] !== undefined) el.innerHTML = dict[k];
    });
    document.querySelectorAll('[data-i18n-ph]').forEach(function (el) {
      var k = el.getAttribute('data-i18n-ph');
      if (dict[k] !== undefined) el.setAttribute('placeholder', dict[k]);
    });
    document.querySelectorAll('[data-lang]').forEach(function (b) {
      b.classList.toggle('active', b.getAttribute('data-lang') === lang);
      b.setAttribute('aria-pressed', b.getAttribute('data-lang') === lang ? 'true' : 'false');
    });
    var btn = document.getElementById('langBtn');
    if (btn) {
      btn.textContent = NAMES[lang] + ' ▾';
      btn.setAttribute('aria-expanded', 'false');
      btn.setAttribute('aria-controls', 'langMenu');
    }
    try { localStorage.setItem(LANG_KEY, lang); } catch (e) {}
    /* 通知外部（背景池切換等） */
    try { window.dispatchEvent(new CustomEvent('langchange')); } catch (e) {}
  }

  function current() { return document.documentElement.lang || detect(); }

  function init() {
    apply(detect());
    document.querySelectorAll('[data-lang]').forEach(function (b) {
      b.addEventListener('click', function () {
        var target = b.getAttribute('data-lang');
        var redir = langRedirect(target);
        if (redir) { window.location.href = redir; return; }
        apply(target);
        var menu = document.getElementById('langMenu');
        if (menu) menu.classList.remove('open');
      });
    });
    var btn = document.getElementById('langBtn');
    var menu = document.getElementById('langMenu');
    if (btn && menu) {
      menu.setAttribute('aria-hidden', 'true');
      btn.setAttribute('aria-expanded', 'false');
      btn.addEventListener('click', function (e) {
        e.stopPropagation();
        var open = !menu.classList.contains('open');
        menu.classList.toggle('open', open);
        menu.setAttribute('aria-hidden', String(!open));
        btn.setAttribute('aria-expanded', String(open));
        if (open) {
          var first = menu.querySelector('[data-lang]');
          if (first) first.focus();
        }
      });
      document.addEventListener('click', function () {
        menu.classList.remove('open');
        menu.setAttribute('aria-hidden', 'true');
        btn.setAttribute('aria-expanded', 'false');
      });
      document.addEventListener('keydown', function (e) {
        if (e.key === 'Escape' && menu.classList.contains('open')) {
          menu.classList.remove('open');
          menu.setAttribute('aria-hidden', 'true');
          btn.setAttribute('aria-expanded', 'false');
          btn.focus();
        }
      });
    }
  }

  window.PANCAD_I18N = window.PANCAD_I18N || {};
  window.PANCAD_LANG = { apply: apply, current: current };
  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else { init(); }
})();
