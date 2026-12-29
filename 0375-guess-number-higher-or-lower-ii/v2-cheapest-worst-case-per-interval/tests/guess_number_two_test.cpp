#include "../src/guess_number_two.hpp"

#include "check.hpp"

static GuessNumberTwo solution;

TEST(examples) {
    expectEqual(16, solution.getMoneyAmount(10));
    expectEqual(0, solution.getMoneyAmount(1));
    expectEqual(1, solution.getMoneyAmount(2));
    expectEqual(10, solution.getMoneyAmount(7));
}
