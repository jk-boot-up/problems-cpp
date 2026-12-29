#include "../src/pow_xn.hpp"

#include <climits>

#include "check.hpp"

static PowXN solution;

TEST(examples) {
    expectNear(1024.0, solution.myPow(2.0, 10), 1e-9);
    expectNear(9.261, solution.myPow(2.1, 3), 1e-9);
    expectNear(0.25, solution.myPow(2.0, -2), 1e-12);
}

TEST(extremes) {
    expectEqual(1.0, solution.myPow(1.0, INT_MIN));
    expectEqual(0.0, solution.myPow(2.0, INT_MIN));
    expectEqual(1.0, solution.myPow(5.0, 0));
}
