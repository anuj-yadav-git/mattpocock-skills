# Reel-to-Skill Flow

The flow of discovering GitHub repos/skills from Instagram Reels shared to a Bot, and downloading them into a local folder.

## Language

**Reel**: A short vertical video on Instagram (9:16, typically ≤90 s).
_Avoid_: Video, video post

**Bot**: A dedicated Instagram account that receives shared posts via DM; never the user's main account.
_Avoid_: The user's own account, helper

**Skill**: An installable unit that lives in a GitHub repository and is defined by a SKILL.md (a directory with a SKILL.md manifest, YAML frontmatter with name and description).
_Avoid_: Repo, capability

**Share**: The action of sending a **Reel** to the **Bot** via DM (share sheet → "Send to..." → Bot).
_Avoid_: DM, forwarding

**Queue**: A single global, strict-sequential queue that processes resolved repos one at a time (each repo fully resolved + downloaded before the next starts; order within a reel = order of first mention).
_Avoid_: Parallel queue, job queue
