#include "../src/collect_coins_in_tree.hpp"

#include "check.hpp"

static CollectCoinsInTree solution;

TEST(examples) {
    expectEqual(2, solution.collectTheCoins({1, 0, 0, 0, 0, 1}, {{0, 1}, {1, 2}, {2, 3}, {3, 4}, {4, 5}}));
    expectEqual(2, solution.collectTheCoins({0, 0, 0, 1, 1, 0, 0, 1},
                                            {{0, 1}, {0, 2}, {1, 3}, {1, 4}, {2, 5}, {5, 6}, {5, 7}}));
    expectEqual(0, solution.collectTheCoins({0}, {}));
    expectEqual(0, solution.collectTheCoins({1, 1, 1}, {{0, 1}, {1, 2}}));
    expectEqual(0, solution.collectTheCoins({0, 0, 0}, {{0, 1}, {1, 2}}));
    expectEqual(4, solution.collectTheCoins({1, 0, 0, 0, 0, 0, 1}, {{0, 1}, {1, 2}, {2, 3}, {3, 4}, {4, 5}, {5, 6}}));
}
