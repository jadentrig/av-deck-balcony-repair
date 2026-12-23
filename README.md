# Antelope Valley Deck & Balcony Repair

Static referral site for deck and balcony repair in Palmdale and Lancaster, California.

Live site: https://jadentrig.github.io/av-deck-balcony-repair/

This site is a referral guide. It is not a licensed contractor. It does not publish a phone number, street address, contractor license, or customer testimonials.

## Quote form

Paste a Web3Forms access key into `js/config.js`:

```js
window.WEB3FORMS_ACCESS_KEY = "";
```

Until that key is set, the form will not send.

## Local preview

GitHub Pages serves this project under `/av-deck-balcony-repair/`. Internal links use that prefix.

```bash
python3 scripts/build_pages.py
mkdir -p /tmp/pages-root
ln -sfn "$PWD" /tmp/pages-root/av-deck-balcony-repair
python3 -m http.server 8080 --directory /tmp/pages-root
```

Then open http://127.0.0.1:8080/av-deck-balcony-repair/

## Deploy

Push to `main`. GitHub Actions publishes with `.github/workflows/pages.yml`.
