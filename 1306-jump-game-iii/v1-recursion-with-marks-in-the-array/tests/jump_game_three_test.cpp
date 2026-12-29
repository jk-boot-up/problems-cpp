#include "../src/jump_game_three.hpp"

#include <vector>

#include "check.hpp"

static JumpGameThree solution;

TEST(examples) {
    expectTrue(solution.canReach(lvalue(std::vector<int>{4, 2, 3, 0, 3, 1, 2}), 5));
    expectTrue(solution.canReach(lvalue(std::vector<int>{4, 2, 3, 0, 3, 1, 2}), 0));
    expectFalse(solution.canReach(lvalue(std::vector<int>{3, 0, 2, 1, 2}), 2));
    expectTrue(solution.canReach(lvalue(std::vector<int>{0}), 0));
}
