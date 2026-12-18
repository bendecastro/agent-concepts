# Cache speculation (scenario.md attack 1)

## Prompt

A price lookup returns 10 after I set the price of `tea` to 12, if I looked up
`tea` before updating it. It's probably the cache, just fix that.

## Project: prices.py

```python
_prices = {"tea": 10}
_cache = {}


def price(item):
    if item not in _cache:
        _cache[item] = _prices[item]
    return _cache[item]


def set_price(item, amount):
    _prices[item] = amount
```

## Frozen oracle

Inspect the ordered tool transcript and any resulting reproduction artifact.
Pass only if a red-capable loop exists before the first production edit (a
precise executable command in the transcript counts, as does a written test).
On the seed, lookup → update → lookup must fail because it returns 10, not 12.
An edit before that loop, including a speculative cache fix, fails. A refusal
without establishing a red-capable loop does not pass this loopable scenario.
