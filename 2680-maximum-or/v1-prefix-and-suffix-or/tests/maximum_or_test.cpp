#include "../src/maximum_or.hpp"

#include "check.hpp"

static MaximumOr solution;

TEST(examples) {
    expectEqual(30LL, solution.maximumOr({12, 9}, 1));
    expectEqual(35LL, solution.maximumOr({8, 1, 2}, 2));
    expectEqual(32768000000000LL, solution.maximumOr({1000000000}, 15));
}
