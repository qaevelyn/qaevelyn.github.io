# AGENTS.md: POINTER
The one canonical standing-orders file lives on the owner machine at Repos/Mirror-Project/mirror-food/AGENT ATS DOCS/AGENTS.md. Read it first in every session. It wins every conflict.

For resume, cover letter, receipt and link work, read AGENTS-RESUME-AND-LINKS.md at the root of this repository.

## AMENDMENT 2026-12-31 — BLUE/GREEN DEPLOYMENT RETIRED (supersedes §6.7 and the carried-forward deployment block)

Ruling of the owner, 2026-12-31: there is no longer a blue/green two-lane deployment. The staging lane and the green lane are retired as a doctrine. The branch of record is whatever the repository's current branch is, discovered at runtime with git branch --show-current and never hardcoded. The promotion-on-owner's-word step is retired with the lanes: there is no agent promotion because there are no lanes to promote between. The §6.7 text and the carried-forward deployment block stay in this file as the record of what was true on 2026-11-08; they are superseded by this amendment and must not be cited as current. Every command that discovers a branch does so with --show-current; any command that mentions blue, green, staging-lane promotion, or master-as-green is citing retired doctrine and is a defect. Marker: BLUE-GREEN-RETIRED-2026-12-31.

## AMENDMENT 2026-12-31 — CREATIVE LICENSE: CC BY-NC-ND 4.0 (supersedes the "CC BY-NC 4.0 for papers" line in §4)

Ruling of the owner, 2026-12-31: the creative license of record is CC BY-NC-ND 4.0, matching the Ship 16 spread and the parent index. The §4 line "CC BY-NC 4.0 for papers" is superseded by this amendment; it stays in this file as the record of what was written before. NoDerivatives means derivatives may be made for private use but not shared. The code license remains AGPL-3.0-or-later with the commercial track in LICENSE-COMMERCIAL.md. The Ship 15 spread's "all rights reserved" line is a separate drift, to be repaired to AGPL + commercial + CC BY-NC-ND 4.0 for prose. Marker: LICENSE-ND-RULING-2026-12-31.
