#include "../src/subsets.hpp"

#include <iterator>
#include <vector>

#include "check.hpp"

static Subsets solution;

TEST(three) {
    auto got = asSet(solution.subsets({1, 2, 3}));
    expectEqual(8, std::ssize(got));
    for (const std::vector<int>& subset : std::vector<std::vector<int>>{{}, {1, 2, 3}, {2}, {1, 3}}) {
        expectTrue(got.contains(subset));
    }
}

TEST(single) { expectEqual({{}, {0}}, solution.subsets({0})); }
