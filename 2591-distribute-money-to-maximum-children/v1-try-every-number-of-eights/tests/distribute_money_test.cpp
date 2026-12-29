#include "../src/distribute_money.hpp"

#include "check.hpp"

static DistributeMoney solution;

TEST(examples) {
    expectEqual(1, solution.distMoney(20, 3));
    expectEqual(2, solution.distMoney(16, 2));
    expectEqual(-1, solution.distMoney(2, 3));
    expectEqual(1, solution.distMoney(17, 2));
    expectEqual(0, solution.distMoney(12, 2));
    expectEqual(0, solution.distMoney(3, 3));
}
