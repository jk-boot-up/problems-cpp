#include "../src/car_pooling.hpp"

#include "check.hpp"

static CarPooling solution;

TEST(examples) {
    expectFalse(solution.carPooling({{2, 1, 5}, {3, 3, 7}}, 4));
    expectTrue(solution.carPooling({{2, 1, 5}, {3, 3, 7}}, 5));
    expectTrue(solution.carPooling({{2, 1, 5}, {3, 5, 7}}, 3));
    expectTrue(solution.carPooling({{3, 2, 7}, {3, 7, 9}, {8, 3, 9}}, 11));
}
