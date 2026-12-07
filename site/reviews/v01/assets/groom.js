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

document.querySelectorAll("[data-estimate]").forEach((form) => {
  const status = form.querySelector(".form-status");

  form.addEventListener("submit", (event) => {
    event.preventDefault();
    if (!form.reportValidity()) return;
    status.textContent = "Preview complete. No estimate request was sent.";
  });

  form.addEventListener("input", () => {
    status.textContent = "";
  });
});

document.querySelectorAll(".mobile-nav").forEach((menu) => {
  menu.addEventListener("click", (event) => {
    if (event.target.closest("nav a")) menu.open = false;
  });
  menu.addEventListener("keydown", (event) => {
    if (event.key === "Escape" && menu.open) {
      menu.open = false;
      menu.querySelector("summary").focus();
    }
  });
});
