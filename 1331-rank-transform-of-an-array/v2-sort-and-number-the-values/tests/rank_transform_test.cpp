#include "../src/rank_transform.hpp"

#include "check.hpp"

static RankTransform solution;

TEST(examples) {
    expectEqual({4, 1, 2, 3}, solution.arrayRankTransform({40, 10, 20, 30}));
    expectEqual({1, 1, 1}, solution.arrayRankTransform({100, 100, 100}));
    expectEqual({5, 3, 4, 2, 8, 6, 7, 1, 3}, solution.arrayRankTransform({37, 12, 28, 9, 100, 56, 80, 5, 12}));
    expectEqual({}, solution.arrayRankTransform({}));
}
