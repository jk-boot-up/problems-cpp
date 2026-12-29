#pragma once

#include <string>

class Pangram {
public:
    bool checkIfPangram(const std::string& sentence) {
        for (char c = 'a'; c <= 'z'; ++c)
            if (static_cast<int>(sentence.find(c)) < 0) return false;
        return true;
    }
};
