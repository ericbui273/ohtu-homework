# String Query Language

The query language converts a human-readable query string into an existing matcher object. Call `parse(...)` directly and pass the returned matcher to `Statistics.matches(...)`; no `build()` call is needed by the caller.

```python
from query_parser import parse

matcher = parse("team = NYR and goals >= 10 and goals < 20")
matching_players = statistics.matches(matcher)
```

## Syntax

A query consists of clauses separated by `and` or `or`. Boolean keywords are case-insensitive, and surrounding whitespace is allowed.

```text
query      ::= alternative ( "or" alternative )*
alternative ::= clause ( "and" clause )*
clause      ::= team-clause | numeric-clause
team-clause ::= "team" "=" team-name
numeric-clause ::= attribute operator integer
```

The supported numeric attributes are:

- `goals`
- `assists`
- `points`

The supported operators are `=`, `>=`, `>`, `<=`, and `<`.

### Examples

```text
team = NYR
team = NYR and goals >= 10 and goals < 20
assists >= 20 or points >= 50
team = PHI and assists >= 10 and goals < 10 or team = EDM and points >= 50
```

`and` binds more tightly than `or`. For example:

```text
team = NYR and goals >= 10 or team = EDM and goals >= 50
```

means:

```text
(team = NYR AND goals >= 10) OR (team = EDM AND goals >= 50)
```

## Operator mapping

All comparisons are translated into the existing `HasAtLeast` and `HasFewerThan` matcher methods. Integer comparisons use an inclusive lower bound or an exclusive upper bound:

| Query | Equivalent `QueryBuilder` operations |
|---|---|
| `goals = 10` | `has_at_least(10, "goals").has_fewer_than(11, "goals")` |
| `goals >= 10` | `has_at_least(10, "goals")` |
| `goals > 10` | `has_at_least(11, "goals")` |
| `goals <= 10` | `has_fewer_than(11, "goals")` |
| `goals < 10` | `has_fewer_than(10, "goals")` |

Team clauses are translated to `plays_in(team-name)`.

## Structure

The implementation is deliberately small and uses the existing fluent query builder rather than recreating matcher behavior:

- `src/query_parser.py` validates and parses query strings.
- `src/query_builder.py` creates immutable chains of existing matcher objects.
- `src/matchers.py` contains `And`, `Or`, `PlaysIn`, `HasAtLeast`, and `HasFewerThan`.
- `src/statistics.py` passes the final matcher to `Statistics.matches(...)`.
- `tests/test_query_parser.py` verifies team, numeric, Boolean, validation, and integration behavior.

```mermaid
flowchart LR
    A[Query string] --> B[query_parser.parse]
    B --> C{or operator}
    C -->|no| D[Build AND chain]
    C -->|yes| E[Build each AND chain]
    D --> F[QueryBuilder]
    E --> F
    F --> G[QueryBuilder.build]
    G --> H[Matcher object]
    H --> I[Statistics.matches]
```

## Parsing flow

```mermaid
sequenceDiagram
    actor Caller
    participant Parser as query_parser.parse
    participant Builder as QueryBuilder
    participant Matchers as matcher classes

    Caller->>Parser: parse(query_string)
    Parser->>Parser: Split on or
    Parser->>Parser: Split alternatives on and
    Parser->>Parser: Parse each attribute/operator/value clause
    Parser->>Builder: Apply plays_in / has_at_least / has_fewer_than
    Builder->>Matchers: Build existing matcher objects
    Matchers-->>Parser: Matcher instance
    Parser-->>Caller: Matcher instance
```

For a query containing `or`, alternatives are converted into separate `QueryBuilder` chains and combined with `QueryBuilder.one_of(...)`, which uses the existing `Or` matcher.

```mermaid
flowchart TD
    Q["team = NYR and goals >= 10 or team = EDM and goals >= 50"]
    Q --> O[Split at or]
    O --> A["team = NYR and goals >= 10"]
    O --> B["team = EDM and goals >= 50"]
    A --> C[AND builder chain]
    B --> D[AND builder chain]
    C --> E[one_of]
    D --> E
    E --> F[Or matcher]
```

## Validation

Invalid input raises `ValueError`. The parser rejects:

- empty queries;
- missing clause values;
- unknown attributes;
- unsupported operators for a numeric attribute;
- non-integer numeric values;
- missing expressions around `and` or `or`.

Example:

```python
parse("")             # ValueError: Query cannot be empty
parse("name = A")     # ValueError: Unknown attribute: 'name'
parse("goals >= many") # ValueError: Expected an integer value, got 'many'
