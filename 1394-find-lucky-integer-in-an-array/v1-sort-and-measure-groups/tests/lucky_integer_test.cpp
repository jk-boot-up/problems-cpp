#include "../src/lucky_integer.hpp"

#include "check.hpp"

static LuckyInteger solution;

TEST(examples) {
    expectEqual(2, solution.findLucky({2, 2, 3, 4}));
    expectEqual(3, solution.findLucky({1, 2, 2, 3, 3, 3}));
    expectEqual(-1, solution.findLucky({2, 2, 2, 3, 3}));
    expectEqual(-1, solution.findLucky({500}));
}
