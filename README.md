# Doctor's Orders

**The addons I use**, collected for **WoW Forever**. Starting with:

- [Grudgekeeper](https://www.curseforge.com/wow/addons/grudgekeeper) — world PvP
  scores, a guild leaderboard and bounties.

This is a collection, not an in-game tool. Its package contains only a TOC
collection marker: no Lua, commands, UI, checklist, status checks, profiles or
bundled addons. Install Grudgekeeper separately through its link for now.

## Test and build

Python 3.10+; standard library only, no dependency installation:

```powershell
python -m unittest discover -s tests -v
python scripts\package.py
Get-FileHash dist\DoctorsOrders.zip -Algorithm SHA256
```

CI runs the same tests and build. The reproducible zip contains only
`DoctorsOrders/DoctorsOrders.toc`, with fixed timestamps, order and permissions.
Scripts, tests, docs and upstream addons are excluded.
The TOC targets Forever 1.60.1 (interface `16001`) and excludes other clients;
see [Forever API guidance](https://warcraft.wiki.gg/wiki/Patch_1.60.1/API_changes)
and [TOC format](https://warcraft.wiki.gg/wiki/TOC_format).

## CurseForge distribution (manual, unverified)

The intended install path is a CurseForge **Required Dependency** relationship,
not bundled code or an in-game installer:

1. Choose license/rights terms and seek approval for a **collection-only,
   metadata-only** Doctor's Orders WoW project. No license grant is selected here.
2. If approved, upload the zip for **Forever 1.60.1**. Set the project's
   **Default Relations** to the existing **Grudgekeeper** project as a
   **Required Dependency**; verify it in each file's **Related Projects**.
   Grudgekeeper is deliberately not a hard WoW TOC dependency.
3. Complete moderation and verify an actual clean CurseForge client installation
   installs Grudgekeeper's compatible Forever file.

[CurseForge's project guide](https://support.curseforge.com/support/solutions/articles/9000197241)
documents automatic client downloads for Required Dependencies;
[file/project fields](https://support.curseforge.com/support/solutions/articles/9000197242-file-project-types-and-additional-fields)
documents Default Relations and file relationships. Those docs establish the
relationship behavior, **not acceptance of a metadata-only collection project**.

Collection-only project approval, WoW client recognition and actual client
auto-install remain **unverified**. No CurseForge project ID, upload or publication
is configured here. No dummy runtime is included to bypass moderation.
