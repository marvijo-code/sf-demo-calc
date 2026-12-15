# sf-demo-calc

A tiny calculator library. It exists so a software factory can be watched
fixing a real bug on GitHub, step by step, in public.

## Functions

- `add(a, b)`, `sub(a, b)`, `mul(a, b)`, `divide(a, b)`, `median(values)`

Example: `divide(10, 0)` - today this crashes with a raw error.
The fix is tracked in the issues.

## Run the tests

```
python -m pytest -q
```
