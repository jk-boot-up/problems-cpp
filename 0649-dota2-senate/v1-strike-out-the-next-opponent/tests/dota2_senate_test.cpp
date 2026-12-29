#include "../src/dota2_senate.hpp"

#include <string>

#include "check.hpp"

static Dota2Senate solution;

static void predicts(const std::string& s, const std::string& expected) {
    expectEqual(expected, solution.predictPartyVictory(s));
}

TEST(predictsTable) {
    predicts("RD", "Radiant");
    predicts("RDD", "Dire");
    predicts("DDRRR", "Dire");
    predicts("RRDDD", "Radiant");
}
