#pragma once

#include <iterator>
#include <string>
#include <vector>

class WordsFromCharacters {
public:
    int countCharacters(const std::vector<std::string>& words, const std::string& chars) {
        std::vector<int> supply(26);
        for (char c : chars) ++supply[c - 'a'];
        int total = 0;
        for (const std::string& word : words) {
            std::vector<int> used(26);
            bool good = true;
            for (char c : word) good &= ++used[c - 'a'] <= supply[c - 'a'];
            if (good) total += std::ssize(word);
        }
        return total;
    }
};
