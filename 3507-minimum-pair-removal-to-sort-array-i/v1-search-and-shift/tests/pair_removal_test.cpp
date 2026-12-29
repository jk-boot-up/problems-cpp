#include "../src/pair_removal.hpp"

#include "check.hpp"

static PairRemoval solution;

TEST(examples) {
    expectEqual(2, solution.minimumPairRemoval({5, 2, 3, 1}));
    expectEqual(0, solution.minimumPairRemoval({1, 2, 2}));
    expectEqual(1, solution.minimumPairRemoval({2, 1}));
    expectEqual(0, solution.minimumPairRemoval({7}));
    expectEqual(4, solution.minimumPairRemoval({3, -2, 4, -5, 1}));
}
