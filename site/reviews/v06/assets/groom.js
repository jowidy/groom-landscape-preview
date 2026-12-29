document.querySelectorAll("[data-concepts]").forEach((section) => {
  const picker = section.querySelector(".concept-picker");
  const buttons = Array.from(picker.querySelectorAll("[data-concept]"));
  const panels = Array.from(section.querySelectorAll("[data-panel]"));

  picker.hidden = false;
  section.addEventListener("click", (event) => {
    const selected = event.target.closest("[data-concept]");
    if (!selected || selected.getAttribute("aria-pressed") === "true") return;

    buttons.forEach((button) => {
      button.setAttribute("aria-pressed", String(button === selected));
    });
    panels.forEach((panel) => {
      const active = panel.dataset.panel === selected.dataset.concept;
      panel.hidden = !active;
      panel.classList.toggle("is-new", active);
    });
  });
});

document.querySelectorAll(".mobile-nav").forEach((menu) => {
  const button = menu.querySelector("button");
  const nav = menu.querySelector("nav");
  nav.hidden = true;
  button.hidden = false;

  function setOpen(open) {
    nav.hidden = !open;
    button.setAttribute("aria-expanded", String(open));
  }

  button.addEventListener("click", () => setOpen(nav.hidden));
  menu.addEventListener("click", (event) => {
    if (event.target.closest("nav a")) setOpen(false);
  });
  menu.addEventListener("keydown", (event) => {
    if (event.key === "Escape" && !nav.hidden) {
      event.preventDefault();
      setOpen(false);
      button.focus();
    }
  });
});

if (window.matchMedia("(prefers-reduced-motion: no-preference)").matches) {
  const hero = document.querySelector(".home-hero");
  const image = hero?.querySelector(".hero-visual img");
  if (image && !window.location.hash) {
    const revealLight = () => hero.classList.add("has-light");
    if (image.complete && image.naturalWidth) {
      revealLight();
    } else {
      image.addEventListener("load", revealLight, { once: true });
    }
  }

  const entranceTargets = [...document.querySelectorAll(".project-steps, .about-portrait, .area-oak, .about-section, .estimate-section")];
  if (typeof IntersectionObserver === "function") {
    const entranceObserver = new IntersectionObserver((entries, observer) => {
      entries.forEach(({ target, isIntersecting }) => {
        if (!isIntersecting) return;
        target.classList.add("has-entered");
        observer.unobserve(target);
      });
    }, { rootMargin: "0px 0px -10% 0px" });
    entranceTargets.forEach((element) => entranceObserver.observe(element));
  } else {
    // Low-cost fallback for browsers without IntersectionObserver.
    let pending = entranceTargets;
    let scheduled = false;
    const revealVisible = () => {
      pending = pending.filter((element) => {
        const bounds = element.getBoundingClientRect();
        if (bounds.top > window.innerHeight * 0.9 || bounds.bottom < 0) return true;
        element.classList.add("has-entered");
        return false;
      });
      if (!pending.length) window.removeEventListener("scroll", onScroll);
    };
    const onScroll = () => {
      if (scheduled) return;
      scheduled = true;
      requestAnimationFrame(() => { scheduled = false; revealVisible(); });
    };
    window.addEventListener("scroll", onScroll, { passive: true });
    revealVisible();
  }
}

// Motion is decorative. Keep the poster until playback begins, and never play audio.
const heroVideo = document.querySelector("#hero-video");
const heroVideoControl = document.querySelector(".hero-video-control");
if (heroVideo && heroVideoControl) {
  heroVideo.muted = true;
  const reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)");
  const wideScreen = window.matchMedia("(min-width: 48rem)");
  const saveData = Boolean(navigator.connection?.saveData);
  const setPlaying = (playing) => {
    heroVideo.classList.toggle("is-playing", playing);
    heroVideoControl.textContent = playing ? "Pause video" : "Play video";
    heroVideoControl.setAttribute("aria-label", playing ? "Pause background video" : "Play background video");
  };
  heroVideo.addEventListener("playing", () => setPlaying(true));
  heroVideo.addEventListener("pause", () => setPlaying(false));
  heroVideo.addEventListener("error", () => setPlaying(false));
  const play = () => { heroVideo.muted = true; heroVideo.play().catch(() => setPlaying(false)); };
  heroVideoControl.addEventListener("click", () => {
    if (heroVideo.paused) play(); else heroVideo.pause();
  });
  if (!reducedMotion.matches && wideScreen.matches && !saveData && document.visibilityState === "visible") play();
  document.addEventListener("visibilitychange", () => {
    if (document.visibilityState !== "visible" && !heroVideo.paused) heroVideo.pause();
  });
  reducedMotion.addEventListener("change", () => {
    if (reducedMotion.matches && !heroVideo.paused) heroVideo.pause();
  });
}
