#include "../src/group_anagrams.hpp"

#include <set>
#include <string>
#include <vector>

#include "check.hpp"

static GroupAnagrams solution;

static std::set<std::set<std::string>> normalize(const std::vector<std::vector<std::string>>& groups) {
    std::set<std::set<std::string>> out;
    for (const std::vector<std::string>& g : groups) out.insert(asSet(g));
    return out;
}

TEST(example1) {
    expectEqual(std::set<std::set<std::string>>{std::set<std::string>{"bat"}, std::set<std::string>{"nat", "tan"},
                                                std::set<std::string>{"ate", "eat", "tea"}},
                normalize(solution.groupAnagrams({"eat", "tea", "tan", "ate", "nat", "bat"})));
}

TEST(emptyString) { expectEqual({{""}}, solution.groupAnagrams({""})); }

TEST(single) { expectEqual({{"a"}}, solution.groupAnagrams({"a"})); }
