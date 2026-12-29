const all = s => [...document.querySelectorAll(s)];

// highlight the section being read
const tabs = all(".tabs a");
const spy = () => {
  let current;
  tabs.forEach(a => { if (document.querySelector(a.hash).getBoundingClientRect().top < 160) current = a; });
  tabs.forEach(a => a.classList.toggle("active", a === current));
};
addEventListener("scroll", spy, { passive: true });
spy();

// horizontal timeline: arrows and filter
const track = document.querySelector(".track"), prev = document.getElementById("prev"), next = document.getElementById("next");
const arrows = () => {
  prev.disabled = track.scrollLeft < 8;
  next.disabled = track.scrollLeft + track.clientWidth > track.scrollWidth - 8;
};
const move = dir => track.scrollBy({
  left: dir * Math.max(300, track.clientWidth * .7),
  behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth"
});
prev.onclick = () => move(-1);
next.onclick = () => move(1);
track.addEventListener("scroll", arrows, { passive: true });
addEventListener("resize", arrows);
arrows();
all(".filters button").forEach(button => button.onclick = () => {
  const kind = button.dataset.kind;
  all(".filters button").forEach(b => b.setAttribute("aria-pressed", b === button));
  all(".stop").forEach(el => { el.hidden = kind !== "all" && !el.classList.contains(kind); });
  track.scrollLeft = 0;
  arrows();
});

// blog search
document.getElementById("search").oninput = e => {
  const q = e.target.value.trim().toLowerCase();
  all("ul.cols li").forEach(li => { li.hidden = !li.textContent.toLowerCase().includes(q); li.classList.add("in"); });
  all(".group").forEach(g => { g.hidden = !g.querySelector("li:not([hidden])"); });
};

// fade cards in as they scroll into view
if ("IntersectionObserver" in window) {
  document.documentElement.classList.add("js");
  const seen = new IntersectionObserver(entries => entries.forEach(e => {
    if (e.isIntersecting) { e.target.classList.add("in"); seen.unobserve(e.target); }
  }));
  all(".card, .timeline article, .list li, ul.cols li, #awards li, #about li").forEach(el => { el.classList.add("reveal"); seen.observe(el); });
}

// header animation: gait-style signal traces with tracking markers
const canvas = document.getElementById("signals"), ctx = canvas.getContext("2d");
const still = matchMedia("(prefers-reduced-motion: reduce)").matches;
const traces = [["#0d9488", 1, 0], ["#2563eb", .75, 1.3], ["#7c3aed", .55, 2.6]];
let W, H, visible = true, running = false;
const size = () => {
  const r = devicePixelRatio || 1;
  W = canvas.clientWidth; H = canvas.clientHeight;
  canvas.width = W * r; canvas.height = H * r;
  ctx.setTransform(r, 0, 0, r, 0, 0);
};
const height = (x, t, amp, phase) => {
  const p = x / 150 - t + phase;
  return H - 125 - amp * 26 * (Math.sin(p) + .5 * Math.sin(2 * p + .8) + .22 * Math.sin(5 * p));
};
const draw = ms => {
  const t = ms / 1400;
  ctx.clearRect(0, 0, W, H);
  traces.forEach(([color, amp, phase], i) => {
    ctx.strokeStyle = ctx.fillStyle = color;
    ctx.globalAlpha = .34; ctx.lineWidth = 1.6;
    ctx.beginPath();
    for (let x = 0; x <= W; x += 4) ctx.lineTo(x, height(x, t, amp, phase));
    ctx.stroke();
    for (let x = 60 + i * 70; x < W; x += 230) {
      const y = height(x, t, amp, phase);
      ctx.globalAlpha = .16; ctx.beginPath(); ctx.arc(x, y, 10, 0, 7); ctx.fill();
      ctx.globalAlpha = .85; ctx.beginPath(); ctx.arc(x, y, 3, 0, 7); ctx.fill();
    }
  });
};
const loop = ms => { if (!visible) { running = false; return; } draw(ms); requestAnimationFrame(loop); };
const start = () => { if (!running && !still) { running = true; requestAnimationFrame(loop); } };
size(); draw(0); start();
addEventListener("resize", () => { size(); draw(performance.now()); });
if ("IntersectionObserver" in window) new IntersectionObserver(([e]) => { visible = e.isIntersecting; if (visible) start(); }).observe(canvas);

// photo tilts gently towards the pointer
const photo = document.querySelector(".photo");
if (!still) document.querySelector("header").onpointermove = e => {
  photo.style.transform = `perspective(900px) rotateY(${(e.clientX / innerWidth - .5) * 14}deg) rotateX(${(.5 - e.clientY / innerHeight) * 10}deg)`;
};
