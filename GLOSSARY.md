# Reel-to-Skill Flow

The flow of discovering GitHub repositories/skills from Instagram Reels shared to a Bot (or provided via **Manual input**), and downloading them into a local folder.

## Language

**Reel**: A short vertical video on Instagram (9:16, typically ≤90 s).
_Avoid_: Video, video post

**Bot**: A dedicated Instagram account that receives shared posts via DM; never the user's main account. The **Bot**'s Instagram access may be unavailable (e.g., login failure); then **Shares** arrive via **Manual input**.
_Avoid_: The user's own account, helper

**Repository**: A GitHub repository referenced by its full name (owner/name); it may or may not contain a **Skill**.
_Avoid_: Repo

**Skill**: An installable unit that lives in a GitHub repository and is defined by a SKILL.md (a directory with a SKILL.md manifest, YAML frontmatter with name and description).
_Avoid_: Repo, capability

**Share**: The Reel content (media, caption, transcript, on-screen text) delivered to the **Bot** via a **Share source** (a shared **Reel** to the **Bot**'s Instagram account, or **Manual input**).
_Avoid_: DM, forwarding

**Share source**: The channel by which a **Share** reaches the **Bot**: a shared **Reel** to the **Bot**'s Instagram account (other message types are ignored), or **Manual input**.
_Avoid_: Channel, route

**Manual input**: A way for a user to provide a **Share** (media URL, with an optional caption) without the **Bot**'s Instagram account.
_Avoid_: CLI input, manual share

**Queue**: A single global, strict-sequential queue that processes resolved repositories one at a time (each repository fully resolved + downloaded before the next starts; order within a reel = order of first mention).
_Avoid_: Parallel queue, job queue
