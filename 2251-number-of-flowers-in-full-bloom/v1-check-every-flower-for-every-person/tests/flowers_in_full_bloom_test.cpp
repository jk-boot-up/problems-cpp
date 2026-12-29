#include "../src/flowers_in_full_bloom.hpp"

#include "check.hpp"

static FlowersInFullBloom solution;

TEST(examples) {
    expectEqual({1, 2, 2, 2}, solution.fullBloomFlowers({{1, 6}, {3, 7}, {9, 12}, {4, 13}}, {2, 3, 7, 11}));
    expectEqual({2, 2, 1}, solution.fullBloomFlowers({{1, 10}, {3, 3}}, {3, 3, 2}));
    expectEqual({0, 1, 1, 0}, solution.fullBloomFlowers({{5, 6}}, {4, 5, 6, 7}));
}
