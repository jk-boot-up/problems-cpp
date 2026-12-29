#include "../src/can_place_flowers.hpp"

#include "check.hpp"

static CanPlaceFlowers solution;

TEST(examples) {
    expectTrue(solution.canPlaceFlowers({1, 0, 0, 0, 1}, 1));
    expectFalse(solution.canPlaceFlowers({1, 0, 0, 0, 1}, 2));
    expectTrue(solution.canPlaceFlowers({0, 0, 1, 0, 0}, 2));
    expectTrue(solution.canPlaceFlowers({0}, 1));
}
