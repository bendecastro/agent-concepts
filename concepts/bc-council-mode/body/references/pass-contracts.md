# Council Mode Pass Contracts

Load this before launching council advisors.

## Pass 1 report

Native Pi advisors should receive this `outputSchema`. External runners should receive the same shape as plain JSON text and no `outputSchema`.

```js
const pass1OutputSchema = {
  type: "object",
  required: [
    "recommendation",
    "evidence",
    "assumptions",
    "risks",
    "confidence",
    "challengeClaims",
    "ownerDecisions",
    "changeMyMind"
  ],
  properties: {
    recommendation: { type: "string" },
    evidence: {
      type: "array",
      items: {
        type: "object",
        required: ["claim", "sources"],
        properties: {
          claim: { type: "string" },
          sources: { type: "array", items: { type: "string" } }
        }
      }
    },
    assumptions: {
      type: "array",
      items: {
        type: "object",
        required: ["assumption", "status"],
        properties: {
          assumption: { type: "string" },
          status: { enum: ["verified", "unverified"] }
        }
      }
    },
    risks: { type: "array", items: { type: "string" } },
    confidence: {
      type: "object",
      required: ["level", "reason"],
      properties: {
        level: { enum: ["high", "medium", "low"] },
        reason: { type: "string" }
      }
    },
    challengeClaims: { type: "array", items: { type: "string" }, maxItems: 3 },
    ownerDecisions: { type: "array", items: { type: "string" } },
    changeMyMind: { type: "array", items: { type: "string" } }
  }
};
```

For direct councils, also request the optional `newLeads` list described in Pass 2. Add `pass1OutputSchema.properties.newLeads = pass2OutputSchema.properties.newLeads` before sending the schema (or serializing it for an external runner). Treat supported pass-1 leads as ordinary independent proposals, not `later_lead` events.

Task text:

- inspect supplied evidence directly
- do not ask other advisors or read peer reports
- stay read-only
- do not spawn children
- return only the structured report
- direct councils only: write each `ownerDecisions` entry as a question for the owner plus `changes: <what the answer would change>`
- keep the report under about 600 words

For external runners, say: `Return only JSON matching this shape. Do not wrap it in Markdown.` Include any evidence they cannot read with tools.

## Pass 1 aggregate receipt

Return one aggregate receipt. Preserve result order or map it by stable key.

In the workflow, before reducing results, capture the permitted [Attempt fields](../contributions.md#record-v1) from each harness result and known dispatch facts. Number attempts at launch within each stable seat and pass; record which peer leads each attempt was exposed to from its packet and context. Capture failures before fallback, append the fallback under the same seat, and keep known dispatch facts even when no result returns. Construct the attempt rows field by field, not by copying the raw result, provider payload, error body or metadata object. Apply user restrictions and the report's output gate; unknown or withheld measurements stay null.

Use the first completed reply with a valid report body in launch order per seat and pass, not completion order. For native delivery use `structuredOutput`; for external delivery isolate the JSON body from harness metadata and parse it. An inseparable body, failed or interrupted reply, or invalid report envelope does not qualify. In a decoded report, omitted legacy `newLeads` and individual bad entries are gaps, not reasons to discard unrelated valid entries. Lead mentions seen only in a failed attempt are gaps, not votes. Exposure to a peer lead disqualifies a retry's discovery and rating for that lead even when the retry supplies the selected report.

```js
return {
  pass,
  advisors: roster.map(seat => ({
    key: seat.key,
    agent: seat.agent,
    requestedContext: seat.context ?? "runtime-default-unknown",
    runId: selectedBySeat.get(seat.key)?.runId ?? null,
    report: selectedBySeat.get(seat.key)?.report ?? null, // isolated body only
    attempts: attemptsBySeat.get(seat.key) ?? [] // all launched attempts, in launch order
  }))
};
```

The maps are keyed by stable seat, not attempt key. Carry earlier attempt rows forward if a fallback runs in another workflow. Keep exposure facts in the restricted dispatch record for merge, not as new fields in the contribution JSON. Do not guess missing contexts or duplicate cumulative usage.

## Pass 2 challenge

A challenge packet contains only disputed claims, strong conflicting evidence, missing proof, owner decisions, and high-impact risks. Attribute peer content as "another advisor". Do not include full peer reports.

Native Pi advisors receive `outputSchema: pass2OutputSchema` on the `runs.all` resume or fresh launch entry. External runners, including fresh external fallbacks, get no `outputSchema`; append `Return only JSON matching this schema. Do not wrap it in Markdown.` followed by `JSON.stringify(pass2OutputSchema)` to the same task packet. Include evidence external advisors cannot read. Do not substitute a summary for the schema.

```js
const pass2OutputSchema = {
  type: "object",
  required: ["responses", "recommendationChanged", "outOfScopeFindings"],
  properties: {
    responses: {
      type: "array",
      items: {
        type: "object",
        required: ["claimId", "disposition", "reason", "sources"],
        properties: {
          claimId: { type: "string" },
          disposition: { enum: ["accept", "reject", "refine", "owner-decision", "confirm", "dispute", "no-view"] },
          reason: { type: "string", minLength: 1 },
          sources: { type: "array", items: { type: "string" } },
          strength: { type: "string", minLength: 1 }
        },
        if: { properties: { disposition: { const: "confirm" } } },
        then: { required: ["strength"] }
      }
    },
    newLeads: {
      type: "array",
      items: {
        type: "object",
        required: ["candidate", "sources", "strength"],
        properties: {
          candidate: { type: "string", minLength: 1 },
          sources: { type: "array", minItems: 1, items: { type: "string" } },
          strength: { type: ["string", "null"], minLength: 1 }
        }
      }
    },
    recommendationChanged: {
      type: "object",
      required: ["changed", "reason"],
      properties: {
        changed: { type: "boolean" },
        reason: { type: "string" }
      }
    },
    outOfScopeFindings: { type: "array", items: { type: "string" } }
  }
};
```

Include the applicable instructions in either task packet:

- **Direct:** For each relayed claim use `accept`, `reject`, `refine`, or `owner-decision`. Omit response `strength`; there is no formal tier.
- **Chain:** Answer each relayed claim ID once: `confirm` with a strength from the chain (include any supported refinement in `reason` and its citations in `sources`), `dispute` with verified sources, or `no-view` with a one-line reason. Omit response `strength` except for `confirm`. `owner-decision` carries evidence, not a vote. Include the chain's candidate format and allowed strengths in the packet, not the direct dispositions.
- **Both:** Ask for separate `newLeads` on each existing later pass, including fallbacks. Each entry has `candidate` (direct: name and describe the claim; chain: use its candidate block apart from Evidence and Strength), `sources` (citations plus any required supporting excerpts), and `strength` (chain's own label, or `null` for direct). Use `[]` for no leads; a missing field means no lead data supplied, not a confirmed empty list. Keep refinements on their original claims and excluded findings in `outOfScopeFindings`.

Use stable resume keys such as `cross-oracle`, `phase: "Council pass 2"`, and distinct capture paths/keys per attempt under the same seat in the run folder. Use the Protocol’s output capture choice. Passes 2 and 3 use the [same receipt](#pass-1-aggregate-receipt), preserving every attempt, and pass 3 uses new stable keys.

## Advisor profiles

Ready example profiles with distinct stances live in [../examples/agents/](../examples/agents/README.md). Put profiles in the user or project agent directory, not in this skill.
