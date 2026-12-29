#pragma once

#include <string>
#include <vector>

class FirstPalindrome {
public:
    std::string firstPalindrome(const std::vector<std::string>& words) {
        for (const std::string& word : words)
            if (std::string(word.rbegin(), word.rend()) == word) return word;
        return "";
    }
};
