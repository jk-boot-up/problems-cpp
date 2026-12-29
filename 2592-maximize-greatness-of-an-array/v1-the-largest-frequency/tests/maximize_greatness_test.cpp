#include "../src/maximize_greatness.hpp"

#include "check.hpp"

static MaximizeGreatness solution;

TEST(examples) {
    expectEqual(4, solution.maximizeGreatness({1, 3, 5, 2, 1, 3, 1}));
    expectEqual(3, solution.maximizeGreatness({1, 2, 3, 4}));
    expectEqual(0, solution.maximizeGreatness({5, 5, 5}));
}
