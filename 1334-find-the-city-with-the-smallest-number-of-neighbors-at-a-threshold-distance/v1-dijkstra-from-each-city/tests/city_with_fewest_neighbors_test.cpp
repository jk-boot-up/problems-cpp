#include "../src/city_with_fewest_neighbors.hpp"

#include "check.hpp"

static CityWithFewestNeighbors solution;

TEST(examples) {
    expectEqual(3, solution.findTheCity(4, {{0, 1, 3}, {1, 2, 1}, {1, 3, 4}, {2, 3, 1}}, 4));
    expectEqual(0, solution.findTheCity(5, {{0, 1, 2}, {0, 4, 8}, {1, 2, 3}, {1, 4, 2}, {2, 3, 1}, {3, 4, 1}}, 2));
    expectEqual(2, solution.findTheCity(3, {{0, 1, 1}}, 5));
}
