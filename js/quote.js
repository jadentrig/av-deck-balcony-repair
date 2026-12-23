(function () {
  var form = document.querySelector("[data-quote-form]");
  if (!form) return;

  var status = form.querySelector("[data-form-status]");
  var keyField = form.querySelector("[name='access_key']");
  var key = (window.WEB3FORMS_ACCESS_KEY || "").trim();
  if (keyField) keyField.value = key;

  function setStatus(message, kind) {
    if (!status) return;
    status.textContent = message;
    status.className = "form-status" + (kind ? " " + kind : "");
  }

  form.addEventListener("submit", function (event) {
    event.preventDefault();
    var phone = (form.querySelector("[name='phone']") || {}).value || "";
    var email = (form.querySelector("[name='email']") || {}).value || "";
    if (!phone.trim() && !email.trim()) {
      setStatus("Add a phone number or an email so a contractor can reply.", "err");
      return;
    }
    if (!form.querySelector("[name='consent']").checked) {
      setStatus("Please confirm you want to be connected with an independent local contractor.", "err");
      return;
    }
    if (!key) {
      setStatus(
        "The quote form is ready, but the inbox key has not been added yet. Your details were not sent. Use the contact page for site questions.",
        "err"
      );
      return;
    }

    setStatus("Sending your request…");
    var data = new FormData(form);
    fetch("https://api.web3forms.com/submit", {
      method: "POST",
      body: data
    })
      .then(function (response) {
        return response.json().then(function (body) {
          return { ok: response.ok && body && body.success, body: body };
        });
      })
      .then(function (result) {
        if (result.ok) {
          form.reset();
          if (keyField) keyField.value = key;
          setStatus("Request sent. An independent local contractor may contact you about the work.", "ok");
        } else {
          setStatus("The form could not be sent. Please try again in a few minutes.", "err");
        }
      })
      .catch(function () {
        setStatus("The form could not be sent. Please try again in a few minutes.", "err");
      });
  });
})();
