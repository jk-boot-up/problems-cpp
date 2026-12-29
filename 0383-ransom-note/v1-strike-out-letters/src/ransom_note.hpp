#pragma once

#include <string>

class RansomNote {
public:
    bool canConstruct(const std::string& ransomNote, const std::string& magazine) {
        std::string letters = magazine;
        for (char c : ransomNote) {
            int i = static_cast<int>(letters.find(std::string(1, c)));
            if (i < 0) return false;
            letters.erase(i, 1);
        }
        return true;
    }
};
