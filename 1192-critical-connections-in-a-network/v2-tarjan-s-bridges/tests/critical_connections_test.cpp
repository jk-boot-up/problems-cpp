#include "../src/critical_connections.hpp"

#include <algorithm>
#include <string>
#include <vector>

#include "../src/string_utils.hpp"
#include "check.hpp"

static CriticalConnections solution;

static void check(const std::string& expected, int n, const std::vector<std::vector<int>>& edges) {
    std::vector<std::vector<int>> in;
    for (const std::vector<int>& e : edges) in.push_back({e[0], e[1]});
    std::vector<std::string> got;
    for (const std::vector<int>& e : solution.criticalConnections(n, in))
        got.push_back(std::to_string(std::min(e[0], e[1])) + "-" + std::to_string(std::max(e[0], e[1])));
    std::sort(got.begin(), got.end());
    expectEqual(expected, join(got, " "));
}

TEST(examples) {
    check("1-3", 4, {{0, 1}, {1, 2}, {2, 0}, {1, 3}});
    check("0-1", 2, {{0, 1}});
    check("", 3, {{0, 1}, {1, 2}, {2, 0}});
    check("2-3", 6, {{0, 1}, {1, 2}, {2, 0}, {2, 3}, {3, 4}, {4, 5}, {5, 3}});
}
