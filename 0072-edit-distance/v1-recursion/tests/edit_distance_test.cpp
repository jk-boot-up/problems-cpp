#include "../src/edit_distance.hpp"

#include <string>

#include "check.hpp"

static EditDistance solution;

static void distances(const std::string& a, const std::string& b, int expected) {
    expectEqual(expected, solution.minDistance(a, b));
}

TEST(distancesTable) {
    distances("horse", "ros", 3);
    distances("intention", "execution", 5);
    distances("", "abc", 3);
    distances("abc", "abc", 0);
    distances("kitten", "sitting", 3);
}
