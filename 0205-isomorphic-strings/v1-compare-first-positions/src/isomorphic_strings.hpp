#pragma once

#include <iterator>
#include <string>

class IsomorphicStrings {
public:
    bool isIsomorphic(const std::string& s, const std::string& t) {
        for (int i = 0; i < std::ssize(s); ++i)
            if (static_cast<int>(s.find(s[i])) != static_cast<int>(t.find(t[i]))) return false;
        return true;
    }
};
