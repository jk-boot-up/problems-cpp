#include "../src/score_below_k.hpp"

#include "check.hpp"

static ScoreBelowK solution;

TEST(examples) {
    expectEqual(6LL, solution.countSubarrays({2, 1, 4, 3, 5}, 10));
    expectEqual(5LL, solution.countSubarrays({1, 1, 1}, 5));
    expectEqual(0LL, solution.countSubarrays({3, 4}, 1));
}
