#include "../src/max_chunks_to_sorted.hpp"

#include "check.hpp"

static MaxChunksToSorted solution;

TEST(examples) {
    expectEqual(1, solution.maxChunksToSorted({4, 3, 2, 1, 0}));
    expectEqual(4, solution.maxChunksToSorted({1, 0, 2, 3, 4}));
    expectEqual(2, solution.maxChunksToSorted({2, 0, 1, 4, 3}));
}
