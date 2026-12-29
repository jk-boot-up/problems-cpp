#include "../src/surrounded_regions.hpp"

#include <string>
#include <vector>

#include "check.hpp"

static SurroundedRegions solution;

static std::vector<std::string> board(const std::vector<std::string>& rows) { return rows; }

TEST(example) {
    std::vector<std::string> b = board({"XXXX", "XOOX", "XXOX", "XOXX"});
    solution.solve(b);
    expectEqual(board({"XXXX", "XXXX", "XXXX", "XOXX"}), b);
}

TEST(borderConnected) {
    std::vector<std::string> b = board({"OOO", "OXO", "OOO"});
    solution.solve(b);
    expectEqual(board({"OOO", "OXO", "OOO"}), b);
}

TEST(single) {
    std::vector<std::string> b = board({"X"});
    solution.solve(b);
    expectEqual(board({"X"}), b);
}
