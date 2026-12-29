#pragma once

#include <string>
#include <vector>

class RansomNote {
public:
    bool canConstruct(const std::string& ransomNote, const std::string& magazine) {
        std::vector<int> count(26);
        for (char c : magazine) ++count[c - 'a'];
        for (char c : ransomNote) {
            if (--count[c - 'a'] < 0) return false;
        }
        return true;
    }
};
