#include "../src/maximum_path_quality.hpp"

#include "check.hpp"

static MaximumPathQuality solution;

TEST(examples) {
    expectEqual(75, solution.maximalPathQuality({0, 32, 10, 43}, {{0, 1, 10}, {1, 2, 15}, {0, 3, 10}}, 49));
    expectEqual(25, solution.maximalPathQuality({5, 10, 15, 20}, {{0, 1, 10}, {1, 2, 10}, {0, 3, 10}}, 30));
    expectEqual(7, solution.maximalPathQuality({1, 2, 3, 4}, {{0, 1, 10}, {1, 2, 11}, {2, 3, 12}, {1, 3, 13}}, 50));
    expectEqual(5, solution.maximalPathQuality({5}, {}, 10));
}
