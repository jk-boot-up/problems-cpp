#include "../src/biggest_rhombus_sums.hpp"

#include "check.hpp"

static BiggestRhombusSums solution;

TEST(examples) {
    expectEqual({228, 216, 211},
                solution.getBiggestThree(
                    {{3, 4, 5, 1, 3}, {3, 3, 4, 2, 3}, {20, 30, 200, 40, 10}, {1, 5, 5, 4, 1}, {4, 3, 2, 2, 5}}));
    expectEqual({20, 9, 8}, solution.getBiggestThree({{1, 2, 3}, {4, 5, 6}, {7, 8, 9}}));
    expectEqual({7}, solution.getBiggestThree({{7, 7, 7}}));
}
