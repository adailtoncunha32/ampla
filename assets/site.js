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

  /* Ano no rodapé */
  var ano = document.getElementById("ano");
  if (ano) ano.textContent = new Date().getFullYear();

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
      var linhas = [
        "Pedido de assistência - AMPLA",
        nome ? "Nome: " + nome : null,
        "Telefone: " + tel,
        d.get("email") ? "Email: " + d.get("email") : null,
        d.get("localidade") ? "Localidade: " + d.get("localidade") : null,
        "Serviço: " + (d.getAll("servico").join(", ") || "Não indicado"),
        d.get("pedido") ? "Pedido: " + d.get("pedido") : null,
        (d.get("mensagem") || "").trim() ? "Mensagem: " + d.get("mensagem").trim() : null
      ].filter(Boolean).join("\n");
      if (via === "mail") {
        location.href = "mailto:" + EMPRESA.email + "?subject=" + encodeURIComponent("Pedido de assistência - " + nome) + "&body=" + encodeURIComponent(linhas);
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
