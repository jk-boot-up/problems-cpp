#include "../src/equations_possible.hpp"

#include "check.hpp"

static EquationsPossible solution;

TEST(examples) {
    expectFalse(solution.equationsPossible({"a==b", "b!=a"}));
    expectTrue(solution.equationsPossible({"b==a", "a==b"}));
    expectFalse(solution.equationsPossible({"a!=a"}));
    expectFalse(solution.equationsPossible({"a==b", "b!=c", "c==a"}));
    expectTrue(solution.equationsPossible({"a==b", "c!=d", "b==e"}));
}
