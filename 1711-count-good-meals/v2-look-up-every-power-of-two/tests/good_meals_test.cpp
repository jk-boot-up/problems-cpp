#include "../src/good_meals.hpp"

#include "check.hpp"

static GoodMeals solution;

TEST(examples) {
    expectEqual(4, solution.countPairs({1, 3, 5, 7, 9}));
    expectEqual(15, solution.countPairs({1, 1, 1, 3, 3, 3, 7}));
    expectEqual(1, solution.countPairs({0, 1}));
    expectEqual(1, solution.countPairs({1048576, 1048576}));
}
