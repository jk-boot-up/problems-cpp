#pragma once

#include <iterator>
#include <string>
#include <vector>

class LetterCombinations {
    inline static const std::vector<std::string> KEYS = {"",    "",    "abc",  "def", "ghi",
                                                         "jkl", "mno", "pqrs", "tuv", "wxyz"};

public:
    std::vector<std::string> letterCombinations(const std::string& digits) {
        std::vector<std::string> out;
        if (!digits.empty()) {
            std::string sb;
            backtrack(digits, 0, sb, out);
        }
        return out;
    }

private:
    void backtrack(const std::string& digits, int i, std::string& sb, std::vector<std::string>& out) {
        if (i == std::ssize(digits)) {
            out.push_back(sb);
            return;
        }
        for (char c : KEYS[digits[i] - '0']) {
            sb += c;
            backtrack(digits, i + 1, sb, out);
            sb.pop_back();
        }
    }
};
