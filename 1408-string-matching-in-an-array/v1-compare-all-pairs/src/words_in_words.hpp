#pragma once

#include <string>
#include <vector>

class WordsInWords {
public:
    std::vector<std::string> stringMatching(const std::vector<std::string>& words) {
        std::vector<std::string> out;
        for (const std::string& word : words) {
            for (const std::string& other : words) {
                if (word == other || other.find(word) == std::string::npos) continue;
                out.push_back(word);
                break;
            }
        }
        return out;
    }
};
