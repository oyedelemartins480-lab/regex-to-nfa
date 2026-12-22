# regex-to-nfa

Thompson construction with diagrams.

## Run

```bash
python thompson.py "a(b|c)*"
```

## Example output

```text
graph LR
  start(( )) --> 0
  12(((12)))
  1 -->|a| 2
  0 -->|&epsilon;| 1
  4 -->|b| 5
  3 -->|&epsilon;| 4
  7 -->|c| 8
  6 -->|&epsilon;| 7
  9 -->|&epsilon;| 3
  9 -->|&epsilon;| 6
  5 -->|&epsilon;| 10
  8 -->|&epsilon;| 10
  11 -->|&epsilon;| 9
```

Paste the output into a Markdown `mermaid` block to see the diagram.

## Concepts practised

- Regular expressions
- Thompson construction
- NFA simulation

## Tests

```bash
pytest
```
