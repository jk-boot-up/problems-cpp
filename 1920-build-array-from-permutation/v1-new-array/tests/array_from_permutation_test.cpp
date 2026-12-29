#include "../src/array_from_permutation.hpp"

#include "check.hpp"

static ArrayFromPermutation solution;

TEST(examples) {
    expectEqual({0, 1, 2, 4, 5, 3}, solution.buildArray({0, 2, 1, 5, 3, 4}));
    expectEqual({4, 5, 0, 1, 2, 3}, solution.buildArray({5, 0, 1, 2, 3, 4}));
    expectEqual({0}, solution.buildArray({0}));
}
