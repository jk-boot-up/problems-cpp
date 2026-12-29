#include "../src/subset_xor_totals.hpp"

#include "check.hpp"

static SubsetXorTotals solution;

TEST(examples) {
    expectEqual(6, solution.subsetXORSum({1, 3}));
    expectEqual(28, solution.subsetXORSum({5, 1, 6}));
    expectEqual(480, solution.subsetXORSum({3, 4, 5, 6, 7, 8}));
    expectEqual(7, solution.subsetXORSum({7}));
}
