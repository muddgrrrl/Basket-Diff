# Basket-Diff

Compare two sets of item quantities. Enter before or after, item, and integer quantity as three CSV columns. Repeated entries are summed.

## Run locally

Requires Python 3.9 or later. Uses only the standard library.

```sh
python3 main.py example.txt
```

You can also pipe input to standard input. Example output:

```text
tea: +3
```
