#include "../src/heaters.hpp"

#include "check.hpp"

static Heaters solution;

TEST(examples) {
    expectEqual(1, solution.findRadius({1, 2, 3}, {2}));
    expectEqual(1, solution.findRadius({1, 2, 3, 4}, {1, 4}));
    expectEqual(3, solution.findRadius({1, 5}, {2}));
    expectEqual(0, solution.findRadius({1, 2, 3}, {3, 2, 1}));
    expectEqual(9, solution.findRadius({1, 10}, {10}));
}
