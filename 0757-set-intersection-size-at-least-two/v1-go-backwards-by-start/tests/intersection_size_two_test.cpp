#include "../src/intersection_size_two.hpp"

#include "check.hpp"

static IntersectionSizeTwo solution;

TEST(examples) {
    expectEqual(5, solution.intersectionSizeTwo({{1, 3}, {3, 7}, {8, 9}}));
    expectEqual(3, solution.intersectionSizeTwo({{1, 3}, {1, 4}, {2, 5}, {3, 5}}));
    expectEqual(5, solution.intersectionSizeTwo({{1, 2}, {2, 3}, {2, 4}, {4, 5}}));
    expectEqual(2, solution.intersectionSizeTwo({{0, 1}}));
}
