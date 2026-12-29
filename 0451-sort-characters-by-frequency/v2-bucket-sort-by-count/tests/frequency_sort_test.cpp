#include "../src/frequency_sort.hpp"

#include <string>

#include "check.hpp"

static FrequencySort solution;

static void sorts(const std::string& s, const std::string& expected) {
    expectEqual(expected, solution.frequencySort(s));
}

TEST(sortsTable) {
    sorts("tree", "eert");
    sorts("cccaaa", "aaaccc");
    sorts("Aabb", "bbAa");
    sorts("a", "a");
    sorts("2a554442", "4442255a");
}
