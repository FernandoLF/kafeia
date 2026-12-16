/* =========================================================
   KaFeIA — Interacción del sitio
   1) Menú móvil   2) Animaciones al hacer scroll
   3) Formulario de contacto   4) Asistente "Cuéntame tu proyecto"
   5) Taza, comparador "la plantilla despierta" y camino del grano
   6) Juego "Prepara tu café": arma tu sitio y mira el precio
   7) Pedir cotización: el pedido llega por WhatsApp con su código
   ========================================================= */

// ---------- CONFIGURACIÓN (edita estos valores) ----------
const KAFEIA_CONFIG = {
  // URL de tu backend en Python (FastAPI). Ej: "https://api.kafeia.com"
  // Vacío = sin backend: el asistente usa el modo guiado y el formulario abre WhatsApp.
  // Para probar el backend en tu PC: "http://localhost:8000"
  apiUrl: "",
  // Tu número de WhatsApp con código de país, sin + ni espacios. Ej: 502XXXXXXXX
  whatsapp: "50200000000",
};

const waLink = (text) =>
  `https://wa.me/${KAFEIA_CONFIG.whatsapp}?text=${encodeURIComponent(text)}`;

document.addEventListener("DOMContentLoaded", () => {
  initHeroArt();
  initComparador();
  initCamino();
  initMenu();
  initReveal();
  initYear();
  initWhatsAppLinks();
  initContactForm();
  initCafe();
  initAssistant();
});

// ---------- 1) Menú móvil ----------
function initMenu() {
  const toggle = document.querySelector(".menu-toggle");
  const links = document.querySelector(".nav-links");
  if (!toggle || !links) return;
  toggle.addEventListener("click", () => {
    const open = links.classList.toggle("open");
    toggle.setAttribute("aria-expanded", String(open));
    toggle.textContent = open ? "✕" : "☰";
  });
  // Al tocar un enlace (por ejemplo servicios.html#tienda estando en esa página), el menú se cierra
  links.querySelectorAll("a").forEach((a) =>
    a.addEventListener("click", () => {
      links.classList.remove("open");
      toggle.setAttribute("aria-expanded", "false");
      toggle.textContent = "☰";
    })
  );
  // Submenú (Software ▾): en escritorio se abre con el mouse; en teléfono, con la flecha
  document.querySelectorAll(".sub-toggle").forEach((btn) => {
    const sub = btn.nextElementSibling;
    btn.addEventListener("click", () => {
      const open = sub.classList.toggle("open");
      btn.setAttribute("aria-expanded", String(open));
    });
  });
}

// ---------- 2) Animaciones ----------
function initReveal() {
  const items = document.querySelectorAll(".reveal");
  if (!("IntersectionObserver" in window)) {
    items.forEach((el) => el.classList.add("visible"));
    return;
  }
  const io = new IntersectionObserver(
    (entries) =>
      entries.forEach((e) => {
        if (e.isIntersecting) {
          e.target.classList.add("visible");
          io.unobserve(e.target);
        }
      }),
    { threshold: 0.12 }
  );
  items.forEach((el) => io.observe(el));
}

function initYear() {
  document.querySelectorAll("[data-year]").forEach((el) => {
    el.textContent = new Date().getFullYear();
  });
}

function initWhatsAppLinks() {
  document.querySelectorAll("[data-wa]").forEach((el) => {
    el.href = waLink(el.dataset.wa || "¡Hola KaFeIA! Me interesa conocer sus servicios.");
    el.target = "_blank";
    el.rel = "noopener";
  });
}

// ---------- 3) Formulario de contacto ----------
function initContactForm() {
  const form = document.getElementById("contact-form");
  if (!form) return;
  const status = form.querySelector(".form-status");

  form.addEventListener("submit", async (e) => {
    e.preventDefault();
    const data = Object.fromEntries(new FormData(form).entries());
    status.className = "form-status";

    // Sin backend: enviamos el mensaje directo por WhatsApp
    if (!KAFEIA_CONFIG.apiUrl) {
      const text =
        `¡Hola KaFeIA! Soy ${data.nombre || ""}${data.pais ? ` (${data.pais})` : ""}.\n` +
        `Correo: ${data.email || ""}\n` +
        `Servicio: ${data.servicio || ""}\n` +
        `${data.mensaje || ""}`;
      window.open(waLink(text), "_blank", "noopener");
      status.classList.add("ok");
      status.innerHTML = `¡Listo! Abrimos WhatsApp con tu mensaje. Si no se abrió, <a href="${waLink(text)}" target="_blank" rel="noopener">toca aquí</a>.`;
      return;
    }

    status.textContent = "Enviando…";

    try {
      const res = await fetch(`${KAFEIA_CONFIG.apiUrl}/api/contact`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(data),
      });
      if (!res.ok) throw new Error("Error del servidor");
      form.reset();
      status.classList.add("ok");
      status.textContent = "¡Gracias! Te responderemos en menos de 24 horas.";
    } catch {
      // Respaldo: si el backend no está disponible, abrimos WhatsApp con los datos
      const text =
        `¡Hola KaFeIA! Soy ${data.nombre || ""}.\n` +
        `Servicio: ${data.servicio || ""}\n` +
        `${data.mensaje || ""}`;
      status.classList.add("err");
      status.innerHTML = `No pudimos enviar el formulario. <a href="${waLink(text)}" target="_blank" rel="noopener">Escríbenos por WhatsApp</a>.`;
    }
  });
}

// ---------- 4) Asistente "Cuéntame tu proyecto" ----------
function initAssistant() {
  // Construimos el widget una sola vez para todas las páginas
  const launcher = document.createElement("button");
  launcher.className = "ai-launcher";
  launcher.setAttribute("aria-label", "Abrir asistente: Cuéntame tu proyecto");
  launcher.innerHTML = `<span class="ai-launcher__dot">✦</span><span class="ai-launcher__text">Cuéntame tu proyecto</span>`;

  const panel = document.createElement("section");
  panel.className = "ai-panel";
  panel.setAttribute("aria-label", "Asistente de KaFeIA");
  panel.innerHTML = `
    <div class="ai-panel__head">
      <div class="ai-panel__title">
        <div class="ai-panel__avatar">☕</div>
        <div><strong>Asistente KaFeIA</strong><small>● En línea</small></div>
      </div>
      <button class="ai-panel__close" aria-label="Cerrar asistente">×</button>
    </div>
    <div class="ai-panel__messages" aria-live="polite"></div>
    <div class="ai-quick"></div>
    <form class="ai-panel__form">
      <input type="text" placeholder="Escribe tu mensaje…" aria-label="Tu mensaje" maxlength="600" required />
      <button type="submit" aria-label="Enviar">➤</button>
    </form>`;

  document.body.append(panel, launcher);

  const messagesEl = panel.querySelector(".ai-panel__messages");
  const quickEl = panel.querySelector(".ai-quick");
  const form = panel.querySelector(".ai-panel__form");
  const input = form.querySelector("input");

  const history = []; // {role, content}
  let started = false;
  let offlineMode = false;
  let offlineStep = 0;
  const offlineAnswers = {};

  // Preguntas del modo sin conexión (si el backend no responde)
  const offlineFlow = [
    { key: "negocio", q: "Para empezar, ¿a qué se dedica tu negocio o proyecto?" },
    {
      key: "servicio",
      q: "¿Qué necesitas?",
      options: ["Landing page", "Sitio web", "Tienda en línea", "Software para salones", "Software para clínicas", "Capacitación en IA", "Aún no lo sé"],
    },
    { key: "sitio", q: "¿Ya tienes un sitio web? Si es así, compárteme el enlace (o escribe «no»)." },
    { key: "objetivo", q: "¿Qué te gustaría lograr? (más clientes, vender en línea, verse más profesional…)" },
    { key: "nombre", q: "¡Excelente! ¿Cuál es tu nombre?" },
  ];

  function addMessage(text, who = "bot") {
    const div = document.createElement("div");
    div.className = `msg msg--${who}`;
    div.textContent = text;
    messagesEl.append(div);
    messagesEl.scrollTop = messagesEl.scrollHeight;
    return div;
  }

  function setQuick(options = []) {
    quickEl.innerHTML = "";
    options.forEach((opt) => {
      const b = document.createElement("button");
      b.type = "button";
      b.textContent = opt;
      b.addEventListener("click", () => handleUser(opt));
      quickEl.append(b);
    });
  }

  function showWhatsAppHandoff(summary) {
    const old = panel.querySelector(".ai-wa-link");
    if (old) old.remove();
    const a = document.createElement("a");
    a.className = "btn btn--primary ai-wa-link";
    a.href = waLink(summary);
    a.target = "_blank";
    a.rel = "noopener";
    a.textContent = "Continuar por WhatsApp →";
    quickEl.after(a);
  }

  function open() {
    panel.classList.add("open");
    launcher.setAttribute("aria-expanded", "true");
    if (!started) {
      started = true;
      addMessage(
        "¡Hola! 👋 Soy el asistente de KaFeIA. Cuéntame sobre tu proyecto y te doy una orientación inicial en un par de minutos."
      );
      setQuick(["Quiero una página web", "Software para mi negocio", "Me interesa aprender IA"]);
    }
    setTimeout(() => input.focus(), 250);
  }
  function close() {
    panel.classList.remove("open");
    launcher.setAttribute("aria-expanded", "false");
  }

  launcher.addEventListener("click", () => (panel.classList.contains("open") ? close() : open()));
  panel.querySelector(".ai-panel__close").addEventListener("click", close);
  document.querySelectorAll("[data-open-assistant]").forEach((el) =>
    el.addEventListener("click", (e) => {
      e.preventDefault();
      open();
      // data-asistente: la conversación arranca con lo que el visitante eligió (ej. "Soy profesional…")
      const inicio = el.dataset.asistente;
      if (inicio && messagesEl.querySelectorAll(".msg--user").length === 0) {
        setTimeout(() => handleUser(inicio), 500);
      }
    })
  );

  form.addEventListener("submit", (e) => {
    e.preventDefault();
    const text = input.value.trim();
    if (text) handleUser(text);
  });

  async function handleUser(text) {
    input.value = "";
    setQuick();
    addMessage(text, "user");

    if (offlineMode) return runOffline(text);

    // Sin backend configurado: pasamos directo al flujo guiado
    if (!KAFEIA_CONFIG.apiUrl) {
      offlineMode = true;
      offlineStep = 0;
      offlineAnswers.inicio = text;
      return runOffline(null);
    }

    history.push({ role: "user", content: text });
    const typing = addMessage("Escribiendo…", "bot");
    typing.classList.add("msg--typing");

    try {
      const res = await fetch(`${KAFEIA_CONFIG.apiUrl}/api/chat`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ messages: history.slice(-16) }),
      });
      if (!res.ok) throw new Error(String(res.status));
      const data = await res.json();
      typing.remove();
      addMessage(data.reply);
      history.push({ role: "assistant", content: data.reply });
      if (data.handoff) showWhatsAppHandoff(data.summary || "¡Hola KaFeIA! Vengo del asistente de su sitio web.");
    } catch {
      // Sin backend: cambiamos a un flujo guiado que también funciona
      typing.remove();
      history.pop();
      offlineMode = true;
      offlineStep = 0;
      offlineAnswers.inicio = text;
      runOffline(null);
    }
  }

  function runOffline(answer) {
    if (answer !== null && offlineStep > 0) {
      offlineAnswers[offlineFlow[offlineStep - 1].key] = answer;
    }
    if (offlineStep < offlineFlow.length) {
      const step = offlineFlow[offlineStep++];
      setTimeout(() => {
        addMessage(step.q);
        setQuick(step.options || []);
      }, 450);
      return;
    }
    const a = offlineAnswers;
    const summary =
      `¡Hola KaFeIA! Soy ${a.nombre}.\n` +
      `• Mi negocio: ${a.negocio}\n` +
      `• Necesito: ${a.servicio}\n` +
      `• Sitio actual: ${a.sitio}\n` +
      `• Objetivo: ${a.objetivo}`;
    setTimeout(() => {
      addMessage(
        `¡Gracias, ${a.nombre}! 🙌 Con esto ya tenemos una idea clara de tu proyecto. ` +
          "Te paso con nuestro equipo por WhatsApp para darte una propuesta a tu medida. Tu resumen ya va listo:"
      );
      addMessage(summary);
      showWhatsAppHandoff(summary);
    }, 450);
  }
}

// ---------- Ilustración del inicio: se inclina siguiendo el mouse ----------
function initHeroArt() {
  const art = document.querySelector(".hero-art");
  if (!art) return;
  const tilt = art.querySelector(".hero-art__tilt");
  const quieto = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  const conMouse = window.matchMedia("(hover: hover) and (pointer: fine)").matches;
  if (quieto || !conMouse) return;

  const hero = art.closest(".hero") || document.body;
  hero.addEventListener("pointermove", (e) => {
    const r = art.getBoundingClientRect();
    const x = (e.clientX - (r.left + r.width / 2)) / r.width;
    const y = (e.clientY - (r.top + r.height / 2)) / r.height;
    tilt.style.setProperty("--ry", `${Math.max(-1, Math.min(1, x)) * 10}deg`);
    tilt.style.setProperty("--rx", `${Math.max(-1, Math.min(1, -y)) * 8}deg`);
  });
  hero.addEventListener("pointerleave", () => {
    tilt.style.setProperty("--ry", "0deg");
    tilt.style.setProperty("--rx", "0deg");
  });
}

// ---------- Comparador: plantilla dormida vs. marca despierta ----------
// Al aparecer, el café "se sirve" solo y descubre la versión viva; después manda el usuario.
function initComparador() {
  const fig = document.querySelector(".comparador");
  if (!fig) return;
  const rango = fig.querySelector(".comparador__rango");
  const quieto = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  let tocado = false;
  const fijar = (v) => fig.style.setProperty("--p", String(Math.max(0, Math.min(1, v))));

  rango.addEventListener("input", () => {
    tocado = true;
    fijar(rango.value / 100);
  });

  if (quieto || !("IntersectionObserver" in window)) {
    fijar(0.5);
    return;
  }
  // Arranca casi todo en gris y el chorro avanza hacia la izquierda despertando la página
  fijar(0.94);
  rango.value = "94";
  const io = new IntersectionObserver(
    (entries) => {
      if (!entries.some((e) => e.isIntersecting)) return;
      io.disconnect();
      const desde = 0.94, hasta = 0.38, dur = 2200;
      const t0 = performance.now() + 350;
      const paso = (t) => {
        if (tocado) return;
        const k = Math.max(0, Math.min(1, (t - t0) / dur));
        const e = k < 0.5 ? 4 * k * k * k : 1 - Math.pow(-2 * k + 2, 3) / 2; // suave al entrar y al salir
        const v = desde + (hasta - desde) * e;
        fijar(v);
        rango.value = String(Math.round(v * 100));
        if (k < 1) requestAnimationFrame(paso);
      };
      requestAnimationFrame(paso);
    },
    { threshold: 0.45 }
  );
  io.observe(fig);
}

// ---------- Camino "del grano a la taza": el sendero se dibuja con el scroll y el ☕ lo recorre ----------
function initCamino() {
  const mapa = document.querySelector(".camino__mapa");
  if (!mapa) return;
  const svg = mapa.querySelector(".camino__svg");
  const fondo = mapa.querySelector(".camino__fondo");
  const trazo = mapa.querySelector(".camino__trazo");
  const viajero = mapa.querySelector(".camino__viajero");
  const paradas = [...mapa.querySelectorAll(".parada")];
  if (!(svg instanceof SVGSVGElement) || !(trazo instanceof SVGPathElement) || !(fondo instanceof SVGPathElement)) return;
  const quieto = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  let largo = 0, alturas = [], actual = 0, meta = 0, corriendo = false, previo = 0;

  // El sendero pasa por el centro de cada parada con curvas suaves (se rehace al cambiar el tamaño)
  const trazar = () => {
    const base = mapa.getBoundingClientRect();
    const puntos = paradas.map((p) => {
      const r = p.querySelector(".parada__punto").getBoundingClientRect();
      return [r.left - base.left + r.width / 2, r.top - base.top + r.height / 2];
    });
    if (!puntos.length) return;
    const angosto = window.innerWidth <= 760;
    const inicio = [angosto ? puntos[0][0] : base.width / 2, 0];
    const fin = [angosto ? puntos[puntos.length - 1][0] : base.width / 2, base.height];
    const todos = [inicio, ...puntos, fin];
    let d = `M${inicio[0]} ${inicio[1]}`;
    for (let i = 1; i < todos.length; i++) {
      const [x0, y0] = todos[i - 1];
      const [x1, y1] = todos[i];
      const dy = (y1 - y0) / 2;
      const vaiven = angosto ? (i % 2 ? 34 : -34) : 0; // en el teléfono el sendero serpentea un poco
      d += ` C${x0 + vaiven} ${y0 + dy} ${x1 + vaiven} ${y1 - dy} ${x1} ${y1}`;
    }
    svg.setAttribute("viewBox", `0 0 ${base.width} ${base.height}`);
    fondo.setAttribute("d", d);
    trazo.setAttribute("d", d);
    largo = trazo.getTotalLength();
    trazo.style.strokeDasharray = `${largo}`;
    alturas = puntos.map((p) => p[1]);
    pintar();
  };

  const pintar = () => {
    if (!largo) return;
    trazo.style.strokeDashoffset = `${largo * (1 - actual)}`;
    const punto = trazo.getPointAtLength(largo * actual);
    if (viajero) viajero.style.transform = `translate(${punto.x.toFixed(1)}px, ${punto.y.toFixed(1)}px)`;
    // Llegaste a una parada cuando el ☕ pasa por su altura; la última alcanzada dice «Estás aquí»
    let ultima = -1;
    paradas.forEach((p, i) => {
      const llego = punto.y >= alturas[i] - 6;
      p.classList.toggle("listo", llego);
      if (llego) ultima = i;
    });
    paradas.forEach((p, i) => p.classList.toggle("actual", i === ultima));
  };

  const animar = (t) => {
    const dt = Math.min(0.05, (t - previo) / 1000);
    previo = t;
    actual += (meta - actual) * (1 - Math.exp(-dt * 5)); // amortiguado: el ☕ camina, no salta
    pintar();
    if (Math.abs(meta - actual) > 0.0005) requestAnimationFrame(animar);
    else corriendo = false;
  };
  const medir = () => {
    const r = mapa.getBoundingClientRect();
    // 0 cuando el mapa asoma; 1 cuando su final cruza el 60 % de la pantalla: el ☕ va a la altura de tus ojos
    meta = Math.max(0, Math.min(1, (window.innerHeight * 0.6 - r.top) / r.height));
    if (!corriendo) { corriendo = true; previo = performance.now(); requestAnimationFrame(animar); }
  };

  if (quieto) {
    actual = 1;
    trazar();
    window.addEventListener("resize", trazar);
    return;
  }
  window.addEventListener("scroll", medir, { passive: true });
  window.addEventListener("resize", () => { trazar(); medir(); });
  (document.fonts?.ready ?? Promise.resolve()).then(() => { trazar(); medir(); });
  trazar();
  medir();
}

// ---------- 6) Prepara tu café: la base es el tipo de sitio y los ingredientes, las funciones ----------
// Precios en quetzales: edítalos aquí. Con 2 ingredientes ★ (inmersivos) la taza se vuelve Premium.
const CAFE = {
  bases: {
    landing: { nombre: "Landing", taza: "Espresso", precio: 2500 },
    sitio: { nombre: "Sitio web", taza: "Americano", precio: 4500 },
    tienda: { nombre: "Tienda en línea", taza: "Doble carga", precio: 8000 },
  },
  ingredientes: {
    ia: { nombre: "Asistente con IA", precio: 1500, icono: "🤖" },
    reservas: { nombre: "Reservas o citas", precio: 1200, icono: "📅" },
    idioma: { nombre: "Segundo idioma", precio: 800, icono: "🌎" },
    textos: { nombre: "Textos por nosotros", precio: 600, icono: "✍️" },
    particulas: { nombre: "Animación y partículas", precio: 1500, icono: "✨", estrella: true },
    sonido: { nombre: "Sonido ambiente 3D", precio: 1000, icono: "🎧", estrella: true },
    escena3d: { nombre: "Escena en 3D", precio: 2500, icono: "🧊", estrella: true },
    juego: { nombre: "Experiencia interactiva", precio: 2000, icono: "🎮", estrella: true },
  },
  // Regalos de la casa: con cada ingrediente de más se desbloquea uno (gancho para querer uno más)
  regalos: [
    { desde: 3, nombre: "Tu negocio en Google Maps", icono: "📍" },
    { desde: 4, nombre: "Chatbot de preguntas frecuentes", icono: "💬" },
    { desde: 5, nombre: "Estadísticas de tus visitas", icono: "📊" },
    { desde: 6, nombre: "1 mes de cambios gratis", icono: "🎁" },
  ],
  // Postres: acompañan al sitio (mensual = se cobra cada mes)
  postres: {
    mantenimiento: { nombre: "Mantenimiento mensual", precio: 300, mensual: true, icono: "🍰" },
    hosting: { nombre: "Dominio y hosting por 1 año", precio: 900, icono: "🍪" },
    logo: { nombre: "Diseño de logo", precio: 800, icono: "🧁" },
    redes: { nombre: "Kit para redes sociales", precio: 600, icono: "🍫" },
  },
  estrellasPremium: 2,
  tazaLlena: 16000, // con este total la taza queda llena
};

function initCafe() {
  const raiz = document.querySelector(".cafe");
  if (!raiz) return;
  const quieto = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  const estado = { base: "landing", ings: new Set(), postres: new Set(), regalos: 0 };
  const siguiente = raiz.querySelector(".regalos__siguiente");
  const pista = raiz.querySelector(".cafe__pista");
  const mes = raiz.querySelector(".cafe__mes");
  const resumenRegalos = raiz.querySelector(".cafe__resumen-regalos");
  const regalosLi = raiz.querySelectorAll(".regalo");
  const total = raiz.querySelector(".cafe__total b");
  const mini = raiz.querySelector(".cafe__mini");
  const nivel = raiz.querySelector(".cafe__nivel-nombre");
  const falta = raiz.querySelector(".cafe__falta");
  const puntos = raiz.querySelectorAll(".cafe__puntos i");
  const caen = raiz.querySelector(".cafe__caen");
  const pedir = raiz.querySelector(".cafe__pedir");
  const wa = raiz.querySelector(".cafe__wa");
  const formato = (n) => `Q${n.toLocaleString("en-US")}`;
  let mostrado = CAFE.bases.landing.precio;
  let pedido = null; // lo que eligió el visitante; lo usa el diálogo de cotización
  let animando = 0;

  // El total cuenta hacia el nuevo precio en vez de saltar
  const contar = (meta) => {
    cancelAnimationFrame(animando);
    if (quieto) { mostrado = meta; total.textContent = formato(meta); if (mini) mini.textContent = formato(meta); return; }
    const desde = mostrado, inicio = performance.now();
    const paso = (ahora) => {
      const t = Math.min(1, (ahora - inicio) / 600);
      mostrado = Math.round(desde + (meta - desde) * (1 - Math.pow(1 - t, 3)));
      total.textContent = formato(mostrado);
      if (mini) mini.textContent = formato(mostrado);
      if (t < 1) animando = requestAnimationFrame(paso);
    };
    animando = requestAnimationFrame(paso);
  };

  // Un ingrediente que cae en la taza
  const soltar = (icono) => {
    if (quieto || !caen) return;
    const g = document.createElement("span");
    g.className = "cafe__gota";
    g.textContent = icono;
    caen.append(g);
    g.addEventListener("animationend", () => g.remove());
  };

  const pintar = () => {
    const base = CAFE.bases[estado.base];
    const elegidos = [...estado.ings].map((k) => CAFE.ingredientes[k]);
    const postres = [...estado.postres].map((k) => CAFE.postres[k]);
    const suma = base.precio + elegidos.reduce((a, i) => a + i.precio, 0) + postres.filter((p) => !p.mensual).reduce((a, p) => a + p.precio, 0);
    const mensual = postres.filter((p) => p.mensual).reduce((a, p) => a + p.precio, 0);
    if (mes) mes.textContent = mensual ? `+ ${formato(mensual)}/mes` : "";

    // Regalos: los que ya ganó, y cuánto le falta para el siguiente
    const n = elegidos.length;
    const ganados = CAFE.regalos.filter((r) => n >= r.desde);
    const proximo = CAFE.regalos.find((r) => n < r.desde);
    regalosLi.forEach((li) => {
      const abierto = n >= Number(li.dataset.desde);
      if (abierto && !li.classList.contains("abierto")) { li.classList.add("recien"); window.setTimeout(() => li.classList.remove("recien"), 900); }
      li.classList.toggle("abierto", abierto);
    });
    if (ganados.length > estado.regalos) soltar(ganados[ganados.length - 1].icono);
    estado.regalos = ganados.length;
    const texto = proximo
      ? `Agrega ${proximo.desde - n === 1 ? "1 ingrediente más" : `${proximo.desde - n} ingredientes más`} y te llevas ${proximo.icono} ${proximo.nombre}.`
      : "¡Te llevas todos los regalos de la casa!";
    if (siguiente) siguiente.textContent = texto;
    if (pista) pista.textContent = proximo ? `+${proximo.desde - n} → ${proximo.icono} de regalo` : "🎁 ¡Todos los regalos!";
    if (resumenRegalos) resumenRegalos.textContent = ganados.length ? `Incluye de regalo: ${ganados.map((r) => r.icono + " " + r.nombre).join(" · ")}` : "";
    const estrellas = elegidos.filter((i) => i.estrella).length;
    const premium = estrellas >= CAFE.estrellasPremium;
    raiz.dataset.nivel = premium ? "premium" : estado.base;
    raiz.style.setProperty("--lleno", Math.min(1, 0.18 + (suma / CAFE.tazaLlena) * 0.82).toFixed(3));
    contar(suma);
    if (nivel) nivel.textContent = premium ? `★ ${base.nombre} Premium` : base.nombre;
    puntos.forEach((p, i) => p.classList.toggle("lleno", i < estrellas));
    const faltan = Math.max(0, CAFE.estrellasPremium - estrellas);
    if (falta) falta.textContent = faltan === 0 ? "¡Aroma completo!" : `Te ${faltan === 1 ? "falta 1 ingrediente" : `faltan ${faltan} ingredientes`} ★ para el Premium`;
    // La receta viaja al chat y a WhatsApp
    const receta = `¡Hola KaFeIA! Preparé mi café: ${base.nombre}${premium ? " ★ Premium" : ""}` +
      (elegidos.length ? ` con: ${elegidos.map((i) => i.nombre).join(", ")}` : "") +
      (postres.length ? `. De postre: ${postres.map((p) => p.nombre).join(", ")}` : "") +
      (ganados.length ? `. Regalos de la casa: ${ganados.map((r) => r.nombre).join(", ")}` : "") +
      `. Total estimado ${formato(suma)}${mensual ? ` + ${formato(mensual)}/mes` : ""}. ¿Me ayudan a armarlo?`;
    if (wa) wa.dataset.asistente = receta;
    pedido = { base: estado.base, ings: [...estado.ings], postres: [...estado.postres], premium, suma, mensual };
  };

  raiz.querySelectorAll(".cafe__base").forEach((b) => b.addEventListener("click", () => {
    estado.base = b.dataset.base;
    raiz.querySelectorAll(".cafe__base").forEach((o) => o.setAttribute("aria-checked", String(o === b)));
    soltar("☕");
    pintar();
  }));
  raiz.querySelectorAll("[data-postre]").forEach((b) => b.addEventListener("click", () => {
    const k = b.dataset.postre;
    const sumar = !estado.postres.has(k);
    if (sumar) { estado.postres.add(k); soltar(CAFE.postres[k].icono); } else estado.postres.delete(k);
    b.setAttribute("aria-pressed", String(sumar));
    pintar();
  }));
  raiz.querySelectorAll(".cafe__ing[data-ing]").forEach((b) => b.addEventListener("click", () => {
    const k = b.dataset.ing;
    const sumar = !estado.ings.has(k);
    if (sumar) { estado.ings.add(k); soltar(CAFE.ingredientes[k].icono); } else estado.ings.delete(k);
    b.setAttribute("aria-pressed", String(sumar));
    pintar();
  }));
  pintar();
  if (pedir) initCotizar(pedir, () => pedido, formato);
}

// ---------- 7) Pedir cotización: el pedido viaja por WhatsApp con un código ----------
// El código (KF1.…) lleva lo elegido en el café y los datos del cliente.
// Fernando lo pega en su Mesa de documentos y salen la propuesta, la cotización y el contrato.
const codigoPedido = (datos) => {
  const bytes = new TextEncoder().encode(JSON.stringify(datos));
  let bin = "";
  bytes.forEach((b) => { bin += String.fromCharCode(b); });
  return "KF1." + btoa(bin).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, "");
};

function initCotizar(boton, leerPedido, formato) {
  const dialogo = document.getElementById("cotizar");
  if (!dialogo || typeof dialogo.showModal !== "function") return;
  const form = dialogo.querySelector(".cotizar__form");
  const taza = dialogo.querySelector(".cotizar__taza");
  const estadoEl = form.querySelector(".form-status");
  const listo = dialogo.querySelector(".cotizar__listo");
  const reabrir = dialogo.querySelector(".cotizar__reabrir");

  const describir = (p) => {
    const base = CAFE.bases[p.base];
    const ings = p.ings.map((k) => CAFE.ingredientes[k].nombre);
    return `${base.nombre}${p.premium ? " ★ Premium" : ""}${ings.length ? " con " + ings.join(", ") : ""}`;
  };

  boton.addEventListener("click", () => {
    const p = leerPedido();
    if (!p) return;
    const postres = p.postres.map((k) => CAFE.postres[k].nombre);
    taza.textContent = `☕ ${describir(p)}${postres.length ? ` · De postre: ${postres.join(", ")}` : ""} · Total estimado ${formato(p.suma)}${p.mensual ? ` + ${formato(p.mensual)}/mes` : ""}`;
    form.hidden = false;
    listo.hidden = true;
    estadoEl.textContent = "";
    estadoEl.className = "form-status";
    dialogo.showModal();
  });
  dialogo.querySelector(".cotizar__cerrar").addEventListener("click", () => dialogo.close());
  // Clic en el fondo oscuro también cierra
  dialogo.addEventListener("click", (e) => { if (e.target === dialogo) dialogo.close(); });

  form.addEventListener("submit", (e) => {
    e.preventDefault();
    const invalido = [...form.querySelectorAll("[required]")].find((c) => !c.value.trim());
    const correo = form.elements.correo;
    if (invalido || (correo.value && !correo.checkValidity())) {
      estadoEl.textContent = invalido ? "Escribe tu nombre, tu negocio y tu WhatsApp." : "Revisa tu correo.";
      estadoEl.className = "form-status err";
      (invalido || correo).focus();
      return;
    }
    const p = leerPedido();
    const v = (n) => form.elements[n].value.trim();
    const datos = { v: 1, b: p.base, i: p.ings, p: p.postres, n: v("nombre"), ng: v("negocio"), t: v("tel"), c: v("correo"), pa: v("pais"), d: v("nota"), f: new Date().toISOString().slice(0, 10) };
    const postres = p.postres.map((k) => CAFE.postres[k].nombre);
    const mensaje = [
      "¡Hola KaFeIA! Quiero mi cotización ☕",
      `Nombre: ${datos.n}`,
      `Negocio: ${datos.ng}`,
      `Mi café: ${describir(p)}`,
      postres.length ? `De postre: ${postres.join(", ")}` : "",
      `Total estimado: ${formato(p.suma)}${p.mensual ? ` + ${formato(p.mensual)}/mes` : ""}`,
      datos.d ? `Nota: ${datos.d}` : "",
      "",
      `Código de pedido (no lo borres): ${codigoPedido(datos)}`,
    ].filter((l, i, a) => l !== "" || a[i - 1] !== "").join("\n");
    const enlace = waLink(mensaje);
    reabrir.href = enlace;
    window.open(enlace, "_blank", "noopener");
    form.hidden = true;
    listo.hidden = false;
  });
}
