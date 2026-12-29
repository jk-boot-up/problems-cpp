#include "../src/universal_words.hpp"

#include "check.hpp"

static UniversalWords solution;

TEST(examples) {
    expectEqual({"facebook", "google", "leetcode"},
                solution.wordSubsets({"amazon", "apple", "facebook", "google", "leetcode"}, {"e", "o"}));
    expectEqual({"leetcode"},
                solution.wordSubsets({"amazon", "apple", "facebook", "google", "leetcode"}, {"lc", "eo"}));
    expectEqual({"cccbb"}, solution.wordSubsets({"acaac", "cccbb", "aacbb", "caacc", "bcbbb"}, {"c", "cc", "b"}));
}
