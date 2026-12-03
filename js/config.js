/**
 * Pava, Hen & Rooster — one place for the mailing list and ads.
 * Do not put secrets here. Only a public form or webhook URL.
 * Video slots live in data/videos.json.
 * Partner links are in the HTML. Search for PARTNER_LINK_SLOT.
 */
export const config = {
  siteName: "Pava, Hen & Rooster",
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
     * endpoint: full URL that receives the form. Empty means the form sends nothing.
     * Do not paste API keys. Everyone can read this file.
     */
    provider: "",
    endpoint: ""
  },
  adsense: {
    /** Example: ca-pub-1234567890123456. Empty means the ad script never loads. */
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
