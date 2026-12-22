# Statistics standard

1. **Traceable.** Open the original publication. A news report or search snippet is not a source.
2. **Tiered.** `primary` (UN agency, government, the body that measured it), `institution` (World Bank style compilers, peer-reviewed work), `secondary` (all else). A secondary figure needs a second, independent source.
3. **Defined.** State unit, population, place, period and whether it is a count, estimate or projection.
4. **Fresh.** Use the latest release. Say why if it is over three years old.
5. **Comparable.** Compare only like with like: same definition, unit and method.
6. **Honest.** Give ranges and disagreements between sources. Correlation is not cause. No cherry-picked start year.
7. **Speakable.** Round for the ear without changing the meaning. At most three numbers per speech.

## `run/data.json`

```json
[{"id": "D1", "claim": "what the number shows", "value": 0, "unit": "people", "place": "...",
  "year": 2025, "kind": "count", "tier": "primary", "sources": ["https://..."],
  "compare": {"value": 0, "year": 2020}, "caveat": ""}]
```

`kind` is `count`, `estimate` or `projection`. `compare` is optional and must use the same definition.
