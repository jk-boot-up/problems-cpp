#include "../src/max_points_from_cards.hpp"

#include "check.hpp"

static MaxPointsFromCards solution;

TEST(examples) {
    expectEqual(12, solution.maxScore({1, 2, 3, 4, 5, 6, 1}, 3));
    expectEqual(4, solution.maxScore({2, 2, 2}, 2));
    expectEqual(55, solution.maxScore({9, 7, 7, 9, 7, 7, 9}, 7));
    expectEqual(202, solution.maxScore({1, 79, 80, 1, 1, 1, 200, 1}, 3));
}
