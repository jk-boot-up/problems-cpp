#include "../src/make_array_continuous.hpp"

#include "check.hpp"

static MakeArrayContinuous solution;

TEST(examples) {
    expectEqual(0, solution.minOperations({4, 2, 5, 3}));
    expectEqual(1, solution.minOperations({1, 2, 3, 5, 6}));
    expectEqual(3, solution.minOperations({1, 10, 100, 1000}));
    expectEqual(2, solution.minOperations({7, 7, 7}));
    expectEqual(0, solution.minOperations({5}));
}
