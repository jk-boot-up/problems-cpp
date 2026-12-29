#include "../src/equal_gcd_subsequences.hpp"

#include "check.hpp"

static EqualGcdSubsequences solution;

TEST(examples) {
    expectEqual(10, solution.subsequencePairCount({1, 2, 3, 4}));
    expectEqual(2, solution.subsequencePairCount({10, 20, 30}));
    expectEqual(50, solution.subsequencePairCount({1, 1, 1, 1}));
    expectEqual(0, solution.subsequencePairCount({7}));
}
