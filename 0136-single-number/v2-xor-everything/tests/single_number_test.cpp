#include "../src/single_number.hpp"

#include "check.hpp"

static SingleNumber solution;

TEST(examples) {
    expectEqual(1, solution.singleNumber({2, 2, 1}));
    expectEqual(4, solution.singleNumber({4, 1, 2, 1, 2}));
    expectEqual(1, solution.singleNumber({1}));
}

TEST(negatives) { expectEqual(-5, solution.singleNumber({-1, -5, -1})); }
