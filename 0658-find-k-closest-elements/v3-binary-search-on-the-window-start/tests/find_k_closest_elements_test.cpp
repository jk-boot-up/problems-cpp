#include "../src/find_k_closest_elements.hpp"

#include "check.hpp"

static FindKClosestElements solution;

TEST(examples) {
    expectEqual({1, 2, 3, 4}, solution.findClosestElements({1, 2, 3, 4, 5}, 4, 3));
    expectEqual({1, 1, 2, 3}, solution.findClosestElements({1, 1, 2, 3, 4, 5}, 4, -1));
    expectEqual({3, 4}, solution.findClosestElements({1, 3, 4, 8}, 2, 5));
}
