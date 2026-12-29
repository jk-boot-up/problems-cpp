#include "../src/good_array.hpp"

#include "check.hpp"

static GoodArray solution;

TEST(examples) {
    expectTrue(solution.isGoodArray({12, 5, 7, 23}));
    expectTrue(solution.isGoodArray({29, 6, 10}));
    expectFalse(solution.isGoodArray({3, 6}));
    expectTrue(solution.isGoodArray({1}));
    expectTrue(solution.isGoodArray({6, 10, 15}));
}
