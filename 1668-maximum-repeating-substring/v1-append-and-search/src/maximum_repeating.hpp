#pragma once

#include <string>

class MaximumRepeating {
public:
    int maxRepeating(const std::string& sequence, const std::string& word) {
        int k = 0;
        std::string pattern = word;
        while (sequence.find(pattern) != std::string::npos) {
            pattern += word;
            ++k;
        }
        return k;
    }
};
