#include "../src/maximum_gap.hpp"

#include "check.hpp"

static MaximumGap solution;

TEST(examples) {
    expectEqual(3, solution.maximumGap({3, 6, 9, 1}));
    expectEqual(0, solution.maximumGap({10}));
    expectEqual(0, solution.maximumGap({5, 5, 5}));
    expectEqual(999999999, solution.maximumGap({1, 1000000000}));
    expectEqual(9, solution.maximumGap({15, 1, 24, 3, 6, 2}));
}
