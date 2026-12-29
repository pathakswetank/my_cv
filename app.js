const all = s => [...document.querySelectorAll(s)];

// highlight the menu item for the section being read
const tabs = all("nav a");
const spy = () => {
  let current;
  tabs.forEach(a => { if (document.querySelector(a.hash).getBoundingClientRect().top < innerHeight * .35) current = a; });
  tabs.forEach(a => a.classList.toggle("active", a === current));
};
addEventListener("scroll", spy, { passive: true });
spy();

// horizontal timeline: arrows and filter
const track = document.querySelector(".track"), prev = document.getElementById("prev"), next = document.getElementById("next");
const wrap = track.parentElement;
const arrows = () => {
  const start = track.scrollLeft < 8, end = track.scrollLeft + track.clientWidth > track.scrollWidth - 8;
  prev.disabled = start;
  next.disabled = end;
  wrap.dataset.start = start;
  wrap.dataset.end = end;
};
// show each year once: later entries of the same year hide their label
const years = () => {
  let last;
  all(".stop:not([hidden])").forEach(el => { el.querySelector(".yr").classList.toggle("same", el.dataset.year === last); last = el.dataset.year; });
};
// drag the timeline with a mouse
let drag;
track.addEventListener("pointerdown", e => { if (e.pointerType === "mouse" && e.button === 0) drag = { x: e.clientX, left: track.scrollLeft, moved: false }; });
addEventListener("pointermove", e => {
  if (!drag) return;
  if (Math.abs(e.clientX - drag.x) > 4) { drag.moved = true; track.classList.add("drag"); }
  if (drag.moved) track.scrollLeft = drag.left - (e.clientX - drag.x);
});
addEventListener("pointerup", () => { drag = null; track.classList.remove("drag"); });
const move = dir => track.scrollBy({
  left: dir * Math.max(260, track.clientWidth * .7),
  behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth"
});
prev.onclick = () => move(-1);
next.onclick = () => move(1);
track.addEventListener("scroll", arrows, { passive: true });
addEventListener("resize", arrows);
arrows();
years();
all(".filters button").forEach(button => button.onclick = () => {
  const kind = button.dataset.kind;
  all(".filters button").forEach(b => b.setAttribute("aria-pressed", b === button));
  all(".stop").forEach(el => { el.hidden = kind !== "all" && !el.classList.contains(kind); });
  track.scrollLeft = 0;
  years();
  arrows();
});

// article and blog search
document.getElementById("search").oninput = e => {
  const q = e.target.value.trim().toLowerCase();
  all("ul.cols li").forEach(li => { li.hidden = !li.textContent.toLowerCase().includes(q); });
  all(".group").forEach(g => { g.hidden = !g.querySelector("li:not([hidden])"); });
};

document.getElementById("pdf").onclick = () => window.print();
