#include "../src/skyline.hpp"

#include "check.hpp"

static Skyline solution;

TEST(examples) {
    expectEqual({{2, 10}, {3, 15}, {7, 12}, {12, 0}, {15, 10}, {20, 8}, {24, 0}},
                solution.getSkyline({{2, 9, 10}, {3, 7, 15}, {5, 12, 12}, {15, 20, 10}, {19, 24, 8}}));
    expectEqual({{0, 3}, {5, 0}}, solution.getSkyline({{0, 2, 3}, {2, 5, 3}}));
}

TEST(nested) {
    expectEqual({{1, 5}, {10, 0}}, solution.getSkyline({{1, 10, 5}, {2, 3, 4}}));
    expectEqual({{1, 3}, {2, 0}}, solution.getSkyline({{1, 2, 1}, {1, 2, 2}, {1, 2, 3}}));
}
