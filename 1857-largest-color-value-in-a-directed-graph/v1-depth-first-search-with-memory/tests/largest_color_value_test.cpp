#include "../src/largest_color_value.hpp"

#include "check.hpp"

static LargestColorValue solution;

TEST(examples) {
    expectEqual(3, solution.largestPathValue("abaca", {{0, 1}, {0, 2}, {2, 3}, {3, 4}}));
    expectEqual(-1, solution.largestPathValue("a", {{0, 0}}));
    expectEqual(1, solution.largestPathValue("abc", {}));
    expectEqual(2, solution.largestPathValue("aabb", {{0, 2}, {1, 2}, {2, 3}}));
    expectEqual(-1, solution.largestPathValue("aaaa", {{0, 1}, {1, 2}, {2, 1}, {2, 3}}));
}
