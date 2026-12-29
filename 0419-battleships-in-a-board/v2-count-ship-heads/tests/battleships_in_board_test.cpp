#include "../src/battleships_in_board.hpp"

#include <iterator>
#include <string>
#include <vector>

#include "check.hpp"

static BattleshipsInBoard solution;

static std::vector<std::string> board(const std::vector<std::string>& rows) {
    std::vector<std::string> b(rows.size());
    for (int i = 0; i < std::ssize(rows); ++i) b[i] = rows[i];
    return b;
}

TEST(examples) {
    expectEqual(2, solution.countBattleships(board({"X..X", "...X", "...X"})));
    expectEqual(0, solution.countBattleships(board({"."})));
    expectEqual(3, solution.countBattleships(board({"XX.X", "...X", "X..."})));
}
