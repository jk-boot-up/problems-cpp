#pragma once

#include <string>
#include <vector>

class CountPatternsInWord {
public:
    int numOfStrings(const std::vector<std::string>& patterns, const std::string& word) {
        int count = 0;
        for (const std::string& p : patterns)
            if (word.find(p) != std::string::npos) ++count;
        return count;
    }
};
