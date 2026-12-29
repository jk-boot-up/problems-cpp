#include "../src/kth_smallest_in_matrix.hpp"

#include "check.hpp"

static KthSmallestInMatrix solution;

TEST(examples) {
    expectEqual(13, solution.kthSmallest({{1, 5, 9}, {10, 11, 13}, {12, 13, 15}}, 8));
    expectEqual(-5, solution.kthSmallest({{-5}}, 1));
    expectEqual(1, solution.kthSmallest({{1, 2}, {1, 3}}, 2));
    expectEqual(1, solution.kthSmallest({{1, 5, 9}, {10, 11, 13}, {12, 13, 15}}, 1));
    expectEqual(15, solution.kthSmallest({{1, 5, 9}, {10, 11, 13}, {12, 13, 15}}, 9));
}

TEST(extremes) {
    expectEqual(-1'000'000'000,
                solution.kthSmallest({{-1'000'000'000, 1'000'000'000}, {1'000'000'000, 1'000'000'000}}, 1));
    expectEqual(1'000'000'000,
                solution.kthSmallest({{-1'000'000'000, 1'000'000'000}, {1'000'000'000, 1'000'000'000}}, 2));
}
