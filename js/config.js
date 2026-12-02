/**
 * ПавХен — единая точка настроек рассылки и рекламы.
 * Секреты сюда не кладут: только публичный адрес формы или вебхука.
 * Слоты видео — в data/videos.json.
 * Партнёрские ссылки — в разметке, ищите PARTNER_LINK_SLOT.
 */
export const config = {
  siteName: "ПавХен",
  siteUrl: "https://lemonstudiocy.com",
  donateUrl: "https://whydonate.com/fundraising/safe-garden-for-peacock-pava-hen-on-cyprus",
  social: {
    instagram: "https://www.instagram.com/pavahen/",
    tiktok: "https://www.tiktok.com/@manipura51",
    youtube: "https://www.youtube.com/@ThePeachickclub"
  },
  mailing: {
    /**
     * provider: "" | "formspree" | "brevo" | "mailerlite" | "apps-script" | "json"
     * endpoint: полный URL приёма формы. Пустая строка — форма никуда не отправляет данные.
     * Не вставляйте API-ключи: этот файл виден всем посетителям.
     */
    provider: "",
    endpoint: ""
  },
  adsense: {
    /** Например ca-pub-1234567890123456. Пусто — скрипт рекламы не загружается. */
    client: "",
    slots: {
      "home-inline": "",
      "sidebar": "",
      "article": "",
      "feeding-inline": "",
      "incubator-inline": ""
    }
  }
};
