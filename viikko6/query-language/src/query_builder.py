from matchers import And, HasAtLeast, PlaysIn, Not, HasFewerThan, All, Or

class QueryBuilder:
    def __init__(self, query=And, matchers=()):
        self._query = query
        self._matchers = matchers

    def plays_in(self, team):
        matchers = self._matchers + (PlaysIn(team),)
        return QueryBuilder(self._query, matchers)

    def has_at_least(self, value, attr="goals"):
        matchers = self._matchers + (HasAtLeast(value, attr),)
        return QueryBuilder(self._query, matchers)

    def has_fewer_than(self, value, attr="goals"):
        matchers = self._matchers + (HasFewerThan(value, attr),)
        return QueryBuilder(self._query, matchers)

    def one_of(self, *builders):
        matchers = ()
        for builder in builders:
            matchers += (builder.build(),)
        return QueryBuilder(self._query, (Or(*matchers),))

    def build(self):
        return self._query(*self._matchers)
