#include "../src/minimize_maximum.hpp"

#include "check.hpp"

static MinimizeMaximum solution;

TEST(examples) {
    expectEqual(5, solution.minimizeArrayValue({3, 7, 1, 6}));
    expectEqual(10, solution.minimizeArrayValue({10, 1}));
    expectEqual(1000000000, solution.minimizeArrayValue({1000000000, 1000000000, 1000000000}));
    expectEqual(3, solution.minimizeArrayValue({0, 0, 8}));
}
