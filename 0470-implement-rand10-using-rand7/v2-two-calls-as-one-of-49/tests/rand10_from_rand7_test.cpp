#include "../src/rand10_from_rand7.hpp"

#include <cstdlib>
#include <vector>

#include "check.hpp"

static Rand10FromRand7 solution;

TEST(examples) {
    std::vector<int> count(11);
    for (int i = 0; i < 100'000; ++i) ++count[solution.rand10()];
    expectEqual(0, count[0]);
    for (int v = 1; v <= 10; ++v) expectTrue(std::abs(count[v] - 10'000) < 800);
}
