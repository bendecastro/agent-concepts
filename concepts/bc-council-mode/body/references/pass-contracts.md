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

Task text:

- inspect supplied evidence directly
- do not ask other advisors or read peer reports
- stay read-only
- do not spawn children
- return only the structured report
- keep the report under about 600 words

For external runners, say: `Return only JSON matching this shape. Do not wrap it in Markdown.` Include any evidence they cannot read with tools.

## Pass 1 aggregate receipt

Return one aggregate receipt. Preserve result order or map it by stable key.

Before reducing the workflow results to reports, build `attemptByKey` in the workflow: for each result, extract the permitted [Attempt fields](../contributions.md#record-v1) using the actual harness fields and known dispatch facts. This keeps measurements that are only visible during capture. Capture each attempt separately, including failures and fallbacks; if an attempt returned no result, retain only the known facts under that attempt in the permitted run record. Unavailable or withheld measurements stay null.

Construct the attempt row field by field; do not copy the raw result, provider payload, error body or metadata object into the receipt or a file. Apply user restrictions and the report's output gate to telemetry too.

```js
return {
  pass: 1,
  advisors: results.map((result, index) => ({
    key: result.key,
    agent: result.agent,
    requestedContext: roster[index].context ?? "runtime-default-unknown",
    runId: result.runId,
    report: result.structuredOutput ?? result.output,
    attempt: attemptByKey.get(result.key)
  }))
};
```

Do not replace `runtime-default-unknown` with a guessed context.

## Pass 2 challenge

A challenge packet contains only disputed claims, strong conflicting evidence, missing proof, owner decisions, and high-impact risks. Attribute peer content as "another advisor". Do not include full peer reports.

Native Pi advisors receive `pass2OutputSchema`. External runners and fresh external fallbacks receive the same shape as JSON-only task text and no `outputSchema`.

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
          disposition: { enum: ["accept", "reject", "refine", "owner-decision"] },
          reason: { type: "string" },
          sources: { type: "array", items: { type: "string" } }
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

Use stable resume keys such as `cross-oracle`, `phase: "Council pass 2"`, concise labels, and a distinct report path in the run folder per advisor; use the Protocol’s output capture choice for each resume. The aggregate Pass 2 receipt uses the Pass 1 row shape with the new `runId`, `structuredOutput ?? output` and capture-time attempt data for the resume or fallback. Pass 3 resumes those latest ids with new stable keys and captures its own attempt data.

## Advisor profiles

Ready example profiles with distinct stances live in [../examples/agents/](../examples/agents/README.md). Put profiles in the user or project agent directory, not in this skill.
