# Doctor's Orders

A tiny **WoW Forever-only** companion checklist. The current development/test
target is **1.60.1** (TOC interface `16001`); live-client proof remains pending.
Type `/doctorsorders` or `/docorders` to print the checklist in chat.

The sole recommendation is [Grudgekeeper](https://www.curseforge.com/wow/addons/grudgekeeper):
world PvP scores, a guild leaderboard and bounties. The checklist reports
**missing**, **disabled for this character**, or **installed and enabled**, with
a next step. Installed does not prove that Grudgekeeper loaded or works.
Run the command again to refresh; use `/grudge` to open Grudgekeeper itself.

No profiles, saved settings, automatic enabling, addon downloads, or changes to
other addons. Grudgekeeper is **not** a TOC dependency: this checklist must load
even when it is missing. Other WoW clients are unsupported. Later Forever patches
are not blocked by Lua, though the client may require **Load out of date AddOns**
until the TOC is updated. Future API compatibility remains unverified.

## Install

1. Build the zip below, or obtain a maintainer-provided build.
2. With WoW closed, extract `DoctorsOrders.zip` into your **Forever** client's
   `Interface\AddOns` directory. The result must be
   `Interface\AddOns\DoctorsOrders\DoctorsOrders.toc`, not an extra nested folder.
3. Install Grudgekeeper separately through CurseForge.
4. Start Forever, enable Doctor's Orders in the character's AddOns list, log in,
   and type `/doctorsorders`.

No game installation or download tooling is included.

## Develop and package

Python 3.10+; only tests need the pinned development dependency (Lupa's Lua 5.1
runtime). From the repository root in PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\python -m pip install -r requirements-dev.txt
.\.venv\Scripts\python -m unittest discover -s tests -v
python scripts\package.py
Get-FileHash dist\DoctorsOrders.zip -Algorithm SHA256
```

CI runs the same tests and packaging on Linux. On Linux, replace
`.\.venv\Scripts\python` with `.venv/bin/python`.
Packaging uses only Python's standard library: fixed file order, timestamps and
permissions, no compression, and an explicit runtime-only file list.
Identical source bytes produce identical zip bytes. Tests, docs, CI files and
development dependencies are excluded.

## CurseForge setup (manual; not published by this code)

The companion zip does **not** bundle Grudgekeeper. To provide automatic
installation through the CurseForge client, the maintainer must:

1. Create/obtain approval for the Doctor's Orders WoW project and upload the zip
   for **WoW Forever 1.60.1**, not Retail or Classic.
2. Set the project's **Default Relations** to the existing **Grudgekeeper**
   project as a **Required Dependency**. Verify that required relationship in
   the uploaded file's **Related Projects** settings and on each published file.
3. Publish through CurseForge's normal review flow and verify a clean client
   installation installs both projects. Confirm that the selected Grudgekeeper
   file supports Forever.

[CurseForge dependency guidance](https://support.curseforge.com/support/solutions/articles/9000197241)
states that Required Dependency projects/files are automatically downloaded by
its client; see also
[file fields](https://support.curseforge.com/support/solutions/articles/9000197242-file-project-types-and-additional-fields).
This external relationship is separate from WoW's TOC dependencies.
No companion CurseForge project ID is configured or invented here.
Project approval, upload, relationship configuration and auto-install verification
remain manual and unverified.

## Evidence and remaining checks

Sources checked **2026-12-06**:

- [Forever 1.60.1 API changes](https://warcraft.wiki.gg/wiki/Patch_1.60.1/API_changes):
  interface `16001`, `forever`/`camelot` game type, project constant, and TOC
  exclusion guidance.
- Grudgekeeper's primary-source
  [packaging metadata](https://github.com/vBaustad/Grudgekeeper/blob/34c85c3ec2afc3595e37f78d5e3e3dd394d0f401/.pkgmeta)
  specifies `package-as: Grudgekeeper`; its
  [TOC](https://github.com/vBaustad/Grudgekeeper/blob/34c85c3ec2afc3595e37f78d5e3e3dd394d0f401/Grudgekeeper.toc)
  confirms the name and interface. No upstream addon code is bundled.
- The [Forever UI API definitions](https://github.com/Gethe/wow-ui-source/blob/e52e9b10ac9a55e7e3a7956f407da0872bf8a922/Interface/AddOns/Blizzard_APIDocumentationGenerated/AddOnsDocumentation.lua)
  document `C_AddOns.DoesAddOnExist` and name-first `GetAddOnEnableState`;
  [enable-state constants](https://github.com/Gethe/wow-ui-source/blob/e52e9b10ac9a55e7e3a7956f407da0872bf8a922/Interface/AddOns/Blizzard_APIDocumentationGenerated/AddOnConstantsDocumentation.lua)
  and [character semantics](https://warcraft.wiki.gg/wiki/API_C_AddOns.GetAddOnEnableState)
  establish disabled state and the explicit character argument.

Implemented: slash checklist, runtime guards, mocked-API Lua 5.1 tests,
reproducible packaging and a CI workflow. Mock tests do **not** prove live-client
compatibility. Before release, in Forever 1.60.1 verify the command with
Grudgekeeper absent, disabled for this character, and installed/enabled; check
`/grudge` in the last case, and check that Doctor's Orders is excluded on other
clients. Remote CI must also be observed independently.

No license grant has been selected. The maintainer must choose the intended
license/rights terms before submitting to CurseForge; none are granted here.
