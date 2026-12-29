#include "../src/fair_candy_swap.hpp"

#include "check.hpp"

static FairCandySwap solution;

TEST(examples) {
    expectEqual({1, 2}, solution.fairCandySwap({1, 1}, {2, 2}));
    expectEqual({1, 2}, solution.fairCandySwap({1, 2}, {2, 3}));
    expectEqual({2, 3}, solution.fairCandySwap({2}, {1, 3}));
    expectEqual({5, 4}, solution.fairCandySwap({1, 2, 5}, {2, 4}));
}
