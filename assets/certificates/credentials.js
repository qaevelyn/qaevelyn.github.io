/* ============================================================
   CREDENTIALS WALL — data + renderer (single file to edit)
   ------------------------------------------------------------
   TO ADD A CREDENTIAL WHEN A NEW ONE LANDS:
     1. find the right group below (or add a new group block),
     2. copy one { ... } item inside that group's items,
     3. change name / issuer / date / href — add img only if
        you have a picture saved in assets/certificates/,
     4. save, commit, push. The wall re-paginates itself:
        new pages and the footer count update automatically.
   Fields per item:
     name   (required)  certificate or badge title
     href   (required)  verify link (Credly badge or Coursera verify URL)
     date   (optional)  'YYYY-MM-DD' — shown when present
     issuer (optional)  shown under the name
     img    (optional)  path to badge/certificate image
     pdf    (optional)  path to certificate PDF (adds a PDF link)
     kind   (optional)  'cert' = framed card, 'badge' = grid tile
     compact(optional)  true = badge art at badge scale inside the
                         framed card (max 180px, centered) - for Credly
                         badge views that lead a track
   Group fields: title, intro, note (all optional except title).
   Search note: Mir search reads assets/certificates/manifest.json
   (the archival copy with the 5-address records). Keep that file
   in sync when convenient; the wall itself renders from here.
   ============================================================ */
(function () {
  'use strict';

  var GROUPS = [
    {
      title: 'AWS',
      introHTML: '<a href="https://qaevelyn.github.io/assets/evidence/aws-ai-practitioner-score-report-2026-12-25.pdf" target="_blank" rel="noopener">AIF-C01 earned December 25, 2026 · 811/1000 (pass 700)</a> · <a href="https://qaevelyn.github.io/assets/evidence/aws-cloud-practitioner-score-report-2026-11-23.pdf" target="_blank" rel="noopener">CLF-C02 earned November 23, 2026 · 808/1000</a> · re/Start graduate, Cohort 2026-RTT-41',
      items: [
        { name: 'AWS Certified AI Practitioner (AIF-C01)',
          issuer: 'AWS Training and Certification',
          date: '2026-12-25',
          href: 'https://www.credly.com/badges/9c715cc7-197a-4b38-b75c-3a036016f839/public_url',
          img: '/assets/evidence/aws-ai-practitioner-certificate-2026-12-25-preview.png',
          pdf: '/assets/evidence/aws-ai-practitioner-certificate-2026-12-25.pdf',
          kind: 'cert' },
        { name: 'AWS Certified AI Practitioner — badge',
          href: 'https://www.credly.com/badges/9c715cc7-197a-4b38-b75c-3a036016f839/public_url',
          img: '/assets/evidence/aws-certified-ai-practitioner-badge-2026-12-25.png',
          kind: 'badge',
          tally: false  /* badge art view of the certificate card above, not a separate credential */ },
        { name: 'AWS Certified Cloud Practitioner (CLF-C02)',
          issuer: 'AWS Training and Certification',
          date: '2026-11-23',
          href: 'https://www.credly.com/badges/fce280b2-0ee2-47b6-afc9-1e4461fa89d9/public_url',
          img: '/assets/certificates/aws-certified-cloud-practitioner-certificate-2026-11-23-preview.png',
          pdf: '/assets/certificates/aws-certified-cloud-practitioner-certificate-2026-11-23.pdf',
          kind: 'cert' },
        { name: 'AWS Certified Cloud Practitioner — badge',
          href: 'https://www.credly.com/badges/fce280b2-0ee2-47b6-afc9-1e4461fa89d9/public_url',
          img: '/assets/certificates/aws-certified-cloud-practitioner-badge.png',
          kind: 'badge',
          tally: false  /* badge art view of the certificate card above, not a separate credential */ },
        { name: 'AWS re/Start Graduate',
          issuer: 'AWS Training and Certification / Per Scholas',
          date: '2026-11-23',
          href: 'https://www.credly.com/badges/66b4b87a-35d0-4640-b947-232af055d428/public_url',
 img: '/assets/certificates/aws-re-start-graduate.png',
          kind: 'badge' },
        { name: 'Introduction to Generative AI',
          issuer: 'AWS Educate',
          href: 'https://www.credly.com/badges/3836cb8e-2f7f-475c-8b66-98aaab047ff1',
 date: '2026-06-08',
          img: '/assets/certificates/aws-educate-genai-badge.png',
          kind: 'badge' },
        { name: 'AWS Knowledge: Cloud Essentials - Training Badge',
          issuer: 'AWS Training and Certification',
          date: '2026-11-09',
          href: 'https://www.credly.com/badges/3e160882-d2b5-47a2-b295-20fdc3e94115',
          img: '/assets/certificates/aws-knowledge-cloud-essentials-training-badge.png',
 kind: 'badge' },
 { name: 'AWS Knowledge: Amazon ECS - Training Badge',
 issuer: 'AWS Training and Certification',
 date: '2026-11-25',
 href: 'https://www.credly.com/badges/34b118cf-773f-4af2-af0d-a5c37e9afcd8',
 img: '/assets/certificates/aws-knowledge-amazon-ecs-training-badge.png',
 kind: 'badge' },
 { name: 'AWS Knowledge: Amazon EKS - Training Badge',
 issuer: 'AWS Training and Certification',
 date: '2026-11-25',
 href: 'https://www.credly.com/badges/acc90a98-07a0-4ca6-9220-b9bc518a2be3',
 img: '/assets/certificates/aws-knowledge-amazon-eks-training-badge.png',
 kind: 'badge' },
 { name: 'AWS Knowledge: Compute - Training Badge',
 issuer: 'AWS Training and Certification',
 date: '2026-11-25',
 href: 'https://www.credly.com/badges/242f364d-ef57-4aa6-925d-55c8ddb412d2',
 img: '/assets/certificates/aws-knowledge-compute-training-badge.png',
 kind: 'badge' },
 { name: 'AWS Knowledge: Serverless - Training Badge',
 issuer: 'AWS Training and Certification',
 date: '2026-11-25',
 href: 'https://www.credly.com/badges/cdba5060-98ed-4301-beec-5076a7a0e55b',
 img: '/assets/certificates/aws-knowledge-serverless-training-badge.png',
          kind: 'badge' }
      ]
    },

    {
      title: 'Google IT Support Professional Certificate',
      intro: 'All 5 courses complete · professional certificate verified · track finished Nov 7, 2026',
      items: [
        { name: 'Google IT Support Professional Badge',
          issuer: 'Google / Credly',
          href: 'https://www.credly.com/earner/earned/badge/54d035b5-2dbd-4be0-9996-369a0fb03093',
          img: '/assets/certificates/google-it-support-professional-badge.png',
          kind: 'cert',
          compact: true,
          tally: false  /* the Credly badge itself - same credential as the certificate card under it, not counted twice. Compact by owner order 2026-11-09 6:05 PM: badge art at badge scale - the framed card was built for full-width certificate scans and has no size cap of its own. */ },
        { name: 'Google IT Support Professional Certificate (v.3)',
          issuer: 'Google / Coursera',
          date: '2026-11-07',
          href: 'https://www.credly.com/earner/earned/badge/54d035b5-2dbd-4be0-9996-369a0fb03093',
          img: '/assets/certificates/google-it-support-professional-certificate-badge-preview.png',
          pdf: '/assets/certificates/google-it-support-professional-certificate-badge.pdf',
          kind: 'cert' },
        { name: 'Technical Support Fundamentals',
          issuer: 'Google / Coursera',
          date: '2026-10-25',
          href: 'https://coursera.org/verify/TWQ8YQLJHR2Y',
          img: '/assets/certificates/technical-support-fundamentals-certificate-preview.png',
          pdf: '/assets/certificates/technical-support-fundamentals-certificate.pdf',
          kind: 'cert' },
        { name: 'The Bits and Bytes of Computer Networking',
          issuer: 'Google / Coursera',
          date: '2026-11-07',
          href: 'https://coursera.org/verify/OIYANX3TT1TE',
          img: '/assets/certificates/the-bits-and-bytes-of-computer-networking-certificate-preview.png',
          pdf: '/assets/certificates/the-bits-and-bytes-of-computer-networking-certificate.pdf',
          kind: 'cert' },
        { name: 'Operating Systems and You: Becoming a Power User',
          issuer: 'Google / Coursera',
          date: '2026-11-07',
          href: 'https://coursera.org/verify/1DJ6JFPWG8GR',
          img: '/assets/certificates/operating-systems-and-you-becoming-a-power-user-certificate-preview.png',
          pdf: '/assets/certificates/operating-systems-and-you-becoming-a-power-user-certificate.pdf',
          kind: 'cert' },
        { name: 'System Administration and IT Infrastructure Services',
          issuer: 'Google / Coursera',
          date: '2026-11-07',
          href: 'https://coursera.org/verify/3LHPHFR5QG12',
          img: '/assets/certificates/system-administration-and-it-infrastructure-services-certificate-preview.png',
          pdf: '/assets/certificates/system-administration-and-it-infrastructure-services-certificate.pdf',
          kind: 'cert' },
        { name: 'IT Security: Defense against the digital dark arts',
          issuer: 'Google / Coursera',
          date: '2026-11-07',
          href: 'https://coursera.org/verify/T4N4OYJJR7YY',
          img: '/assets/certificates/it-security-defense-against-the-digital-dark-arts-certificate-preview.png',
          pdf: '/assets/certificates/it-security-defense-against-the-digital-dark-arts-certificate.pdf',
          kind: 'cert' },
      ]
    },

    {
      title: 'Google AI',
      intro: '8 courses · 20+ artifacts · Aug 7, 2026',
      items: [
        { name: 'Google AI Professional Badge',
          issuer: 'Google / Credly',
          href: 'https://www.credly.com/badges/1b0f3b19-6f35-486a-85cf-65c1a897676c',
          img: '/assets/certificates/google-ai-professional-badge.png',
          kind: 'cert',
          compact: true,
          tally: false  /* the Credly badge itself - same credential as the certificate card under it, not counted twice. Same setup as the Google IT Support track, owner order 2026-11-09 6:05 PM: badge leads compact, certificate card follows. */ },
        { name: 'Google AI Professional Certificate',
          issuer: 'Google / Coursera',
          date: '2026-08-07',
          href: 'https://www.credly.com/badges/1b0f3b19-6f35-486a-85cf-65c1a897676c',
          img: '/assets/certificates/google-ai-certificate-preview.png',
          pdf: '/assets/certificates/google-ai-professional-certificate.pdf',
          kind: 'cert' },
        { name: 'Google AI Fundamentals',
          href: 'https://www.credly.com/badges/a93bef28-d559-4572-9b98-f5b0c9a637ad',
 date: '2026-08-06',
          img: '/assets/certificates/google-ai-fundamentals.png',
          kind: 'badge' },
        { name: 'AI Essentials',
          href: 'https://www.credly.com/badges/2fc30f89-95bd-42e0-8219-e826a1b68eee',
 date: '2026-08-06',
          img: '/assets/certificates/google-ai-essentials-v1.png',
          kind: 'badge' },
        { name: 'App Building',
          href: 'https://www.credly.com/badges/8d92862f-45d2-43ad-9d3e-de9bbfea967e',
 date: '2026-08-07',
          img: '/assets/certificates/google-ai-for-app-building.png',
          kind: 'badge' },
        { name: 'Content Creation',
          href: 'https://www.credly.com/badges/f1fef12b-3618-49a1-be6e-ea3447f32fdd',
 date: '2026-08-07',
          img: '/assets/certificates/google-ai-for-content-creation.png',
          kind: 'badge' },
        { name: 'Data Analysis',
          href: 'https://www.credly.com/badges/7b038438-9ec9-429a-be0d-47a3e1982c5b',
 date: '2026-08-07',
          img: '/assets/certificates/google-ai-for-data-analysis.png',
          kind: 'badge' },
        { name: 'Writing & Communicating',
          href: 'https://www.credly.com/badges/b48d5eca-9c1f-4a75-9b68-d9326371e6ab',
 date: '2026-08-07',
          img: '/assets/certificates/google-ai-for-writing-and-communicating.png',
          kind: 'badge' },
        { name: 'Prompting Essentials',
          href: 'https://www.credly.com/badges/10455919-25fb-446d-b055-2e25d55a704d',
 date: '2026-08-06',
          img: '/assets/certificates/google-prompting-essentials.png',
          kind: 'badge' }
      ]
    },

    {
      title: 'CompTIA and Cyber Readiness',
      items: [
        { name: 'CompTIA A+ Certified',
          issuer: 'CompTIA',
          href: 'https://www.credly.com/badges/470f60d6-bf36-46f4-8256-81a35364b2ee',
          img: '/assets/certificates/comptia-a-certification.png',
 kind: 'badge' },
 { name: 'Cyber Readiness Program',
 issuer: 'Cyber Readiness Institute',
 href: 'https://verified.sertifier.com/en/verify/85525390663009/',
 img: '/assets/certificates/cri-cyber-readiness-badge-stark.png',
 tally: false,
          kind: 'badge' }
      ]
    },

    {
      title: 'IBM SkillsBuild',
      items: [
        { name: 'Computer Hardware Basics',
          issuer: 'IBM SkillsBuild / Cisco',
          href: 'https://www.credly.com/badges/424ad3cf-4019-43a2-8924-6aa3398132b1',
 date: '2026-01-26',
          img: '/assets/certificates/ibm-computer-hardware-badge.png',
          kind: 'badge' },
        { name: 'Operating Systems Basics',
          issuer: 'IBM SkillsBuild / Cisco',
          href: 'https://www.credly.com/badges/10fda710-2935-430a-971c-6c5b513c7198',
 date: '2026-01-26',
          img: '/assets/certificates/ibm-operating-systems-badge.png',
          kind: 'badge' },
        { name: 'IBM SkillsBuild — LangChain',
          issuer: 'IBM SkillsBuild',
          href: '/assets/certificates/ibm-langchain-certificate.pdf',
          img: '/assets/certificates/ibm-langchain-certificate-preview.png',
          kind: 'cert' },
        { name: 'IBM SkillsBuild — Granite Agentic RAG',
          issuer: 'IBM SkillsBuild',
          href: '/assets/certificates/ibm-granite-agentic-rag-certificate.pdf',
          img: '/assets/certificates/ibm-granite-agentic-rag-certificate-preview.png',
          kind: 'cert' }
      ]
    },

  ];

  /* ---------- renderer: no dependencies, runs synchronously ---------- */

  var CERTS_PER_PAGE = 2;   // framed cards stack vertically
  var BADGES_PER_PAGE = 9;  // 2-column grid, 4 rows

  function esc(s) {
    return String(s).replace(/[&<>"']/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
    });
  }

  var MONTHS = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun',
                'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'];
  function fmtDate(iso) {
    var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(iso || '');
    if (!m) return '';
    return MONTHS[Number(m[2]) - 1] + ' ' + Number(m[3]) + ', ' + m[1];
  }

  function el(html) {
    var d = document.createElement('div');
    d.innerHTML = html;
    return d.firstChild;
  }

  function metaLine(it) {
    var bits = [];
    if (it.issuer) bits.push(esc(it.issuer));
    var d = fmtDate(it.date);
    if (d) bits.push(d);
    var out = bits.join(' · ');
    if (it.href) {
      var label = /\.pdf(\?|#|$)/.test(it.href) ? 'Certificate' : 'Verify';
      out += (out ? ' · ' : '') +
        '<a href="' + esc(it.href) + '" target="_blank" rel="noopener">' + label + '</a>';
    }
    return out;
  }

  function certCard(it) {
    var inner = '';
    if (it.img) {
      var imgStyle = it.compact
        ? ' style="display:block; width:auto; max-width:180px; max-height:180px; height:auto; margin:0 auto;"'
        : '';
      inner += '<a href="' + esc(it.href) + '" target="_blank" rel="noopener">' +
               '<img src="' + esc(it.img) + '" alt="' + esc(it.name) + '"' + imgStyle + '></a>';
      inner += '<div class="cert-cap" style="text-align:center; font-size:0.75rem; margin-top:0.3rem;">' +
               esc(it.name) + '</div>';
    } else {
      inner += '<div class="cred-name"><a href="' + esc(it.href) +
               '" target="_blank" rel="noopener">' + esc(it.name) + '</a></div>';
    }
    if (it.certImg) {
 inner += '<a href="' + esc(it.pdf) + '" target="_blank" rel="noopener"><img src="' + esc(it.certImg) + '" alt="' + esc(it["name"]) + ' certificate" style="display:block; width:100%; max-width:420px; height:auto; margin:0.5rem auto;"></a>';
 }
 if (it.pdf) {
      inner += '<div class="cred-meta"><a href="' + esc(it.pdf) +
               '" target="_blank" rel="noopener">certificate PDF</a></div>';
    }
    inner += '<div class="cert-cap cred-meta" style="text-align:center;">' + metaLine(it) + '</div>';
    return '<div class="cred-frame">' + inner + '</div>';
  }

  function badgeTile(it) {
    if (!it.img) {
      return '<div class="cred-card cred-tile">' +
             '<div class="cred-name"><a href="' + esc(it.href) + '" target="_blank" rel="noopener">' +
             esc(it.name) + '</a></div>' +
             '<div class="cert-cap cred-meta">' + metaLine(it) + '</div></div>';
    }
    return '<a href="' + esc(it.href) + '" target="_blank" rel="noopener" ' +
           'style="text-decoration:none; text-align:center;">' +
           '<img src="' + esc(it.img) + '" alt="' + esc(it.name) + '" ' +
           'style="width:100px; height:auto;">' +
           '<div class="cert-cap" style="font-size:0.7rem; margin-top:0.25rem;">' +
           esc(it.name) + '</div></a>';
  }

  function renderCredentialWall(mount) {
    if (!mount) return;

    var total = 0, newest = '';
    GROUPS.forEach(function (g) {
      (g.items || []).forEach(function (it) {
        if (it.tally === false) return;  /* alternate view of another item, not counted */
        total++;
        if (it.date && it.date > newest) newest = it.date;
      });
    });

    function newSpread(childTitle) {
      var s = el('<div class="spread" data-toc-parent="Certifications" ' +
                 'data-toc-child="' + esc(childTitle) + '"></div>');
      mount.appendChild(s);
      return s;
    }
    function newPage(spread) {
      var p = el('<div class="page"></div>');
      spread.appendChild(p);
      return p;
    }
    function valley(spread) {
      spread.appendChild(el('<div class="valley"></div>'));
    }

    GROUPS.forEach(function (g) {
      var items = (g.items || []).slice();
      var certs = items.filter(function (i) { return i.kind !== 'badge'; });
      var badges = items.filter(function (i) { return i.kind === 'badge'; });
      var spread = null, page = null;

      function ensure(cap) {
        if (!spread) { spread = newSpread(g.title); page = newPage(spread); }
        if (cap && page.__fill >= cap) closePage();
      }
      function closePage() {
        if (page && page.__fill > 0 && spread.children.length < 2) {
          valley(spread); page = newPage(spread);
        } else if (page && page.__fill > 0) {
          spread = newSpread(g.title + ' (cont.)'); page = newPage(spread);
        }
      }

      ensure();
      var h = document.createElement('h3');
      h.style.textAlign = 'center';
      h.textContent = g.title;
      page.appendChild(h);
      if (g.intro || g.introHTML) {
        var p = document.createElement('p');
        p.style.cssText = 'font-size:0.85rem; text-align:center; color:#2c1810; margin:0.5rem 0;';
        if (g.introHTML) { p.innerHTML = g.introHTML; } else { p.textContent = g.intro; }
        page.appendChild(p);
      }

      certs.forEach(function (it) {
        ensure(CERTS_PER_PAGE);
        page.insertAdjacentHTML('beforeend', certCard(it));
        page.__fill = (page.__fill || 0) + 1;
      });

      /* exhibit page then badge-collection page: a group with both gets
         its framed certificates on their own page, badges on the next */
      if (certs.length && badges.length) closePage();

      for (var i = 0; i < badges.length; i += BADGES_PER_PAGE) {
        ensure(BADGES_PER_PAGE);
        var grid = el('<div class="cred-grid"></div>');
        badges.slice(i, i + BADGES_PER_PAGE).forEach(function (b) {
          grid.insertAdjacentHTML('beforeend', badgeTile(b));
        });
        page.appendChild(grid);
        page.__fill = (page.__fill || 0) + badges.slice(i, i + BADGES_PER_PAGE).length;
      }

      if (g.note && page) {
        var n = document.createElement('p');
        n.className = 'cert-cap';
        n.style.cssText = 'font-size:0.8rem; text-align:center; margin-top:1rem;';
        n.textContent = g.note;
        page.appendChild(n);
      }
    });

    if (newest) {
      var lastSpread = mount.querySelectorAll('.spread');
      var last = lastSpread[lastSpread.length - 1];
      var pages = last.querySelectorAll('.page');
      var lp = pages[pages.length - 1];
      var foot = document.createElement('p');
      foot.className = 'cert-cap cred-note';
      foot.textContent = total + ' credentials on the wall · most recent ' +
                         fmtDate(newest) + ' · records: assets/certificates/manifest.json';
      lp.appendChild(foot);
    }
  }

 function learningLine(e) {
 var bits = [esc(e.issuer), fmtDate(e.completed), esc(e.level), esc(e.duration)];
 if (e.score !== null && e.score !== undefined) bits.push('score ' + esc(e.score));
 bits.push(esc(e.track));
 var name = esc(e.title);
 if (e.pdf) name = '<a href="' + esc(encodeURI(e.pdf)) + '" target="_blank" rel="noopener">' + name + '</a>';
 return '<div class="cred-name" style="text-align:center; margin:0.5rem 0;">' + name +
 '<div class="cert-cap cred-meta">' + bits.join(' · ') + '</div></div>';
 }

 function placeLearning(mount, sp) {
 var all = mount.querySelectorAll('.spread');
 var ref = null;
 for (var j = 0; j < all.length; j++) {
 var t = all[j].getAttribute('data-toc-child') || '';
 if (t.indexOf('AWS') === 0 || t.indexOf('Learning record') === 0) ref = all[j];
 }
 if (ref) mount.insertBefore(sp, ref.nextSibling); else mount.appendChild(sp);
}

function renderLearning(mount) {
 if (mount === null || mount === undefined) return;
 Promise.resolve(window.LEARNING || new Array).then(function (rows) {
 rows.sort(function (a, b) { return a.completed < b.completed ? 1 : (a.completed > b.completed ? -1 : 0); });
 var per = 10;
 var spread = null;
 for (var i = 0; i < rows.length; i += per) {
 var n = i / per;
 if (n % 2 === 0) {
 spread = el('<div class="spread" data-toc-parent="Certifications" data-toc-child="' +
 (n === 0 ? 'Learning record' : 'Learning record (cont.)') + '"></div>');
 placeLearning(mount, spread);
 } else {
 spread.appendChild(el('<div class="valley"></div>'));
 }
 var page = el('<div class="page"></div>');
 spread.appendChild(page);
 if (n === 0) {
 var h = document.createElement('h3');
 h.style.textAlign = 'center';
 h.textContent = 'Learning record';
 page.appendChild(h);
 var p = document.createElement('p');
 p.style.cssText = 'font-size:0.85rem; text-align:center; color:#2c1810; margin:0.5rem 0;';
 p.textContent = 'AWS Skill Builder completions · ' + rows.length + ' courses · newest first';
 page.appendChild(p);
 }
 rows.slice(i, i + per).forEach(function (e) {
 page.insertAdjacentHTML('beforeend', learningLine(e));
 });
 }
 }).catch(function (err) { return err; });
 }

 window.renderCredentialWall = function (mount) {
 renderCredentialWall(mount);
 renderLearning(mount);
 };
})();
