#include "../src/make_array_increasing.hpp"

#include "check.hpp"

static MakeArrayIncreasing solution;

TEST(examples) {
    expectEqual(3, solution.minOperations({1, 1, 1}));
    expectEqual(14, solution.minOperations({1, 5, 2, 4, 1}));
    expectEqual(0, solution.minOperations({8}));
}
