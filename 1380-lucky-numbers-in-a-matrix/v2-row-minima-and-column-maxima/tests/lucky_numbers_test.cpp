#include "../src/lucky_numbers.hpp"

#include "check.hpp"

static LuckyNumbers solution;

TEST(examples) {
    expectEqual({15}, solution.luckyNumbers({{3, 7, 8}, {9, 11, 13}, {15, 16, 17}}));
    expectEqual({12}, solution.luckyNumbers({{1, 10, 4, 2}, {9, 3, 8, 7}, {15, 16, 17, 12}}));
    expectEqual({7}, solution.luckyNumbers({{7, 8}, {1, 2}}));
    expectEqual({}, solution.luckyNumbers({{1, 4}, {3, 2}}));
}
