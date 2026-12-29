#include "../src/move_zeroes.hpp"

#include <vector>

#include "check.hpp"

static MoveZeroes solution;

TEST(example) {
    std::vector<int> a = {0, 1, 0, 3, 12};
    solution.moveZeroes(a);
    expectEqual({1, 3, 12, 0, 0}, a);
}

TEST(noZeros) {
    std::vector<int> a = {1, 2};
    solution.moveZeroes(a);
    expectEqual({1, 2}, a);
}
