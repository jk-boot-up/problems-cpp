#include "../src/equal_row_column_pairs.hpp"

#include "check.hpp"

static EqualRowColumnPairs solution;

TEST(examples) {
    expectEqual(1, solution.equalPairs({{3, 2, 1}, {1, 7, 6}, {2, 7, 7}}));
    expectEqual(3, solution.equalPairs({{3, 1, 2, 2}, {1, 4, 4, 5}, {2, 4, 2, 2}, {2, 4, 2, 2}}));
}
