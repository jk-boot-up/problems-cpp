#include "../src/lexicographical_numbers.hpp"

#include <algorithm>
#include <string>
#include <vector>

#include "check.hpp"

static LexicographicalNumbers solution;

TEST(examples) {
    expectEqual({1, 10, 11, 12, 13, 2, 3, 4, 5, 6, 7, 8, 9}, solution.lexicalOrder(13));
    expectEqual({1, 2}, solution.lexicalOrder(2));
    expectEqual({1}, solution.lexicalOrder(1));
}

TEST(matchesStringSort) {
    for (int n : std::vector<int>{9, 10, 99, 100, 101, 1234, 50000}) {
        std::vector<std::string> s;
        for (int i = 1; i <= n; ++i) s.push_back(std::to_string(i));
        std::sort(s.begin(), s.end());
        std::vector<int> expected;
        for (const std::string& x : s) expected.push_back(std::stoi(x));
        expectEqual(expected, solution.lexicalOrder(n));
    }
}
