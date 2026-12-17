# evidence-pinning MCP

MCP server that pins claims (assertions a piece of generated content makes) against
the source evidence that backs them, keeps an append-only provenance log, and checks
sources for decay — retraction, correction, or unreachability — over time. Built as
shared infrastructure: any skill that generates content and needs to enforce "distill,
don't invent" can be a consumer, not just one skill's private database.

## Tools

| Tool | Purpose |
|---|---|
| `register_source` | Register a URL (DOI/PMID auto-extracted, or forced via `id_hint`) as an evidence source. Idempotent — re-registering the same canonical source returns the existing `source_id`. |
| `pin_claim` | Register a claim against one or more already-registered sources, with the excerpt that backs it. Fails if any `source_id` isn't registered — an unsourced claim can't be pinned. Idempotent per `(run_id, text)`. |
| `get_claims` | List every claim pinned for a run, with backing sources (including current decay status) inlined — what a QA gate reads to check a draft against pinned evidence. |
| `verify_claim` | Look up a single claim by `claim_id`, sources inlined. |
| `flag_claim` | Mark a claim flagged (e.g. a QA gate found its excerpt doesn't actually support it). Flagged claims should not proceed downstream. |
| `check_source_decay` | Re-check a source's live status. DOI sources are checked against Crossref (CrossMark `update-to`) for retraction/correction; PMID sources against PubMed (`PublicationType`/`CommentsCorrections`) for the same; plain URLs only for reachability (no general retraction signal exists for arbitrary web content). If a source transitions to `retracted`, every currently-pinned claim citing it is auto-flagged. |
| `get_provenance` | Append-only log for a claim/source/run — which stage touched it, what action, when. |

## Network egress this server needs

`check_source_decay` makes outbound HTTPS calls to `api.crossref.org` (DOI checks) and
`eutils.ncbi.nlm.nih.gov` (PMID checks). For a plain-URL source (no DOI or PMID) it
also requests **the registered URL itself** (HEAD, falling back to GET), so it reaches
whatever public host that source names, and any host it redirects to. In an environment with a default-deny egress
policy, both must be explicitly allowlisted or these checks always come back
`unreachable` — indistinguishable from a genuinely dead source, since a blocked
connection and a dead one look identical from inside the server. Every other tool
(`register_source`, `pin_claim`, `get_claims`, `verify_claim`, `flag_claim`,
`get_provenance`, and the retraction-cascade logic) needs no network access at all.

**What a plain-URL check will not contact.** Before each request, and again for every
redirect hop (followed by hand, at most 5), the URL must be `http` or `https` and every
address its host resolves to must be public. Loopback, private (RFC 1918), carrier-grade
NAT, link-local (including the `169.254.169.254` cloud-metadata address), multicast,
reserved, and the IPv6 equivalents (`::1`, `fc00::/7`, `fe80::/10`, IPv4-mapped forms)
are refused without sending anything: the source is reported `unreachable` with a
`not checked: ...` detail. To check sources on your own network, set
`EVIDENCE_ALLOW_PRIVATE_URLS=1` in the server's environment; the scheme rule still applies.
Known gap: the host is resolved by the guard and again by `fetch`, so a DNS server that
answers differently the second time (DNS rebinding) is not stopped.

## Install

```bash
cd mcp/evidence-pinning
npm install
npm run build
```

## Configure (Claude Code)

**Recommended — via the CLI:**
```bash
claude mcp add evidence-pinning \
  -s user \
  -e EVIDENCE_STORE_PATH=/absolute/path/to/your/evidence-store \
  -- node /absolute/path/to/agent-skills/mcp/evidence-pinning/dist/index.js
```
`-s user` registers the server at the user level and writes to `~/.claude.json` for you.
If `node` isn't found on `PATH` when Claude Code runs it, use `which node`'s output as
the command instead of the bare `node`.

**Manual** — add this to `~/.claude.json` yourself:
```json
{
  "mcpServers": {
    "evidence-pinning": {
      "command": "node",
      "args": ["/absolute/path/to/agent-skills/mcp/evidence-pinning/dist/index.js"],
      "env": {
        "EVIDENCE_STORE_PATH": "/absolute/path/to/your/evidence-store"
      }
    }
  }
}
```

Then verify inside Claude Code:
```
/mcp
```

## Storage

Plain JSON files under `EVIDENCE_STORE_PATH`, created on first run — no database:

```
sources.json        # source_id -> Source record
claims.json         # claim_id  -> Claim record
provenance.jsonl     # append-only event log, one JSON object per line
```

Consistent with this repo's git-diffable-plain-files preference elsewhere
(`wiki-warehouse`'s `manifest.json`). Writes to the two JSON maps are atomic
(temp file + rename); the provenance log is append-only by design.

## Security

- Runs locally over STDIO — no inbound network exposure
- The only outbound calls are `check_source_decay`'s Crossref/PubMed/URL checks (see above)
- No path-traversal surface — this server doesn't touch arbitrary filesystem paths the way `obsidian-vault` does; all reads/writes are confined to the three files under `EVIDENCE_STORE_PATH`

## Known limitations

- **Crossref retraction detection is verified for one paper and one type.** The
  classifier reads `message["updated-by"]` (updates made to this work by other records).
  A live response for a known-retracted paper (Wakefield et al. 1998,
  `10.1016/S0140-6736(97)11096-0`, retracted 2010), fetched from a GitHub Actions run on
  2026-12-17, lists the retraction there (source `retraction-watch`) and has no `update-to`.
  The first version read `update-to` from the CrossMark docs and reported that paper as
  active, so a retracted DOI would have passed every check; that shipped unnoticed
  because the fixtures encoded the same wrong field. `update-to` is deliberately not read:
  it lists what a work updates in other works, so a retraction notice would be marked
  retracted. Types other than `retraction` and `correction` (removal, withdrawal,
  expression_of_concern, ...) come from Crossref's documented vocabulary and have not been
  seen live; an unrecognized type is treated as active rather than guessed at.
- **PubMed XML parsing is regex-based, not a real XML parser** (no XML dependency in
  this repo yet). Works for PubMed's typical flat tag structure; would miss a
  namespaced or attribute-heavy variant of the same fields.
- **Plain-URL sources can only ever become `unreachable`, never `retracted`/`updated`**
  — there's no general-purpose "was this page retracted" signal for arbitrary web
  content, unlike DOI/PMID sources.
