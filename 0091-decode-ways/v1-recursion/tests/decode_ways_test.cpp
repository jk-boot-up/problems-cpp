#include "../src/decode_ways.hpp"

#include <string>

#include "check.hpp"

static DecodeWays solution;

static void counts(const std::string& s, int expected) { expectEqual(expected, solution.numDecodings(s)); }

TEST(countsTable) {
    counts("12", 2);
    counts("226", 3);
    counts("06", 0);
    counts("10", 1);
    counts("2101", 1);
    counts("11106", 2);
}
