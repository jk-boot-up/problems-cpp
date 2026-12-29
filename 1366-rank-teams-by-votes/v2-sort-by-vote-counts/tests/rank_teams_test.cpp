#include "../src/rank_teams.hpp"

#include "check.hpp"

static RankTeams solution;

TEST(examples) {
    expectEqual("ACB", solution.rankTeams({"ABC", "ACB", "ABC", "ACB", "ACB"}));
    expectEqual("XWYZ", solution.rankTeams({"WXYZ", "XYZW"}));
    expectEqual("ZMNAGUEDSJYLBOPHRQICWFXTVK", solution.rankTeams({"ZMNAGUEDSJYLBOPHRQICWFXTVK"}));
    expectEqual("ABC", solution.rankTeams({"BCA", "CAB", "CBA", "ABC", "ACB", "BAC"}));
}
