#include "../src/min_deletions_balanced.hpp"

#include "check.hpp"

static MinDeletionsBalanced solution;

TEST(examples) {
    expectEqual(2, solution.minimumDeletions("aababbab"));
    expectEqual(2, solution.minimumDeletions("bbaaaaabb"));
    expectEqual(0, solution.minimumDeletions("aabb"));
    expectEqual(1, solution.minimumDeletions("ba"));
}
