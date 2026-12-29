#pragma once

#include <iterator>
#include <string>
#include <vector>

class GenerateParentheses {
public:
    std::vector<std::string> generateParenthesis(int n) {
        std::vector<std::string> out;
        std::string text(2 * n, '\0');
        build(text, 0, out);
        return out;
    }

private:
    void build(std::string& text, int i, std::vector<std::string>& out) {
        if (i == std::ssize(text)) {
            if (balanced(text)) out.push_back(text);
            return;
        }
        for (char c : std::string{'(', ')'}) {
            text[i] = c;
            build(text, i + 1, out);
        }
    }

    bool balanced(const std::string& text) {
        int open = 0;
        for (char c : text) {
            open += c == '(' ? 1 : -1;
            if (open < 0) return false;
        }
        return open == 0;
    }
};
