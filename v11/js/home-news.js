/* One active headline. The inactive rows reserve enough space for the longest one. */
(function () {
  'use strict';
  const motion = window.matchMedia('(prefers-reduced-motion: reduce)');
  document.querySelectorAll('.pc-latest').forEach(section => {
    const items = [...section.querySelectorAll('.pc-stories > li')];
    if (items.length < 2) return;
    let index = 0, timer;
    function step() {
      const past = items[index];
      index = (index + 1) % items.length;
      const next = items[index];
      const focused = past.contains(document.activeElement);
      next.removeAttribute('inert');
      next.removeAttribute('aria-hidden');
      if (focused) next.querySelector('a').focus({preventScroll:true});
      past.setAttribute('inert','');
      past.setAttribute('aria-hidden','true');
      if (motion.matches || !next.animate) return;
      const options = {duration:380, easing:'cubic-bezier(.25,.75,.3,1)'};
      const frame = y => ({transform:'translateY(' + y + '%)', visibility:'visible'});
      past.animate([frame(0),frame(-100)],options);
      next.animate([frame(100),frame(0)],options);
    }
    function schedule() {
      window.clearInterval(timer);
      if (!document.hidden && !section.closest('[hidden]')) timer = window.setInterval(step,5000);
    }
    section.addEventListener('news-layout',schedule);
    document.addEventListener('visibilitychange',schedule);
    window.addEventListener('pageshow',schedule);
    window.addEventListener('pagehide',() => window.clearInterval(timer));
    schedule();
  });
})();
