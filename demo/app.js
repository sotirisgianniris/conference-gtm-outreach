(() => {
  const stages = [
    ['founders at the festival', 10000, '10,000+', "By the organiser's count, more than 10,000 founders attended."],
    ['connection requests sent', 433, '433', 'LinkedIn connection requests to attendees, sent around the event.'],
    ['requests accepted', 259, '259', '59.8% accepted: the shared event made the request relevant.'],
    ['clients closed', 2, '2', 'One healthtech company and one cybersecurity company signed.']
  ];
  const el = document.getElementById('stages');
  // Log scale so 2 and 10,000 are both visible.
  const w = v => (Math.log10(v + 1) / Math.log10(10001)) * 100;
  el.innerHTML = stages.map(([name, v, shown, note], i) => `<li class="stage" tabindex="0" style="--w:${w(v)}%;--i:${i}">
      <span class="stage-bar"><span></span></span>
      <span class="stage-head"><b>${shown}</b><span>${name}</span></span>
      <span class="stage-note">${note}</span>
    </li>`).join('');
  const io = new IntersectionObserver(entries => entries.forEach(e => {
    if (e.isIntersecting) { el.classList.add('is-in'); io.disconnect(); }
  }), { threshold: 0.3 });
  io.observe(el);
})();
