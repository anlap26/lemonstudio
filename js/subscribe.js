import { config } from "/js/config.js";

function validEmail(value) {
  return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(value);
}

export function mountSubscribe(form, status, payloadBuilder) {
  if (!form || !status) return;
  form.addEventListener("submit", async (event) => {
    event.preventDefault();
    const data = new FormData(form);
    if (String(data.get("website_url") || "").trim()) {
      status.className = "status-ok";
      status.textContent = "Thanks. Once the mailing list is connected, a real address can receive the letters.";
      return;
    }
    const email = String(data.get("email") || "").trim();
    if (!validEmail(email)) {
      status.className = "status-warn";
      status.textContent = "Use a real email address, or the daily letters have nowhere to go.";
      return;
    }
    const payload = payloadBuilder();
    if (!payload) {
      status.className = "status-warn";
      status.textContent = "Run the calculator first. The letters follow the species and the set date.";
      return;
    }
    payload.email = email;
    payload.name = String(data.get("name") || "").trim();
    const endpoint = (config.mailing.endpoint || "").trim();
    if (!endpoint) {
      status.className = "status-warn";
      status.textContent = "The mailing list is not connected yet: js/config.js has an empty service address, so this email was not sent. The date and the day list above are already yours. When you add a Formspree, Brevo, MailerLite, or Google Apps Script webhook, this same form will subscribe people. The letter text lives in data/emails/.";
      return;
    }
    const button = form.querySelector("button[type=submit]");
    if (button) button.disabled = true;
    const provider = config.mailing.provider;
    const asJson = provider === "apps-script" || provider === "json" || provider === "brevo" || provider === "mailerlite";
    try {
      const response = await fetch(endpoint, {
        method: "POST",
        headers: asJson
          ? { "Content-Type": "application/json", Accept: "application/json" }
          : { Accept: "application/json" },
        body: asJson ? JSON.stringify(payload) : formBody(payload)
      });
      if (!response.ok) {
        status.className = "status-warn";
        status.textContent = `The service returned an error (${response.status}). Check the address in js/config.js. The calculation on this page is still here. The address may not have been saved.`;
        return;
      }
      status.className = "status-ok";
      status.textContent = "The address went to the mailing service with the species and the set date. This page does not send the letters itself. The connected service does.";
      form.reset();
    } catch {
      status.className = "status-warn";
      status.textContent = "The mailing service could not be reached. Check the address and that it allows requests from this site. Pava, Hen & Rooster does not store the form on its own server.";
    } finally {
      if (button) button.disabled = false;
    }
  });
}

function formBody(payload) {
  const body = new FormData();
  Object.entries(payload).forEach(([key, value]) => body.append(key, String(value)));
  return body;
}
