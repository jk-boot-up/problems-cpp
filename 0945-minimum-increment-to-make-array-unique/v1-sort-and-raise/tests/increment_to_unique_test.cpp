#include "../src/increment_to_unique.hpp"

#include "check.hpp"

static IncrementToUnique solution;

TEST(examples) {
    expectEqual(1, solution.minIncrementForUnique({1, 2, 2}));
    expectEqual(6, solution.minIncrementForUnique({3, 2, 1, 2, 1, 7}));
    expectEqual(0, solution.minIncrementForUnique({5}));
    expectEqual(6, solution.minIncrementForUnique({4, 4, 4, 4}));
}
