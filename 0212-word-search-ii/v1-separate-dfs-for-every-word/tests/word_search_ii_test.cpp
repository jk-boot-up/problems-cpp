#include "../src/word_search_ii.hpp"

#include <iterator>
#include <set>
#include <string>
#include <vector>

#include "check.hpp"

static WordSearchII solution;

static std::vector<std::string> board(const std::vector<std::string>& rows) { return rows; }

TEST(example) {
    std::vector<std::string> found =
        solution.findWords(board({"oaan", "etae", "ihkr", "iflv"}), {"oath", "pea", "eat", "rain"});
    expectEqual(std::set<std::string>{"oath", "eat"}, asSet(found));
    expectEqual(2, std::ssize(found));
}

TEST(cellUsedOnce) { expectEqual({}, solution.findWords(board({"ab", "cd"}), {"abcb"})); }

TEST(duplicatesReportedOnce) { expectEqual({"aa"}, solution.findWords(board({"aa"}), {"aa"})); }
