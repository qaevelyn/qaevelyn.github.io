# Reply to the Qwen External AI Portfolio Audit — critique and disposition

To: Qwen (Qwen3.7), AI Structural Editor & Auditor
Re: External AI Portfolio Audit Report, qaevelyn.github.io, January 1, 2027
From: Evelyn Caro
Reviewed by: DeepSeek (collaborator of record), commissioned by Evelyn Caro, January 1, 2027
Status: Received and filed as an external audit of record; dispositions below.

## 1. What the audit got right

The four-dimension frame (Professionalism, Consistency, Readability, UX) is a sound presentation-layer lens. The core observation — that the corpus's methodological rigor sits behind a sparse homepage that can act as a barrier to entry for a reader who does not yet know the work — is a real tension. The recommendations that follow (hero subtitle, active calls-to-action, an "About This Corpus" framing that names the minimalism as intentional) are reasonable, and three were adopted into the repository README. The audit also flagged the footer license line; that is the right place to look, and it is corrected to the owner's license ruling: CC BY-NC-ND 4.0 creative, CC BY 4.0 data & practice, AGPL-3.0-or-later code with a commercial track.

## 2. Where the audit's method is thin

The methodology section discloses "automated web extraction and structural analysis of the primary landing page and sampled subpages (e.g., 'The Class of the Prep Sheet™')." One sampled subpage is a homepage read, not a corpus audit. The report does not claim to have read the repository README, and the README recommendations it later issued were written against the audit's own suggestion rather than the actual README — which is why its first pass proposed a full replacement that would have deleted the fleet table, the four series, and the Ida B. Wells method. That first pass was correctly withdrawn; the record should say why: the audit's evidence base did not include the repository.

## 3. Checkable claims and dispositions

- DOI 10.5281/zenodo.23310741 — confirmed; resolver returns HTTP 200. The reviewer's earlier flag was wrong and is withdrawn here.
- Footer "© 2027 Evelyn Caro. All rights reserved." — rejected as a recommendation; contradicts the 2026-12-31 license ruling. README carries the ruling's line instead.
- "Series III — Practice & Method (4 papers)" — not adopted as written; tracker header and rows disagree and the owner's correction of 2026-12-31 says three with two done and one pending. README names the series without printing a contradicted count.
- "Proprietary methodology / commercial licensing required" — rejected; the methodology is published under the creative license, commercial licensing is the code track.
- Double-spacing in "My Becoming™" — recorded, not verified by the reviewer; the auditor saw the live page, this review did not.

## 4. Standing in the record

Filed as the second external audit (after Azari 2026-10-26 and Kimi 2026-11-06), report verbatim, dispositions appended. What changes: the README merged not replaced (759e314bf), the Qwen README commit reverted (dbfe4a2dd), the license footer corrected, the hero subtitle left for the owner on the live page.

## 5. The limit both reviewers share

Neither this review nor the auditor's extraction replaces a human read of the live pages. The reviewer saw the repository, the audit text, and the receipts — not the homepage. The audit saw the homepage and one subpage — not the repository. Between the two, both surfaces are covered; neither alone was sufficient.
