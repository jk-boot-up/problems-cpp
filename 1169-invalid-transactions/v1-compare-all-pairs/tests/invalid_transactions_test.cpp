#include "../src/invalid_transactions.hpp"

#include <algorithm>
#include <string>
#include <vector>

#include "check.hpp"

static InvalidTransactions solution;

static std::vector<std::string> solve(const std::vector<std::string>& t) {
    std::vector<std::string> out = solution.invalidTransactions(t);
    std::sort(out.begin(), out.end());
    return out;
}

TEST(examples) {
    expectEqual({"alice,20,800,mtv", "alice,50,100,beijing"}, solve({"alice,20,800,mtv", "alice,50,100,beijing"}));
    expectEqual({"alice,50,1200,mtv"}, solve({"alice,20,800,mtv", "alice,50,1200,mtv"}));
    expectEqual({"bob,50,1200,mtv"}, solve({"alice,20,800,mtv", "bob,50,1200,mtv"}));
    expectEqual({}, solve({"a,0,10,x", "a,61,10,y"}));
    expectEqual({"a,0,10,x", "a,0,10,x", "a,60,10,y"}, solve({"a,0,10,x", "a,60,10,y", "a,0,10,x"}));
}
