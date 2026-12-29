#include "../src/word_ladder_ii.hpp"

#include <set>
#include <string>
#include <vector>

#include "check.hpp"

static WordLadderII solution;

TEST(examples) {
    expectEqual(
        std::set<std::vector<std::string>>{{"hit", "hot", "dot", "dog", "cog"}, {"hit", "hot", "lot", "log", "cog"}},
        asSet(solution.findLadders("hit", "cog", {"hot", "dot", "dog", "lot", "log", "cog"})));
    expectEqual({}, solution.findLadders("hit", "cog", {"hot", "dot", "dog", "lot", "log"}));
    expectEqual({{"a", "c"}}, solution.findLadders("a", "c", {"a", "b", "c"}));
}
