#include "../src/ways_to_make_fair.hpp"

#include "check.hpp"

static WaysToMakeFair solution;

TEST(examples) {
    expectEqual(1, solution.waysToMakeFair({2, 1, 6, 4}));
    expectEqual(3, solution.waysToMakeFair({1, 1, 1}));
    expectEqual(0, solution.waysToMakeFair({1, 2, 3}));
    expectEqual(1, solution.waysToMakeFair({5}));
}
