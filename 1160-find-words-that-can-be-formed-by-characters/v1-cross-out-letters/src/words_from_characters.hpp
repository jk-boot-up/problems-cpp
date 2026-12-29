#pragma once

#include <iterator>
#include <string>
#include <vector>

class WordsFromCharacters {
public:
    int countCharacters(const std::vector<std::string>& words, const std::string& chars) {
        int total = 0;
        for (const std::string& word : words) {
            std::string left = chars;
            bool good = true;
            for (int i = 0; i < std::ssize(word) && good; ++i) {
                int at = static_cast<int>(left.find(word.substr(i, 1)));
                if (at < 0) good = false;
                else left.erase(at, 1);
            }
            if (good) total += std::ssize(word);
        }
        return total;
    }
};
