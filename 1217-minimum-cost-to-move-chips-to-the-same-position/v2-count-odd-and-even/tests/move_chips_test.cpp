#include "../src/move_chips.hpp"

#include "check.hpp"

static MoveChips solution;

TEST(examples) {
    expectEqual(1, solution.minCostToMoveChips({1, 2, 3}));
    expectEqual(2, solution.minCostToMoveChips({2, 2, 2, 3, 3}));
    expectEqual(1, solution.minCostToMoveChips({1, 1000000000}));
    expectEqual(0, solution.minCostToMoveChips({4, 8}));
}
