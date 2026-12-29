#pragma once

#include <iterator>
#include <string>
#include <vector>

class GenerateParentheses {
public:
    std::vector<std::string> generateParenthesis(int n) {
        std::vector<std::string> out;
        std::string sb;
        backtrack(n, 0, 0, sb, out);
        return out;
    }

private:
    void backtrack(int n, int open, int close, std::string& sb, std::vector<std::string>& out) {
        if (std::ssize(sb) == 2 * n) {
            out.push_back(sb);
            return;
        }
        if (open < n) {
            sb += '(';
            backtrack(n, open + 1, close, sb, out);
            sb.pop_back();
        }
        if (close < open) {
            sb += ')';
            backtrack(n, open, close + 1, sb, out);
            sb.pop_back();
        }
    }
};
