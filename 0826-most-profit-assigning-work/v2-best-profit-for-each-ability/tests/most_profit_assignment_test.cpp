#include "../src/most_profit_assignment.hpp"

#include "check.hpp"

static MostProfitAssignment solution;

TEST(examples) {
    expectEqual(100, solution.maxProfitAssignment({2, 4, 6, 8, 10}, {10, 20, 30, 40, 50}, {4, 5, 6, 7}));
    expectEqual(0, solution.maxProfitAssignment({85, 47, 57}, {24, 66, 99}, {40, 25, 25}));
    expectEqual(120, solution.maxProfitAssignment({5, 3, 5}, {10, 60, 20}, {9, 4, 2}));
}
