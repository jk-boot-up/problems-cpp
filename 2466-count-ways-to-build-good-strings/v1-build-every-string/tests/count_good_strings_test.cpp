#include "../src/count_good_strings.hpp"

#include "check.hpp"

static CountGoodStrings solution;

TEST(examples) {
    expectEqual(8, solution.countGoodStrings(3, 3, 1, 1));
    expectEqual(5, solution.countGoodStrings(2, 3, 1, 2));
    expectEqual(1, solution.countGoodStrings(4, 5, 4, 3));
}
