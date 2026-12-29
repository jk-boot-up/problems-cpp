#include "../src/max_chunks_sorted.hpp"

#include "check.hpp"

static MaxChunksSorted solution;

TEST(examples) {
    expectEqual(1, solution.maxChunksToSorted({5, 4, 3, 2, 1}));
    expectEqual(4, solution.maxChunksToSorted({2, 1, 3, 4, 4}));
    expectEqual(1, solution.maxChunksToSorted({7}));
    expectEqual(3, solution.maxChunksToSorted({1, 4, 2, 3, 6, 5}));
}
