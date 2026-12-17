/* AMPLA — Climatização e Tecnologia | comportamento do site */
(function () {
  var EMPRESA = { whatsapp: "351913975787", email: "ampla@reparacaoclimatizacao.pt" };
  var waLink = function (msg) { return "https://wa.me/" + EMPRESA.whatsapp + "?text=" + encodeURIComponent(msg); };

  /* Menu móvel */
  var burger = document.querySelector(".burger"), menu = document.getElementById("menu");
  if (burger && menu) {
    burger.addEventListener("click", function () {
      var aberto = menu.classList.toggle("open");
      burger.setAttribute("aria-expanded", aberto);
    });
  }
  document.querySelectorAll(".has-sub > button").forEach(function (b) {
    b.addEventListener("click", function () {
      var li = b.parentElement, aberto = li.classList.toggle("open");
      b.setAttribute("aria-expanded", aberto);
    });
  });
  document.addEventListener("click", function (e) {
    document.querySelectorAll(".has-sub.open").forEach(function (li) {
      if (!li.contains(e.target) && window.innerWidth > 1080) { li.classList.remove("open"); li.querySelector("button").setAttribute("aria-expanded", "false"); }
    });
  });

  /* Seletor de idioma */
  document.querySelectorAll(".idioma").forEach(function (box) {
    var b = box.querySelector(".idioma-btn");
    b.addEventListener("click", function (e) {
      e.stopPropagation();
      var aberto = box.classList.toggle("open");
      b.setAttribute("aria-expanded", aberto);
    });
  });
  document.addEventListener("click", function (e) {
    document.querySelectorAll(".idioma.open").forEach(function (box) {
      if (!box.contains(e.target)) { box.classList.remove("open"); box.querySelector(".idioma-btn").setAttribute("aria-expanded", "false"); }
    });
  });
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape") document.querySelectorAll(".idioma.open").forEach(function (box) { box.classList.remove("open"); box.querySelector(".idioma-btn").setAttribute("aria-expanded", "false"); });
  });

  /* Textos das mensagens de pedido em cada idioma */
  var LING = (document.documentElement.lang || "pt").slice(0, 2);
  var T = {
    pt: { titulo: "Pedido de assistência - AMPLA", assunto: "Pedido de assistência - ", nome: "Nome", tel: "Telefone", email: "Email", local: "Localidade", serv: "Serviço", nao: "Não indicado", pedido: "Pedido", msg: "Mensagem" },
    en: { titulo: "Service request - AMPLA", assunto: "Service request - ", nome: "Name", tel: "Phone", email: "Email", local: "Location", serv: "Service", nao: "Not specified", pedido: "Request", msg: "Message" },
    es: { titulo: "Solicitud de asistencia - AMPLA", assunto: "Solicitud de asistencia - ", nome: "Nombre", tel: "Teléfono", email: "Email", local: "Localidad", serv: "Servicio", nao: "No indicado", pedido: "Solicitud", msg: "Mensaje" }
  }[LING] || null;

  /* Formulários de pedido: enviam por WhatsApp ou email, já preenchidos */
  document.querySelectorAll("form.js-pedido").forEach(function (form) {
    var pre = new URLSearchParams(location.search).get("servico");
    if (pre) {
      var cb = form.querySelector('input[name="servico"][value="' + pre + '"]');
      if (cb) cb.checked = true;
    }
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var via = (e.submitter && e.submitter.dataset.via) || "wa";
      var d = new FormData(form);
      var nome = (d.get("nome") || "").trim(), tel = (d.get("telefone") || "").trim();
      var err = form.querySelector(".err");
      var faltaNome = form.elements.nome && !nome;
      if (faltaNome || !tel) { err.style.display = "block"; (faltaNome ? form.elements.nome : form.elements.telefone).focus(); return; }
      err.style.display = "none";
      var t = T || { titulo: "Pedido de assistência - AMPLA", assunto: "Pedido de assistência - ", nome: "Nome", tel: "Telefone", email: "Email", local: "Localidade", serv: "Serviço", nao: "Não indicado", pedido: "Pedido", msg: "Mensagem" };
      var linhas = [
        t.titulo,
        nome ? t.nome + ": " + nome : null,
        t.tel + ": " + tel,
        d.get("email") ? t.email + ": " + d.get("email") : null,
        d.get("localidade") ? t.local + ": " + d.get("localidade") : null,
        t.serv + ": " + (d.getAll("servico").join(", ") || t.nao),
        d.get("pedido") ? t.pedido + ": " + d.get("pedido") : null,
        (d.get("mensagem") || "").trim() ? t.msg + ": " + d.get("mensagem").trim() : null
      ].filter(Boolean).join("\n");
      if (via === "mail") {
        location.href = "mailto:" + EMPRESA.email + "?subject=" + encodeURIComponent(t.assunto + nome) + "&body=" + encodeURIComponent(linhas);
      } else {
        window.open(waLink(linhas), "_blank", "noopener");
      }
    });
  });

  /* Animação suave ao aparecer */
  if ("IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (x) { if (x.isIntersecting) { x.target.classList.add("in"); io.unobserve(x.target); } });
    }, { threshold: 0.1 });
    document.querySelectorAll(".reveal").forEach(function (el) { io.observe(el); });
  } else {
    document.querySelectorAll(".reveal").forEach(function (el) { el.classList.add("in"); });
  }
})();
