#include "../src/random_pick_with_weight.hpp"

#include <random>
#include <vector>

#include "check.hpp"

TEST(examples) {
    expectEqual(0, RandomPickWithWeight({1}).pickIndex());
    RandomPickWithWeight solution({1, 3, 6}, std::mt19937(7));
    std::vector<int> seen(3);
    for (int i = 0; i < 100'000; ++i) ++seen[solution.pickIndex()];
    expectNear(10'000, seen[0], 700);
    expectNear(30'000, seen[1], 1000);
    expectNear(60'000, seen[2], 1000);
}
