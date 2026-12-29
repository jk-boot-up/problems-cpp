#pragma once

#include <iterator>
#include <string>
#include <vector>

class RemoveInvalidParentheses {
public:
    std::vector<std::string> removeInvalidParentheses(const std::string& s) {
        int open = 0, close = 0;
        for (char c : s) {
            if (c == '(') ++open;
            else if (c == ')') {
                if (open > 0) --open;
                else ++close;
            }
        }
        std::vector<std::string> out;
        dfs(s, 0, open, close, out);
        return out;
    }

private:
    void dfs(const std::string& s, int start, int open, int close, std::vector<std::string>& out) {
        if (open == 0 && close == 0) {
            if (valid(s)) out.push_back(s);
            return;
        }
        for (int i = start; i < std::ssize(s); ++i) {
            if (open + close > std::ssize(s) - i) return;
            char c = s[i];
            if (i > start && c == s[i - 1]) continue;
            std::string t = s.substr(0, i) + s.substr(i + 1);
            if (c == '(' && open > 0) dfs(t, i, open - 1, close, out);
            if (c == ')' && close > 0) dfs(t, i, open, close - 1, out);
        }
    }

    bool valid(const std::string& s) {
        int depth = 0;
        for (char c : s) {
            if (c == '(') ++depth;
            else if (c == ')' && --depth < 0) return false;
        }
        return depth == 0;
    }
};
