#include "../src/array_nesting.hpp"

#include "check.hpp"

static ArrayNesting solution;

TEST(examples) {
    expectEqual(4, solution.arrayNesting({5, 4, 0, 3, 1, 6, 2}));
    expectEqual(1, solution.arrayNesting({0, 1, 2}));
    expectEqual(3, solution.arrayNesting({1, 2, 0}));
    expectEqual(2, solution.arrayNesting({1, 0, 3, 2}));
}
