import re

from query_builder import QueryBuilder


NUMERIC_ATTRIBUTES = {"goals", "assists", "points"}


def _parse_clause(clause):
    match = re.fullmatch(r"\s*(\w+)\s*(>=|<=|>|<|=)\s*(.*?)\s*", clause)
    if not match:
        raise ValueError(f"Invalid query clause: '{clause.strip()}'")

    attribute = match.group(1).lower()
    operator = match.group(2)
    value = match.group(3)

    if not value:
        raise ValueError(f"Missing value in clause: '{clause.strip()}'")

    if attribute == "team":
        if operator != "=":
            raise ValueError("Team comparisons must use '='")
        return "team", value

    if attribute not in NUMERIC_ATTRIBUTES:
        raise ValueError(f"Unknown attribute: '{attribute}'")

    try:
        number = int(value)
    except ValueError as error:
        raise ValueError(f"Expected an integer value, got '{value}'") from error

    return attribute, operator, number


def _build_and_chain(text):
    clauses = re.split(r"\s+and\s+", text.strip(), flags=re.IGNORECASE)
    if any(not clause.strip() for clause in clauses):
        raise ValueError("Invalid 'and' expression")

    builder = QueryBuilder()
    for clause in clauses:
        parsed = _parse_clause(clause)

        if parsed[0] == "team":
            builder = builder.plays_in(parsed[1])
            continue

        attribute, operator, value = parsed

        if operator == "=":
            builder = builder.has_at_least(value, attribute)
            builder = builder.has_fewer_than(value + 1, attribute)
        elif operator == ">=":
            builder = builder.has_at_least(value, attribute)
        elif operator == ">":
            builder = builder.has_at_least(value + 1, attribute)
        elif operator == "<=":
            builder = builder.has_fewer_than(value + 1, attribute)
        else:
            builder = builder.has_fewer_than(value, attribute)

    return builder


def parse(query_text):
    """Parse a string query into an existing matcher object."""
    if not isinstance(query_text, str) or not query_text.strip():
        raise ValueError("Query cannot be empty")

    alternatives = re.split(r"\s+or\s+", query_text.strip(), flags=re.IGNORECASE)
    if any(not alternative.strip() for alternative in alternatives):
        raise ValueError("Invalid 'or' expression")

    chains = [_build_and_chain(alternative) for alternative in alternatives]

    if len(chains) == 1:
        return chains[0].build()

    return QueryBuilder().one_of(*chains).build()
