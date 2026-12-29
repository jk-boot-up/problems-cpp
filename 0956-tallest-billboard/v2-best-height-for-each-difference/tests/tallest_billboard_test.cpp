#include "../src/tallest_billboard.hpp"

#include "check.hpp"

static TallestBillboard solution;

TEST(examples) {
    expectEqual(6, solution.tallestBillboard({1, 2, 3, 6}));
    expectEqual(10, solution.tallestBillboard({1, 2, 3, 4, 5, 6}));
    expectEqual(0, solution.tallestBillboard({1, 2}));
}
