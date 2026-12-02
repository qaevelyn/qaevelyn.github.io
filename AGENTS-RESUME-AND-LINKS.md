RESUME, COVER LETTER AND LINK-RECEIPT WORK: AGENT BRIEFING

PURPOSE
Evelyn Caro's brand is receipts inside documents that work. Every link in a resume or cover letter must open the evidence it names. Broken links in sent documents have cost her credibility, so this briefing sets the process that protects every document before and after it goes out. AGENTS.md wins any conflict with this file.

WHAT EXISTS
1. r/links.txt: one line per slug, formatted as slug, a space, then the destination address. Dots inside addresses are written as _dot_ so chat windows leave them intact. The scripts convert them back.
2. tools/build_redirects.py: reads r/links.txt and writes one redirect page per slug at r/slug/index.html. Current slugs: nist, ship5, ship11, credly, swam, dvs.
3. tools/check_links.py: takes a PDF or a txt list, prints PASS, WARN or FAIL per link, and exits with an error when any FAIL appears. DOI links go to DataCite for the findable state, then the landing page. Credly, Sertifier and LinkedIn answer scripts with 403 and print WARN, meaning open by hand. Zenodo answers scripts with 403, so a registered DOI with a 403 landing prints WARN.
4. .github/workflows/link-watch.yml: a daily GitHub Action that runs the checker on r/links.txt. GitHub runs scheduled workflows only from the default branch.
5. evidence.json: the public evidence index. Receipts live under assets/evidence/.

HOW A SENT DOCUMENT BEHAVES
A sent PDF or DOCX keeps the words and addresses it carried when it left. A redirect address inside it follows whatever r/links.txt holds that day. Edit one line, run the builder, commit and push, and every document already sent follows the new destination. Direct addresses inside sent files stay fixed.

ROUTINE FOR EVERY NEW RESUME OR COVER LETTER
1. Start from the canonical resume and canonical cover letter. Tailor them to the job description after that.
2. Point every evidence link at its r/slug address and print the DOI beside the link text.
3. Run python3 tools/check_links.py on the final PDF and on r/links.txt.
4. Send the file when no FAIL prints. Open each WARN by hand first.
5. Red-team the draft against the job description and the canonical text before handing it over.

RECEIPT RULES
1. SWaM and DVS receipts carry a soft blur over the home-address line only. Private originals live in the Mirror-Project private folder. Publish blurred copies only.
2. The AWS score report is public and unblurred by Evelyn's decision, so readers can verify 808 out of 1000 with a pass mark of 700.
3. Credly is the canonical badge source.
4. Keep the documents in their 3D visual style.

STANDING LAWS
1. Publish nothing on Zenodo without Evelyn's explicit approval.
2. TM GUARD stays active. Add the trademark symbol where the registry requires it. Leave its registry and allowlist unedited and leave no-verify unused.
3. Commands follow the Perfect Command format and AGENTS.md section 2A: pure commands, zero comment lines, no placeholder tokens, no bare braces, no exclamation marks, no backticks, no backslash continuations.
4. Every correction goes through the command line, with no manual web-form edits.
5. Treat Evelyn's reports of what her browser shows as direct answers.

CHAT WINDOW HAZARD
Chat windows flatten indentation, drop empty parentheses after names such as read or split, and rewrite dotted names such as [s.run](https://s.run "source-reference") into link syntax. Write scripts as one-line statements or build addresses from parts. Test every Python file with python3 -m py_compile before committing.

OPEN ITEMS AS OF 2026-12-02
1. The NIST mapping DOI. DataCite lists 10.5281/zenodo.24652173 as findable, and Evelyn reports its Zenodo resolver returns 404. Ask for the DOI shown on the badge of the current Zenodo NIST record, then update r/links.txt, the resume, the cover letter and evidence.json together.
2. tools/check_links.py needs a clean syntax test and a pushed fix before the daily watcher can pass.
3. GitHub Support Ticket 4872567 follow-up is pending. It requests a server-side purge of old commits cde8a8902, e78b50526 and f26da25ff. After Support confirms, open those commit pages in a private window and expect a 404.
4. The SES Senior Technical Writer application, Job ID 1356, is submitted. Later documents use the redirect layer.
