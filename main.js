/* Cervecería Artesanal Meridiano — Animación del viaducto, parallax sutil y controles */
(() => {
  "use strict";

  const reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  document.documentElement.classList.add("js-anim");

  // 1. Año dinámico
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

  // 3. Filtro editorial de cervezas
  const filterBtns = document.querySelectorAll("[data-filter]");
  const beerCards = document.querySelectorAll(".beer-card");
  const countAnnounce = document.getElementById("beerCount");

  filterBtns.forEach((btn) => {
    btn.addEventListener("click", () => {
      const target = btn.getAttribute("data-filter");
      filterBtns.forEach((b) => b.setAttribute("aria-pressed", b === btn ? "true" : "false"));

      let visible = 0;
      beerCards.forEach((card) => {
        const show = target === "todas" || card.getAttribute("data-group") === target;
        card.hidden = !show;
        if (show) {
          card.classList.add("is-visible");
          visible += 1;
        }
      });

      if (countAnnounce) {
        countAnnounce.textContent = `Mostrando ${visible} de ${beerCards.length} cervezas de la casa.`;
      }
    });
  });

  // 4. Estado en vivo Taproom Bogotá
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
      const mins = parseInt(parts.hour, 10) * 60 + parseInt(parts.minute, 10);
      const schedule = {
        Mon: null,
        Tue: [900, 1350],
        Wed: [900, 1350],
        Thu: [900, 1350],
        Fri: [780, 1410],
        Sat: [780, 1410],
        Sun: [780, 1200],
      };
      const slot = schedule[parts.weekday];
      const textEl = openStatus.querySelector("span:last-child");
      if (textEl) {
        const isOpen = Boolean(slot && mins >= slot[0] && mins < slot[1]);
        openStatus.classList.toggle("is-closed", !isOpen);
        textEl.textContent = isOpen
          ? "Taproom abierto ahora · Quinta Camacho"
          : "Taproom cerrado ahora · Abre Mar 3:00 p. m.";
      }
    } catch (_) {}
  }

  // 5. Coreografía sutil al hacer scroll
  const reveals = document.querySelectorAll("[data-reveal]");
  if (!reducedMotion && "IntersectionObserver" in window && reveals.length) {
    const revObs = new IntersectionObserver(
      (entries, obs) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            entry.target.classList.add("is-visible");
            obs.unobserve(entry.target);
          }
        });
      },
      { threshold: 0.12, rootMargin: "0px 0px -30px 0px" }
    );
    reveals.forEach((el) => revObs.observe(el));
  } else {
    reveals.forEach((el) => el.classList.add("is-visible"));
  }

  // 6. Parallax suave en la fotografía del Hero
  const heroBox = document.getElementById("heroVisual");
  const heroPhoto = heroBox ? heroBox.querySelector(".hero-photo") : null;
  if (heroBox && heroPhoto && !reducedMotion && window.matchMedia("(pointer: fine)").matches) {
    heroBox.addEventListener("pointermove", (e) => {
      const r = heroBox.getBoundingClientRect();
      const nx = (e.clientX - r.left) / r.width - 0.5;
      const ny = (e.clientY - r.top) / r.height - 0.5;
      heroPhoto.style.setProperty("--px", `${(nx * 10).toFixed(2)}px`);
      heroPhoto.style.setProperty("--py", `${(ny * 8).toFixed(2)}px`);
    });
    heroBox.addEventListener("pointerleave", () => {
      heroPhoto.style.setProperty("--px", "0px");
      heroPhoto.style.setProperty("--py", "0px");
    });
  }

  // 7. Escena animada del Footer (carruaje con caballos al trote cruzando el puente)
  (() => {
    const scene = document.querySelector(".footer__scene");
    const coach = document.getElementById("meridianCoach");
    if (!scene || !coach) return;

    const wheelRear = document.querySelector("#wheelRear .wheel-spin");
    const wheelFront = document.querySelector("#wheelFront .wheel-spin");
    const hABody = document.getElementById("horseABody");
    const hBBody = document.getElementById("horseBBody");
    const legs = [
      document.getElementById("horseAFL"),
      document.getElementById("horseAFR"),
      document.getElementById("horseAHL"),
      document.getElementById("horseAHR"),
      document.getElementById("horseBFL"),
      document.getElementById("horseBFR"),
      document.getElementById("horseBHL"),
      document.getElementById("horseBHR"),
    ];
    const dustGroup = document.getElementById("coachDust");

    const dustItems = [];
    if (dustGroup) {
      for (let i = 0; i < 6; i++) {
        const el = document.createElementNS("http://www.w3.org/2000/svg", "ellipse");
        el.setAttribute("rx", "7");
        el.setAttribute("ry", "3.5");
        el.setAttribute("stroke-width", "1");
        el.setAttribute("stroke-dasharray", "3 2");
        el.setAttribute("opacity", "0");
        dustGroup.appendChild(el);
        dustItems.push({ el, phase: i / 6 });
      }
    }

    if (reducedMotion) {
      coach.setAttribute("transform", "translate(740, 300)");
      return;
    }

    const CYCLE_MS = 18000;
    const ENTER_DELAY = 0.04;
    const EXIT_AT = 0.96;
    const START_X = -240;
    const END_X = 1860;

    let rafId = null;
    let startTime = null;
    let lastPausedElapsed = 0;

    function renderFrame(now) {
      if (startTime === null) startTime = now - lastPausedElapsed;
      const elapsed = (now - startTime) % CYCLE_MS;
      lastPausedElapsed = elapsed;
      const u = elapsed / CYCLE_MS;

      if (u < ENTER_DELAY || u > EXIT_AT) {
        coach.setAttribute("transform", `translate(${START_X}, 300)`);
      } else {
        const p = (u - ENTER_DELAY) / (EXIT_AT - ENTER_DELAY);
        const x = START_X + (END_X - START_X) * p;
        const trotPhase = elapsed * 0.014;
        const bounce = Math.abs(Math.sin(trotPhase)) * 1.4;
        coach.setAttribute("transform", `translate(${x.toFixed(1)}, ${(300 - bounce * 0.45).toFixed(2)})`);

        const dist = x - START_X;
        const rearDeg = ((dist / (2 * Math.PI * 17)) * 360) % 360;
        const frontDeg = ((dist / (2 * Math.PI * 15)) * 360) % 360;
        if (wheelRear) wheelRear.setAttribute("transform", `rotate(${rearDeg.toFixed(1)})`);
        if (wheelFront) wheelFront.setAttribute("transform", `rotate(${frontDeg.toFixed(1)})`);

        const swing = Math.sin(trotPhase) * 20;
        const opp = Math.sin(trotPhase + Math.PI) * 20;
        if (hABody) hABody.setAttribute("transform", `translate(0, ${(-Math.abs(Math.sin(trotPhase)) * 1.6).toFixed(2)})`);
        if (hBBody) hBBody.setAttribute("transform", `translate(0, ${(-Math.abs(Math.cos(trotPhase)) * 1.5).toFixed(2)})`);

        if (legs[0]) legs[0].setAttribute("transform", `rotate(${swing.toFixed(1)})`);
        if (legs[1]) legs[1].setAttribute("transform", `rotate(${opp.toFixed(1)})`);
        if (legs[2]) legs[2].setAttribute("transform", `rotate(${(opp * 0.9).toFixed(1)})`);
        if (legs[3]) legs[3].setAttribute("transform", `rotate(${(swing * 0.9).toFixed(1)})`);

        if (legs[4]) legs[4].setAttribute("transform", `rotate(${(opp * 0.95).toFixed(1)})`);
        if (legs[5]) legs[5].setAttribute("transform", `rotate(${(swing * 0.95).toFixed(1)})`);
        if (legs[6]) legs[6].setAttribute("transform", `rotate(${(swing * 0.85).toFixed(1)})`);
        if (legs[7]) legs[7].setAttribute("transform", `rotate(${(opp * 0.85).toFixed(1)})`);

        dustItems.forEach((d, idx) => {
          const dp = (elapsed * 0.0009 + d.phase) % 1;
          const dx = -152 - dp * 58 - idx * 4;
          const dy = -4 - Math.sin(dp * Math.PI) * 14 - (idx % 2) * 3;
          const sc = 0.7 + dp * 1.1;
          const op = Math.sin(dp * Math.PI) * 0.42;
          d.el.setAttribute("cx", dx.toFixed(1));
          d.el.setAttribute("cy", dy.toFixed(1));
          d.el.setAttribute("rx", (6 * sc).toFixed(1));
          d.el.setAttribute("ry", (2.8 * sc).toFixed(1));
          d.el.setAttribute("opacity", op.toFixed(2));
        });
      }

      rafId = requestAnimationFrame(renderFrame);
    }

    function start() {
      if (rafId === null) {
        startTime = null;
        rafId = requestAnimationFrame(renderFrame);
      }
    }

    function stop() {
      if (rafId !== null) {
        cancelAnimationFrame(rafId);
        rafId = null;
      }
    }

    if ("IntersectionObserver" in window) {
      const obs = new IntersectionObserver(
        (entries) => {
          entries.forEach((e) => (e.isIntersecting ? start() : stop()));
        },
        { threshold: 0.15 }
      );
      obs.observe(scene);
    } else {
      start();
    }
  })();
})();
