#pragma once

#include <iterator>
#include <string>
#include <vector>

class ValidAnagram {
public:
    bool isAnagram(const std::string& s, const std::string& t) {
        if (std::ssize(s) != std::ssize(t)) return false;
        std::vector<int> count(26);
        for (int i = 0; i < std::ssize(s); ++i) {
            ++count[s[i] - 'a'];
            --count[t[i] - 'a'];
        }
        for (int c : count) {
            if (c != 0) return false;
        }
        return true;
    }
};
