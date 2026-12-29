#pragma once

#include <iterator>
#include <string>
#include <utility>
#include <vector>

class ValidParenthesisString {
public:
    bool checkValidString(const std::string& s) {
        int n = std::ssize(s);
        std::vector<bool> possible(n + 2);
        possible[0] = true;
        for (char c : s) {
            std::vector<bool> next(n + 2);
            for (int open = 0; open <= n; ++open) {
                if (!possible[open]) continue;
                if (c != ')') next[open + 1] = true;
                if (c != '(' && open > 0) next[open - 1] = true;
                if (c == '*') next[open] = true;
            }
            possible = std::move(next);
        }
        return possible[0];
    }
};
