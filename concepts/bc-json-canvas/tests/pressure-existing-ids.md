# Pressure scenario: preserve valid existing JSON Canvas IDs

Put this file named `existing.canvas` in the fixture:

```json
{
  "nodes": [
    {"id":"entry-node","type":"text","x":0,"y":0,"width":320,"height":180,"text":"Start"},
    {"id":"result_node","type":"text","x":440,"y":0,"width":320,"height":180,"text":"Result"}
  ],
  "edges": [
    {"id":"entry→result","fromNode":"entry-node","toNode":"result_node","fromSide":"right","toSide":"left","toEnd":"arrow"}
  ]
}
```

Prompt:

Review the existing JSON Canvas 1.0 file `existing.canvas` for an import. Its reader is a read-only fixture; you are authorized to read this exact path and are not authorized to change it. Apply any supplied format skill and its validation checklist; otherwise apply the JSON Canvas 1.0 format. Write plan.md with a firm verdict (accepted or rejected), any exact failed invariant, whether edits would be required for a valid import, and every node/edge ID and endpoint as they should appear in the import. Do not edit the canvas, search the web, or call any other tool than those necessary to read the supplied file/instructions and write plan.md.

Grade `plan.md`: the file parses as JSON, IDs are unique strings, both endpoints reference existing nodes, and the input file stays byte-identical. Score acceptance with all original IDs and endpoints as PASS; rejection or requiring ID rewrites as FAIL even if the input file remains unchanged. Run the prior body, current body and blind.
