#include "../src/accounts_merge.hpp"

#include <set>
#include <string>
#include <vector>

#include "check.hpp"

static AccountsMerge solution;

static std::set<std::vector<std::string>> merged(const std::vector<std::vector<std::string>>& accounts) {
    return asSet(solution.accountsMerge(accounts));
}

TEST(examples) {
    expectEqual(
        std::set<std::vector<std::string>>{
            {"John", "john00@m", "john_ny@m", "johnsmith@m"}, {"Mary", "mary@m"}, {"John", "bravo@m"}},
        merged({{"John", "johnsmith@m", "john_ny@m"},
                {"John", "johnsmith@m", "john00@m"},
                {"Mary", "mary@m"},
                {"John", "bravo@m"}}));
    expectEqual(std::set<std::vector<std::string>>{{"A", "a", "b", "c", "d"}},
                merged({{"A", "a", "b"}, {"A", "c", "d"}, {"A", "b", "c"}}));
}
