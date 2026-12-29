#include "../src/minesweeper.hpp"

#include <iterator>
#include <string>
#include <vector>

#include "check.hpp"

static Minesweeper solution;

static void check(const std::string& expected, int r, int c, const std::vector<std::string>& rows) {
    std::vector<std::string> b(rows.size());
    for (int i = 0; i < std::ssize(b); ++i) b[i] = rows[i];
    std::string got;
    for (const std::string& row : solution.updateBoard(b, {r, c})) {
        got += row;
        got += '/';
    }
    expectEqual(expected, got);
}

TEST(examples) {
    check("B1E1B/B1M1B/B111B/BBBBB/", 3, 0, {"EEEEE", "EEMEE", "EEEEE", "EEEEE"});
    check("B1E1B/B1X1B/B111B/BBBBB/", 1, 2, {"B1E1B", "B1M1B", "B111B", "BBBBB"});
    check("2M/ME/", 0, 0, {"EM", "ME"});
}
