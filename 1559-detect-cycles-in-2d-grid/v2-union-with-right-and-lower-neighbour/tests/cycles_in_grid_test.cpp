#include "../src/cycles_in_grid.hpp"

#include <iterator>
#include <string>
#include <vector>

#include "check.hpp"

static CyclesInGrid solution;

static bool solve(const std::vector<std::string>& rows) {
    std::vector<std::string> g(rows.size());
    for (int i = 0; i < std::ssize(g); ++i) g[i] = rows[i];
    return solution.containsCycle(g);
}

TEST(examples) {
    expectTrue(solve({"aaaa", "abba", "abba", "aaaa"}));
    expectTrue(solve({"ccca", "cdcc", "ccec", "fccc"}));
    expectFalse(solve({"abb", "bzb", "bba"}));
    expectFalse(solve({"aaa"}));
}
