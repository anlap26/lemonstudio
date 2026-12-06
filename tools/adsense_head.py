"""Shared Google AdSense head snippet for lemonstudiocy.com.

Keep the loader after Consent Mode v2 defaults (the gtag consent script)
and after /js/ga.js, matching the other generators and cynews24 / mycytax.
Do not add manual ad units here; the loader alone is enough for site review.
"""

ADSENSE_SCRIPT = (
    '<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js'
    '?client=ca-pub-1547877294743851" crossorigin="anonymous"></script>'
)

# Indented the same way as other head scripts in the templates.
ADSENSE_HEAD_LINE = "  " + ADSENSE_SCRIPT


def with_adsense(head_html: str) -> str:
    """Append the AdSense loader if the head fragment does not already have it."""
    if "adsbygoogle.js" in head_html or "ca-pub-1547877294743851" in head_html:
        return head_html
    text = head_html.rstrip("\n")
    if text:
        return text + "\n" + ADSENSE_HEAD_LINE
    return ADSENSE_HEAD_LINE
