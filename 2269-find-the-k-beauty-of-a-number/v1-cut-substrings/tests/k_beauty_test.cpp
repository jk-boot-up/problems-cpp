#include "../src/k_beauty.hpp"

#include "check.hpp"

static KBeauty solution;

TEST(examples) {
    expectEqual(2, solution.divisorSubstrings(240, 2));
    expectEqual(2, solution.divisorSubstrings(430043, 2));
    expectEqual(1, solution.divisorSubstrings(7, 1));
    expectEqual(1, solution.divisorSubstrings(1000000000, 10));
}
