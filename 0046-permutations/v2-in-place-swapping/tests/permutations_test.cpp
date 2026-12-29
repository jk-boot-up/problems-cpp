#include "../src/permutations.hpp"

#include <iterator>
#include <set>
#include <vector>

#include "check.hpp"

static Permutations solution;

TEST(three) {
    expectEqual(std::set<std::vector<int>>{{1, 2, 3}, {1, 3, 2}, {2, 1, 3}, {2, 3, 1}, {3, 1, 2}, {3, 2, 1}},
                asSet(solution.permute({1, 2, 3})));
}

TEST(count) { expectEqual(720, std::ssize(solution.permute({1, 2, 3, 4, 5, 6}))); }

TEST(single) { expectEqual({{1}}, solution.permute({1})); }
