#include "../src/beautiful_towers.hpp"

#include "check.hpp"

static BeautifulTowers solution;

TEST(examples) {
    expectEqual(13LL, solution.maximumSumOfHeights({5, 3, 4, 1, 1}));
    expectEqual(22LL, solution.maximumSumOfHeights({6, 5, 3, 9, 2, 7}));
    expectEqual(18LL, solution.maximumSumOfHeights({3, 2, 5, 5, 2, 3}));
    expectEqual(3000000000LL, solution.maximumSumOfHeights({1000000000, 1000000000, 1000000000}));
}
