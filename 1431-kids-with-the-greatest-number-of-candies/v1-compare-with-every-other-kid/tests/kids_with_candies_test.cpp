#include "../src/kids_with_candies.hpp"

#include "check.hpp"

static KidsWithCandies solution;

TEST(examples) {
    expectEqual({true, true, true, false, true}, solution.kidsWithCandies({2, 3, 5, 1, 3}, 3));
    expectEqual({true, false, false, false, false}, solution.kidsWithCandies({4, 2, 1, 1, 2}, 1));
}
