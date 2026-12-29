#include "../src/single_number_ii.hpp"

#include "check.hpp"

static SingleNumberII solution;

TEST(examples) {
    expectEqual(3, solution.singleNumber({2, 2, 3, 2}));
    expectEqual(99, solution.singleNumber({0, 1, 0, 1, 0, 1, 99}));
}

TEST(negative) { expectEqual(-4, solution.singleNumber({-2, -2, 1, 1, -4, 1, -2})); }
