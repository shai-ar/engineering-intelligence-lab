# M02 · Systems programming

[Lab home](../README.md) · [Library](../LIBRARY.md) · [Curriculum](../ENGINEERING-CURRICULUM.md)

**10 required exercises** · Workshop IDs 057–061, 097–101

Run the full module with `python -m lessons.workshop M02` from the Engineering Portfolio root.

## What happens when a message arrives in fragments?

From the root of [Engineering Portfolio](https://github.com/shai-ar/engineering-portfolio), run the following with Python 3.11+ and SQLite. [Setup guide](../START-HERE.md)

```sh
python -m lessons.workshop 058
```

A two-byte length prefix declares a three-byte payload. The parser retains an incomplete frame and returns the extra byte after decoding a complete one.

[Read the exercise](https://github.com/shai-ar/engineering-portfolio/blob/main/lessons/workshop/057-encoding.md) · [Browse the full catalog](https://github.com/shai-ar/engineering-portfolio/tree/main/lessons/workshop) · [Check the assignments](../docs/portfolio-evidence.md)

## Related implementations and reading

- [Bounded circuit breaker](https://github.com/shai-ar/engineering-portfolio/blob/main/lab/resilience.py)
- [Bulkhead and bounded queue](https://github.com/shai-ar/engineering-portfolio/blob/main/lab/industry_patterns.py)

## Further study

Compare buffer ownership and socket handling in C, Rust and Go.
