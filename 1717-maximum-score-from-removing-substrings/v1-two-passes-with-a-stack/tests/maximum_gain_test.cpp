#include "../src/maximum_gain.hpp"

#include "check.hpp"

static MaximumGain solution;

TEST(examples) {
    expectEqual(19, solution.maximumGain("cdbcbbaaabab", 4, 5));
    expectEqual(20, solution.maximumGain("aabbaaxybbaabb", 5, 4));
    expectEqual(0, solution.maximumGain("aaa", 1, 1));
    expectEqual(7, solution.maximumGain("ab", 7, 9));
}
