#include "../src/lemonade_change.hpp"

#include "check.hpp"

static LemonadeChange solution;

TEST(examples) {
    expectTrue(solution.lemonadeChange({5, 5, 5, 10, 20}));
    expectFalse(solution.lemonadeChange({5, 5, 10, 10, 20}));
    expectFalse(solution.lemonadeChange({10}));
    expectTrue(solution.lemonadeChange({5, 5, 5, 20}));
}
