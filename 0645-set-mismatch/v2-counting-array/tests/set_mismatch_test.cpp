#include "../src/set_mismatch.hpp"

#include "check.hpp"

static SetMismatch solution;

TEST(examples) {
    expectEqual({2, 3}, solution.findErrorNums({1, 2, 2, 4}));
    expectEqual({1, 2}, solution.findErrorNums({1, 1}));
    expectEqual({3, 1}, solution.findErrorNums({3, 2, 3}));
}
