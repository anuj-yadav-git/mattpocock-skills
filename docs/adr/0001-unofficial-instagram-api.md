# Use the unofficial Instagram API for the Bot

The Bot must receive Reels that users share to it via DM (share sheet → "Send to..." → Bot), but the official Instagram Graph API does not expose access to shared posts/DMs. We therefore access Instagram through the unofficial private API (e.g., instagrapi) with a dedicated Bot account.

## Considered Options

- Official Instagram Graph API: rejected because it cannot read the shared Reel or its media/caption from DMs.
- Unofficial private API (instagrapi): chosen because it can receive the shared Reel and fetch its content; relies on a dedicated Bot account (never the user's main account) and may break when Instagram changes.
