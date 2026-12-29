#include "../src/changing_keys.hpp"

#include "check.hpp"

static ChangingKeys solution;

TEST(examples) {
    expectEqual(2, solution.countKeyChanges("aAbBcC"));
    expectEqual(0, solution.countKeyChanges("AaAaAaaA"));
    expectEqual(0, solution.countKeyChanges("x"));
}
