#include "../src/contiguous_array.hpp"

#include "check.hpp"

static ContiguousArray solution;

TEST(examples) {
    expectEqual(2, solution.findMaxLength({0, 1}));
    expectEqual(2, solution.findMaxLength({0, 1, 0}));
    expectEqual(6, solution.findMaxLength({0, 1, 1, 1, 1, 1, 0, 0, 0}));
    expectEqual(6, solution.findMaxLength({0, 0, 1, 0, 0, 0, 1, 1}));
    expectEqual(0, solution.findMaxLength({1, 1, 1}));
}
