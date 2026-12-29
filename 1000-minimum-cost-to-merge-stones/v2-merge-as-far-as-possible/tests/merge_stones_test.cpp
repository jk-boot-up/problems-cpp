#include "../src/merge_stones.hpp"

#include "check.hpp"

static MergeStones solution;

TEST(examples) {
    expectEqual(20, solution.mergeStones({3, 2, 4, 1}, 2));
    expectEqual(-1, solution.mergeStones({3, 2, 4, 1}, 3));
    expectEqual(25, solution.mergeStones({3, 5, 1, 2, 6}, 3));
    expectEqual(0, solution.mergeStones({7}, 5));
}
