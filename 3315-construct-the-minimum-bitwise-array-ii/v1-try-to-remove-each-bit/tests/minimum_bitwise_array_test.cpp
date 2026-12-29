#include "../src/minimum_bitwise_array.hpp"

#include "check.hpp"

static MinimumBitwiseArray solution;

TEST(examples) {
    expectEqual({-1, 1, 4, 3}, solution.minBitwiseArray({2, 3, 5, 7}));
    expectEqual({9, 12, 15}, solution.minBitwiseArray({11, 13, 31}));
    expectEqual({999999936}, solution.minBitwiseArray({999999937}));
}
