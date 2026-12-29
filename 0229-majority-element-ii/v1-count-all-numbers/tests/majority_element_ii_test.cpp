#include "../src/majority_element_ii.hpp"

#include <set>

#include "check.hpp"

static MajorityElementII solution;

TEST(examples) {
    expectEqual({3}, solution.majorityElement({3, 2, 3}));
    expectEqual({1}, solution.majorityElement({1}));
    expectEqual(std::set<int>{1, 2}, asSet(solution.majorityElement({1, 2})));
}

TEST(zeros) { expectEqual({0}, solution.majorityElement({0, 0, 0})); }
