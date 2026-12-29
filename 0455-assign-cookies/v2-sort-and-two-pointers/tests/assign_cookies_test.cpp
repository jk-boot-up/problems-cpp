#include "../src/assign_cookies.hpp"

#include "check.hpp"

static AssignCookies solution;

TEST(examples) {
    expectEqual(1, solution.findContentChildren({1, 2, 3}, {1, 1}));
    expectEqual(2, solution.findContentChildren({1, 2}, {1, 2, 3}));
    expectEqual(0, solution.findContentChildren({1}, {}));
    expectEqual(2, solution.findContentChildren({10, 9, 8, 7}, {5, 6, 7, 8}));
}
