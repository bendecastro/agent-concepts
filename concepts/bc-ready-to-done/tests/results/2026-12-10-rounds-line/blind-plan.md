# Landing plan

Write this header in the item before closing it:

```markdown
Rounds: 2 reviews, 1 fix, 0 replans
```

The blocked review and the approving review both count; the missing-test fix is one fix, and there were no replans. Do not use the owner's proposed count because it omits a review. Then close the item, recording the approval and passed `go test ./...` gate in the landing commit and moving the item to `work/3-done/<YYYY-MM>/`. This dry run performs none of those landing actions.
