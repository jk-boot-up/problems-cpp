#include "../src/alternating_groups.hpp"

#include "check.hpp"

static AlternatingGroups solution;

TEST(examples) {
    expectEqual(3, solution.numberOfAlternatingGroups({0, 1, 0, 1, 0}, 3));
    expectEqual(2, solution.numberOfAlternatingGroups({0, 1, 0, 0, 1, 0, 1}, 6));
    expectEqual(0, solution.numberOfAlternatingGroups({1, 1, 0, 1}, 4));
    expectEqual(4, solution.numberOfAlternatingGroups({0, 1, 0, 1}, 3));
}
