#pragma once

#include <algorithm>
#include <string>
#include <vector>

class VowelStringsInRanges {
public:
    std::vector<int> vowelStrings(const std::vector<std::string>& words, const std::vector<std::vector<int>>& queries) {
        std::vector<int> answer;
        for (const std::vector<int>& q : queries) {
            answer.push_back(static_cast<int>(
                std::count_if(words.begin() + q[0], words.begin() + q[1] + 1,
                              [](const std::string& w) { return isVowel(w.front()) && isVowel(w.back()); })));
        }
        return answer;
    }

private:
    static bool isVowel(char c) { return c == 'a' || c == 'e' || c == 'i' || c == 'o' || c == 'u'; }
};
