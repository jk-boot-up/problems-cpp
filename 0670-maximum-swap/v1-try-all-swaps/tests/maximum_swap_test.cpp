#include "../src/maximum_swap.hpp"

#include "check.hpp"

static MaximumSwap solution;

TEST(examples) {
    expectEqual(7236, solution.maximumSwap(2736));
    expectEqual(9973, solution.maximumSwap(9973));
    expectEqual(9913, solution.maximumSwap(1993));
    expectEqual(98863, solution.maximumSwap(98368));
    expectEqual(0, solution.maximumSwap(0));
}
