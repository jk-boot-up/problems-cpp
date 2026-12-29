#pragma once

#include <cctype>
#include <string>
#include <utility>
#include <vector>

class LetterCasePermutation {
public:
    std::vector<std::string> letterCasePermutation(const std::string& s) {
        std::vector<std::string> out = {""};
        for (char c : s) {
            std::vector<std::string> next;
            for (const std::string& t : out) {
                next.push_back(t + static_cast<char>(std::tolower(c)));
                if (std::isalpha(c)) next.push_back(t + static_cast<char>(std::toupper(c)));
            }
            out = std::move(next);
        }
        return out;
    }
};
