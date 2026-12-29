#include "../src/word_search.hpp"

#include <string>
#include <vector>

#include "check.hpp"

static WordSearch solution;

static std::vector<std::string> board() { return {{'A', 'B', 'C', 'E'}, {'S', 'F', 'C', 'S'}, {'A', 'D', 'E', 'E'}}; }

static void searches(const std::string& word, bool expected) { expectEqual(expected, solution.exist(board(), word)); }

TEST(searchesTable) {
    searches("ABCCED", true);
    searches("SEE", true);
    searches("ABCB", false);
    searches("ASADFBCCEESE", true);
}
