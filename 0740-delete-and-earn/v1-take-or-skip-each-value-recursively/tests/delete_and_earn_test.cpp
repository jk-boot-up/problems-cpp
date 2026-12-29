#include "../src/delete_and_earn.hpp"

#include "check.hpp"

static DeleteAndEarn solution;

TEST(examples) {
    expectEqual(6, solution.deleteAndEarn({3, 4, 2}));
    expectEqual(9, solution.deleteAndEarn({2, 2, 3, 3, 3, 4}));
    expectEqual(18, solution.deleteAndEarn({1, 1, 1, 2, 4, 5, 5, 5, 6}));
    expectEqual(1, solution.deleteAndEarn({1}));
}
