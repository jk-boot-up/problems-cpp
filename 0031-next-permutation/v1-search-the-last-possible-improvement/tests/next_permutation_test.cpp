#include "../src/next_permutation.hpp"

#include <vector>

#include "check.hpp"

static NextPermutation solution;

static std::vector<int> next(std::vector<int> a) {
    solution.nextPermutation(a);
    return a;
}

TEST(examples) {
    expectEqual({1, 3, 2}, next({1, 2, 3}));
    expectEqual({1, 2, 3}, next({3, 2, 1}));
    expectEqual({1, 5, 1}, next({1, 1, 5}));
}

TEST(middle) { expectEqual({1, 3, 1, 2}, next({1, 2, 3, 1})); }
