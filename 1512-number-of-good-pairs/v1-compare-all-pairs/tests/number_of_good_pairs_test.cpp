#include "../src/number_of_good_pairs.hpp"

#include "check.hpp"

static NumberOfGoodPairs solution;

TEST(examples) {
    expectEqual(4, solution.numIdenticalPairs({1, 2, 3, 1, 1, 3}));
    expectEqual(6, solution.numIdenticalPairs({1, 1, 1, 1}));
    expectEqual(0, solution.numIdenticalPairs({1, 2, 3}));
}
