#pragma once

#include <string>
#include <utility>
#include <vector>

class LetterCombinations {
    inline static const std::vector<std::string> KEYS = {"",    "",    "abc",  "def", "ghi",
                                                         "jkl", "mno", "pqrs", "tuv", "wxyz"};

public:
    std::vector<std::string> letterCombinations(const std::string& digits) {
        if (digits.empty()) return {};
        std::vector<std::string> partial = {""};
        for (char d : digits) {
            std::vector<std::string> next;
            for (const std::string& p : partial) {
                for (char c : KEYS[d - '0']) next.push_back(p + c);
            }
            partial = std::move(next);
        }
        return partial;
    }
};
