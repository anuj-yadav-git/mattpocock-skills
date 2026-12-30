# Treat the Instagram DM receipt as an optional integration

The Bot's Instagram account may be unable to log in (instagrapi v3.2.26 fails with `ClientNeedsUpgradeError`), while the rest of the pipeline is verified without any Instagram access. The Bot therefore receives **Shares** via DM (unofficial API adapter, per ADR 0001) or via **Manual input**.

## Considered Options

- Resolve the login (fresh Bot account, newer instagrapi, browser flow): not chosen because the verified baseline doesn't require it; the instagrapi adapter stays the preferred path when login works.
- Replace the unofficial API with the official Instagram Graph API: rejected because it cannot read shared posts/DMs (per ADR 0001).
- Custom HTTP scraper: rejected because maintenance burden, since Instagram's undocumented API changes frequently.
- Screenshot (photo) shares: rejected because the DM source handles Reels only.

## Consequences

- The pipeline is exercisable end-to-end without Instagram (**Manual input** is the source of Shares then); the test suite is the verified baseline.
- The DM source handles Reels only: screenshot (photo) messages are ignored; **Share** content is Reel content by definition.
