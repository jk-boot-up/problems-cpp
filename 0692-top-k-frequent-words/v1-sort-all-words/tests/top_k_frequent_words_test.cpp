#include "../src/top_k_frequent_words.hpp"

#include "check.hpp"

static TopKFrequentWords solution;

TEST(examples) {
    expectEqual({"i", "love"}, solution.topKFrequent({"i", "love", "leetcode", "i", "love", "coding"}, 2));
    expectEqual({"the", "is", "sunny", "day"},
                solution.topKFrequent({"the", "day", "is", "sunny", "the", "the", "the", "sunny", "is", "is"}, 4));
}
