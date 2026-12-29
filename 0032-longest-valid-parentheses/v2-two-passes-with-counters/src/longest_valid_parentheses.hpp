#pragma once

#include <algorithm>
#include <iterator>
#include <string>

class LongestValidParentheses {
public:
    int longestValidParentheses(const std::string& s) {
        return std::max(scan(s, 0, 1), scan(s, static_cast<int>(s.size()) - 1, -1));
    }

private:
    int scan(const std::string& s, int from, int step) {
        int open = 0, close = 0, best = 0;
        for (int i = from; i >= 0 && i < std::ssize(s); i += step) {
            if (s[i] == '(') ++open;
            else ++close;
            if (open == close) best = std::max(best, 2 * open);
            if (step * (close - open) > 0) open = close = 0;
        }
        return best;
    }
};
