#include "../src/super_ugly_number.hpp"

#include "check.hpp"

static SuperUglyNumber solution;

TEST(examples) {
    expectEqual(32, solution.nthSuperUglyNumber(12, {2, 7, 13, 19}));
    expectEqual(1, solution.nthSuperUglyNumber(1, {2, 3, 5}));
    expectEqual(12, solution.nthSuperUglyNumber(10, {2, 3, 5}));
    expectEqual(1024, solution.nthSuperUglyNumber(11, {2}));
}
