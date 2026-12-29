#pragma once

#include <iterator>
#include <string>
#include <vector>

class VowelStringsInRanges {
public:
    std::vector<int> vowelStrings(const std::vector<std::string>& words, const std::vector<std::vector<int>>& queries) {
        std::vector<int> count(words.size() + 1);
        for (int i = 0; i < std::ssize(words); ++i) {
            const std::string& w = words[i];
            bool good = isVowel(w[0]) && isVowel(w.back());
            count[i + 1] = count[i] + (good ? 1 : 0);
        }
        std::vector<int> answer(queries.size());
        for (int q = 0; q < std::ssize(queries); ++q) answer[q] = count[queries[q][1] + 1] - count[queries[q][0]];
        return answer;
    }

private:
    bool isVowel(char c) { return static_cast<int>(std::string("aeiou").find(c)) >= 0; }
};
