#include "../src/pairs_divisible_by60.hpp"

#include "check.hpp"

static PairsDivisibleBy60 solution;

TEST(examples) {
    expectEqual(3, solution.numPairsDivisibleBy60({30, 20, 150, 100, 40}));
    expectEqual(3, solution.numPairsDivisibleBy60({60, 60, 60}));
    expectEqual(0, solution.numPairsDivisibleBy60({1}));
    expectEqual(1,
                solution.numPairsDivisibleBy60({418, 204, 77, 278, 239, 457, 284, 263, 372, 279, 476, 416, 360, 18}));
}
