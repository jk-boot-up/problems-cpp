#include "../src/product_minus_sum.hpp"

#include "check.hpp"

static ProductMinusSum solution;

TEST(examples) {
    expectEqual(15, solution.subtractProductAndSum(234));
    expectEqual(21, solution.subtractProductAndSum(4421));
    expectEqual(0, solution.subtractProductAndSum(7));
    expectEqual(-1, solution.subtractProductAndSum(100000));
}
