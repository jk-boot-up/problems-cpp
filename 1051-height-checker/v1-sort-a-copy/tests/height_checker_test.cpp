#include "../src/height_checker.hpp"

#include "check.hpp"

static HeightChecker solution;

TEST(examples) {
    expectEqual(3, solution.heightChecker({1, 1, 4, 2, 1, 3}));
    expectEqual(5, solution.heightChecker({5, 1, 2, 3, 4}));
    expectEqual(0, solution.heightChecker({1, 2, 3, 4, 5}));
}
