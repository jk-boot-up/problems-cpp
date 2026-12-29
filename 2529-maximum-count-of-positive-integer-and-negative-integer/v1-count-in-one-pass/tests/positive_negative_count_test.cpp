#include "../src/positive_negative_count.hpp"

#include "check.hpp"

static PositiveNegativeCount solution;

TEST(examples) {
    expectEqual(3, solution.maximumCount({-2, -1, -1, 1, 2, 3}));
    expectEqual(3, solution.maximumCount({-3, -2, -1, 0, 0, 1, 2}));
    expectEqual(4, solution.maximumCount({5, 20, 66, 1314}));
    expectEqual(0, solution.maximumCount({0, 0}));
}
