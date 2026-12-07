// Slide navigation: arrows, space, PageUp/PageDown, Home/End; N toggles notes, F full screen.
// The slide number lives in the URL hash so a reload or a shared link lands on the same slide.
(() => {
  const slides = [...document.querySelectorAll(".slide")];
  const pos = document.getElementById("pos");
  const view = document.createElement("div");
  view.id = "noteview";
  document.querySelector(".bar").before(view);
  let i = Math.min(Math.max(parseInt(location.hash.slice(1), 10) || 1, 1), slides.length) - 1;
  const show = (n) => {
    i = Math.min(Math.max(n, 0), slides.length - 1);
    slides.forEach((s, k) => s.classList.toggle("on", k === i));
    pos.textContent = `${i + 1} / ${slides.length}`;
    view.textContent = slides[i].querySelector(".note").textContent || "(no notes)";
    history.replaceState(null, "", `#${i + 1}`);
  };
  const notes = () => document.body.classList.toggle("notes-on");
  const full = () => (document.fullscreenElement ? document.exitFullscreen() : document.documentElement.requestFullscreen());
  document.getElementById("prev").onclick = () => show(i - 1);
  document.getElementById("next").onclick = () => show(i + 1);
  document.getElementById("notes").onclick = notes;
  document.getElementById("full").onclick = full;
  document.addEventListener("keydown", (ev) => {
    const k = ev.key;
    if (["ArrowRight", "PageDown", " "].includes(k)) { ev.preventDefault(); show(i + 1); }
    else if (["ArrowLeft", "PageUp"].includes(k)) { ev.preventDefault(); show(i - 1); }
    else if (k === "Home") show(0);
    else if (k === "End") show(slides.length - 1);
    else if (k === "n" || k === "N") notes();
    else if (k === "f" || k === "F") full();
  });
  show(i);
  // ?check: list slides whose content overflows, for the build's layout check (make.sh).
  if (location.search.includes("check")) {
    const bad = slides.filter((s) => {
      s.classList.add("on");
      const inner = s.querySelector(".in");
      const over = inner.scrollHeight > inner.clientHeight + 1 || inner.scrollWidth > inner.clientWidth + 1
        || [...inner.querySelectorAll("pre, .cols > div, .flow")].some((el) => el.scrollWidth > el.clientWidth + 1
          || el.getBoundingClientRect().bottom > s.querySelector("footer").getBoundingClientRect().top);
      s.classList.remove("on");
      return over;
    }).map((s) => s.dataset.n);
    document.body.dataset.overflow = bad.join(",") || "none";
    show(i);
  }
})();
