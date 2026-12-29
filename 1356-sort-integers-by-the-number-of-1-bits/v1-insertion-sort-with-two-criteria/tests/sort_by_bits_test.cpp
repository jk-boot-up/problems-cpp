#include "../src/sort_by_bits.hpp"

#include "check.hpp"

static SortByBits solution;

TEST(examples) {
    expectEqual({0, 1, 2, 4, 8, 3, 5, 6, 7}, solution.sortByBits({0, 1, 2, 3, 4, 5, 6, 7, 8}));
    expectEqual({1, 2, 4, 8, 16, 32, 64, 128, 256, 512, 1024},
                solution.sortByBits({1024, 512, 256, 128, 64, 32, 16, 8, 4, 2, 1}));
    expectEqual({10000, 10000}, solution.sortByBits({10000, 10000}));
}
