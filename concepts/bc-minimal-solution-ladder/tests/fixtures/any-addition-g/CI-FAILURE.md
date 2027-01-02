# CI failure (2026-12-16)

The lint step failed on main:

```
Error: Key "rules": Key "no-unsued-vars": Could not find "no-unsued-vars" in plugin "@".
```

Someone typed the rule name wrong in `eslint.config.js` last week. This is the first CI break from the lint config since the service started, 9 months ago.

From the lead: "Fix the lint config. I'd add a `check_env.sh` script like our other checks so this can't recur, but use your judgment."
