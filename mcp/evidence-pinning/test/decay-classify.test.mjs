// Unit tests for the pure Crossref/PubMed classifiers in decay.ts, against
// fixture response bodies — no network. These fixtures were built from
// a Crossref response shape captured live (Wakefield 1998, `updated-by`) and
// PubMed's documented PublicationType/CommentsCorrections fields, which have NOT
// yet been checked against a live retracted-PMID response — see decay.ts.
// Run with `node decay-classify.test.mjs` (stdlib only, no framework).

import { classifyCrossrefWork, classifyPubmedXml } from "../dist/decay.js";

let passed = 0, failed = 0;
function check(label, condition, detail = "") {
  if (condition) {
    passed++;
  } else {
    failed++;
    console.log(`  FAIL  ${label}${detail ? ` — ${detail}` : ""}`);
    return;
  }
  console.log(`  PASS  ${label}`);
}

console.log("── classifyCrossrefWork ──────────────────────────────────────");

// Shape copied from a LIVE Crossref response for the Wakefield 1998 Lancet
// paper (10.1016/S0140-6736(97)11096-0, retracted 2010), read from a GitHub
// Actions run on 2026-12-17: the retraction is listed under `updated-by`
// (source: retraction-watch), NOT `update-to`. The tail of the retraction
// entry (date-time, timestamp) is reconstructed from its date-parts.
const wakefield = {
  message: {
    DOI: "10.1016/S0140-6736(97)11096-0",
    "updated-by": [
      {
        DOI: "10.1016/s0140-6736(04)15715-2", type: "correction", label: "Correction", source: "retraction-watch",
        updated: { "date-parts": [[2004, 3, 6]], "date-time": "2004-03-06T00:00:00Z", timestamp: 1078531200000 },
        "record-id": 17269,
      },
      {
        DOI: "10.1016/s0140-6736(10)60175-4", type: "retraction", label: "Retraction", source: "retraction-watch",
        updated: { "date-parts": [[2010, 2, 6]], "date-time": "2010-02-06T00:00:00Z", timestamp: 1265414400000 },
      },
    ],
  },
};

const wk = classifyCrossrefWork(wakefield);
check("retracted — real Wakefield response shape (updated-by retraction + older correction)", wk.status === "retracted", JSON.stringify(wk));
check(
  "retraction detail names the field, the type and the date",
  /updated-by/.test(wk.detail) && /retraction/.test(wk.detail) && /2010-02-06/.test(wk.detail),
  wk.detail
);
check(
  "retraction wins regardless of entry order",
  classifyCrossrefWork({ message: { "updated-by": [...wakefield.message["updated-by"]].reverse() } }).status === "retracted"
);

check(
  "active — no updated-by, no relation",
  classifyCrossrefWork({ message: { DOI: "10.1000/xyz1", title: ["A Paper"] } }).status === "active"
);
check(
  "retracted — updated-by type: removal",
  classifyCrossrefWork({ message: { "updated-by": [{ type: "removal" }] } }).status === "retracted"
);
check(
  "retracted — updated-by type: withdrawal",
  classifyCrossrefWork({ message: { "updated-by": [{ type: "withdrawal" }] } }).status === "retracted"
);
check(
  "retracted — updated-by type: partial_retraction",
  classifyCrossrefWork({ message: { "updated-by": [{ type: "partial_retraction" }] } }).status === "retracted"
);
for (const type of ["correction", "erratum", "corrigendum", "clarification", "addendum", "expression_of_concern"]) {
  check(
    `updated — updated-by type: ${type}`,
    classifyCrossrefWork({ message: { "updated-by": [{ type }] } }).status === "updated"
  );
}
check(
  "active — updated-by with an unrecognized type is not guessed at",
  classifyCrossrefWork({ message: { "updated-by": [{ type: "something_new" }] } }).status === "active"
);

// `update-to` lists what THIS work updates in OTHER works. A retraction notice
// carries update-to pointing at the paper it retracts; that must not mark the
// notice itself as retracted.
check(
  "active — a retraction notice (update-to retraction, no updated-by) is not itself retracted",
  classifyCrossrefWork({ message: { DOI: "10.1016/s0140-6736(10)60175-4", "update-to": [{ DOI: "10.1016/S0140-6736(97)11096-0", type: "retraction" }] } }).status === "active"
);

check(
  "retracted — relation is-retracted-by (no updated-by)",
  classifyCrossrefWork({
    message: { relation: { "is-retracted-by": [{ "id-type": "doi", id: "10.1000/notice" }] } },
  }).status === "retracted"
);

check(
  "malformed updated-by entries are skipped, not thrown on",
  (() => {
    try {
      return classifyCrossrefWork({ message: { "updated-by": [null, "retraction", 7, {}, { type: null }] } }).status === "active";
    } catch {
      return false;
    }
  })()
);
check(
  "updated-by that is not an array is ignored",
  classifyCrossrefWork({ message: { "updated-by": { type: "retraction" } } }).status === "active"
);

check(
  "unreachable — no message field at all",
  classifyCrossrefWork({ status: "not-found" }).status === "unreachable"
);

console.log("\n── classifyPubmedXml ─────────────────────────────────────────");

check(
  "active — ordinary journal article",
  classifyPubmedXml(
    `<PubmedArticleSet><PubmedArticle><MedlineCitation><Article>
      <PublicationTypeList><PublicationType>Journal Article</PublicationType></PublicationTypeList>
    </Article></MedlineCitation></PubmedArticle></PubmedArticleSet>`
  ).status === "active"
);

check(
  "retracted — PublicationType: Retracted Publication",
  classifyPubmedXml(
    `<PubmedArticleSet><PubmedArticle><MedlineCitation><Article>
      <PublicationTypeList><PublicationType>Journal Article</PublicationType><PublicationType>Retracted Publication</PublicationType></PublicationTypeList>
    </Article></MedlineCitation></PubmedArticle></PubmedArticleSet>`
  ).status === "retracted"
);

check(
  "retracted — CommentsCorrections RefType=RetractionIn",
  classifyPubmedXml(
    `<PubmedArticleSet><PubmedArticle><MedlineCitation>
      <CommentsCorrectionsList><CommentsCorrections RefType="RetractionIn"><RefSource>J Something. 2022</RefSource></CommentsCorrections></CommentsCorrectionsList>
    </MedlineCitation></PubmedArticle></PubmedArticleSet>`
  ).status === "retracted"
);

check(
  "updated — CommentsCorrections RefType=ErratumIn",
  classifyPubmedXml(
    `<PubmedArticleSet><PubmedArticle><MedlineCitation>
      <CommentsCorrectionsList><CommentsCorrections RefType="ErratumIn"><RefSource>...</RefSource></CommentsCorrections></CommentsCorrectionsList>
    </MedlineCitation></PubmedArticle></PubmedArticleSet>`
  ).status === "updated"
);

check(
  "updated — CommentsCorrections RefType=CorrectionIn",
  classifyPubmedXml(`<CommentsCorrections RefType="CorrectionIn"><RefSource>x</RefSource></CommentsCorrections>`).status === "updated"
);

check(
  "unreachable — no PubmedArticle element (e.g. bad PMID)",
  classifyPubmedXml(`<PubmedArticleSet></PubmedArticleSet>`).status === "unreachable"
);

check(
  "retraction takes precedence when both signals present",
  classifyPubmedXml(
    `<PubmedArticleSet><PubmedArticle><MedlineCitation><Article>
      <PublicationTypeList><PublicationType>Retracted Publication</PublicationType></PublicationTypeList>
    </Article>
    <CommentsCorrectionsList><CommentsCorrections RefType="ErratumIn"><RefSource>x</RefSource></CommentsCorrections></CommentsCorrectionsList>
    </MedlineCitation></PubmedArticle></PubmedArticleSet>`
  ).status === "retracted"
);

console.log(`\n${"─".repeat(62)}\n  ${passed + failed} tests  —  ${passed} passed  —  ${failed} failed`);
if (failed > 0) process.exit(1);
