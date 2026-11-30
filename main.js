/* Cervecería Artesanal Meridiano — Interacciones accesibles mínimas */
(() => {
  "use strict";

  // 1. Año dinámico en footer
  const yearEl = document.getElementById("year");
  if (yearEl) yearEl.textContent = String(new Date().getFullYear());

  // 2. Menú móvil accesible
  const toggleBtn = document.getElementById("menuToggle");
  const mobileNav = document.getElementById("mobileNav");

  function setMenu(open) {
    if (!toggleBtn || !mobileNav) return;
    toggleBtn.setAttribute("aria-expanded", open ? "true" : "false");
    toggleBtn.setAttribute("aria-label", open ? "Cerrar menú de navegación" : "Abrir menú de navegación");
    mobileNav.hidden = !open;
    document.body.style.overflow = open ? "hidden" : "";
  }

  if (toggleBtn && mobileNav) {
    toggleBtn.addEventListener("click", () => {
      const isOpen = toggleBtn.getAttribute("aria-expanded") === "true";
      setMenu(!isOpen);
      if (!isOpen) {
        const firstLink = mobileNav.querySelector("a");
        if (firstLink) firstLink.focus();
      }
    });

    mobileNav.querySelectorAll("a").forEach((link) => {
      link.addEventListener("click", () => setMenu(false));
    });

    document.addEventListener("keydown", (e) => {
      if (e.key === "Escape" && toggleBtn.getAttribute("aria-expanded") === "true") {
        setMenu(false);
        toggleBtn.focus();
      }
    });
  }

  // 3. Filtro editorial por familia de cerveza
  const filterBtns = document.querySelectorAll("[data-filter]");
  const beerCards = document.querySelectorAll(".beer-card");
  const countAnnounce = document.getElementById("beerCount");

  filterBtns.forEach((btn) => {
    btn.addEventListener("click", () => {
      const target = btn.getAttribute("data-filter");
      filterBtns.forEach((b) => b.setAttribute("aria-pressed", b === btn ? "true" : "false"));

      let visible = 0;
      beerCards.forEach((card) => {
        const group = card.getAttribute("data-group");
        const show = target === "todas" || group === target;
        card.hidden = !show;
        if (show) visible += 1;
      });

      if (countAnnounce) {
        countAnnounce.textContent = `Mostrando ${visible} de ${beerCards.length} cervezas de la casa.`;
      }
    });
  });

  // 4. Estado en vivo del taproom según hora de Bogotá
  const openStatus = document.getElementById("openStatus");
  if (openStatus) {
    try {
      const fmt = new Intl.DateTimeFormat("en-US", {
        timeZone: "America/Bogota",
        weekday: "short",
        hour: "2-digit",
        minute: "2-digit",
        hour12: false,
      });
      const parts = Object.fromEntries(fmt.formatToParts(new Date()).map((p) => [p.type, p.value]));
      const day = parts.weekday;
      const mins = parseInt(parts.hour, 10) * 60 + parseInt(parts.minute, 10);

      const schedule = {
        Mon: null,
        Tue: [15 * 60, 22 * 60 + 30],
        Wed: [15 * 60, 22 * 60 + 30],
        Thu: [15 * 60, 22 * 60 + 30],
        Fri: [13 * 60, 23 * 60 + 30],
        Sat: [13 * 60, 23 * 60 + 30],
        Sun: [13 * 60, 20 * 60],
      };

      const slot = schedule[day];
      const textEl = openStatus.querySelector("span:last-child");
      if (slot && mins >= slot[0] && mins < slot[1]) {
        textEl.textContent = "Taproom abierto ahora · Quinta Camacho";
      } else {
        textEl.textContent = "Taproom cerrado ahora · Abre Mar 3:00 p. m.";
      }
    } catch (_) {
      // Mantiene el texto estático accesible por defecto
    }
  }
})();
