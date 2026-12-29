#include "../src/reverse_pairs.hpp"

#include "check.hpp"

static ReversePairs solution;

TEST(examples) {
    expectEqual(2, solution.reversePairs({1, 3, 2, 3, 1}));
    expectEqual(3, solution.reversePairs({2, 4, 3, 5, 1}));
    expectEqual(0, solution.reversePairs({2147483647, 2147483647, 2147483647}));
    expectEqual(1, solution.reversePairs({-5, -5}));
    expectEqual(0, solution.reversePairs({7}));
}
