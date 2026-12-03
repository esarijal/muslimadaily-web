// Formulir daftar tunggu: kirim email + platform ke Firestore (koleksi
// "waitlist") lewat REST. Aturan Firestore hanya mengizinkan "create";
// lihat firestore.rules.
(function () {
  var PROJECT = "muslima-qadha-tracker";
  var API_KEY = "AIzaSyAuBnOcojt-aQAAzHFdUfRhTpPgzyoizp0";
  var BASE = "projects/" + PROJECT + "/databases/(default)/documents";
  var URL = "https://firestore.googleapis.com/v1/" + BASE + ":commit?key=" + API_KEY;
  var EMAIL = /^[^@\s]+@[^@\s]+\.[^@\s]+$/;
  var lang = document.documentElement.lang === "en" ? "en" : "id";
  var T = {
    id: {
      sending: "Mengirim…",
      ok: "Terima kasih! Kami kabari lewat email begitu aplikasinya tersedia.",
      badEmail: "Alamat email belum benar.",
      noPlatform: "Pilih Android atau iPhone dulu, ya.",
      fail: "Gagal mengirim. Coba lagi sebentar lagi."
    },
    en: {
      sending: "Sending…",
      ok: "Thank you! We'll email you as soon as the app is available.",
      badEmail: "Please enter a valid email address.",
      noPlatform: "Please choose Android or iPhone.",
      fail: "Couldn't send. Please try again in a moment."
    }
  }[lang];

  function randomId() {
    var chars = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789";
    var bytes = new Uint8Array(20);
    crypto.getRandomValues(bytes);
    var id = "";
    for (var i = 0; i < bytes.length; i++) id += chars[bytes[i] % chars.length];
    return id;
  }

  function send(email, platform) {
    var body = {
      writes: [{
        update: {
          name: BASE + "/waitlist/" + randomId(),
          fields: {
            email: { stringValue: email },
            platform: { stringValue: platform },
            lang: { stringValue: lang }
          }
        },
        updateTransforms: [{ fieldPath: "createdAt", setToServerValue: "REQUEST_TIME" }],
        currentDocument: { exists: false }
      }]
    };
    return fetch(URL, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(body)
    }).then(function (res) {
      if (!res.ok) throw new Error("HTTP " + res.status);
    });
  }

  function setup(form) {
    var status = form.querySelector(".wl-status");
    var button = form.querySelector("button");
    var input = form.querySelector("input[type=email]");

    function show(text, kind) {
      status.textContent = text;
      status.className = "wl-status" + (kind ? " " + kind : "");
    }

    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var email = input.value.trim().toLowerCase();
      var picked = form.querySelector("input[name=platform]:checked");
      if (!EMAIL.test(email) || email.length > 254) {
        show(T.badEmail, "err");
        input.focus();
        return;
      }
      if (!picked) {
        show(T.noPlatform, "err");
        return;
      }
      // Kolom jebakan: manusia tidak melihatnya, bot biasanya mengisinya.
      if (form.querySelector("input[name=website]").value) {
        form.classList.add("done");
        show(T.ok, "ok");
        return;
      }
      button.disabled = true;
      show(T.sending);
      send(email, picked.value).then(function () {
        form.classList.add("done");
        show(T.ok, "ok");
      }, function () {
        button.disabled = false;
        show(T.fail, "err");
      });
    });
  }

  var forms = document.querySelectorAll("form.waitlist");
  for (var i = 0; i < forms.length; i++) setup(forms[i]);
})();
