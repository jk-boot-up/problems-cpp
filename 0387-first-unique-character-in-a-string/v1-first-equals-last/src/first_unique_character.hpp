#pragma once

#include <iterator>
#include <string>

class FirstUniqueCharacter {
public:
    int firstUniqChar(const std::string& s) {
        for (int i = 0; i < std::ssize(s); ++i) {
            char c = s[i];
            if (static_cast<int>(s.find(c)) == static_cast<int>(s.rfind(c))) return i;
        }
        return -1;
    }
};
