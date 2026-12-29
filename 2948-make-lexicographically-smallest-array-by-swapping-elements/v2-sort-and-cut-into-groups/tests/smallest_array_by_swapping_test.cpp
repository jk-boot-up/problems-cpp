#include "../src/smallest_array_by_swapping.hpp"

#include "check.hpp"

static SmallestArrayBySwapping solution;

TEST(examples) {
    expectEqual({1, 3, 5, 8, 9}, solution.lexicographicallySmallestArray({1, 5, 3, 9, 8}, 2));
    expectEqual({1, 6, 7, 18, 1, 2}, solution.lexicographicallySmallestArray({1, 7, 6, 18, 2, 1}, 3));
    expectEqual({1, 7, 28, 19, 10}, solution.lexicographicallySmallestArray({1, 7, 28, 19, 10}, 3));
    expectEqual({5}, solution.lexicographicallySmallestArray({5}, 1));
}
