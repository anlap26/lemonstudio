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
      status.textContent = "Спасибо. Если адрес верный, письма пойдут после подключения рассылки.";
      return;
    }
    const email = String(data.get("email") || "").trim();
    if (!validEmail(email)) {
      status.className = "status-warn";
      status.textContent = "Нужна настоящая почта, иначе дневные письма некуда слать.";
      return;
    }
    const payload = payloadBuilder();
    if (!payload) {
      status.className = "status-warn";
      status.textContent = "Сначала посчитайте срок — письма привязаны к виду и дате закладки.";
      return;
    }
    payload.email = email;
    payload.name = String(data.get("name") || "").trim();
    const endpoint = (config.mailing.endpoint || "").trim();
    if (!endpoint) {
      status.className = "status-warn";
      status.textContent = "Рассылка ещё не подключена: в js/config.js пустой адрес сервиса, поэтому почта никуда не ушла. Дата и лента дней выше уже ваши. Когда впишете вебхук Formspree, Brevo, MailerLite или Google Apps Script, эта же форма начнёт отправлять подписку. Тексты писем лежат в data/emails/.";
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
        status.textContent = `Сервис ответил ошибкой ${response.status}. Проверьте адрес в js/config.js. Расчёт на странице сохранён, почта могла не записаться.`;
        return;
      }
      status.className = "status-ok";
      status.textContent = "Адрес ушёл в рассылку вместе с видом и датой закладки. Сама страница письма не рассылает: это делает подключённый сервис.";
      form.reset();
    } catch {
      status.className = "status-warn";
      status.textContent = "Не удалось достучаться до сервиса рассылки. Проверьте адрес и что он разрешает запросы с этого сайта. Данные формы на сервер ПавХен не сохраняются.";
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
