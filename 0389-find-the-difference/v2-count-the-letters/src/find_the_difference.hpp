#pragma once

#include <string>
#include <vector>

class FindTheDifference {
public:
    char findTheDifference(const std::string& s, const std::string& t) {
        std::vector<int> count(26);
        for (char c : t) ++count[c - 'a'];
        for (char c : s) --count[c - 'a'];
        char c = 'a';
        while (count[c - 'a'] == 0) ++c;
        return c;
    }
};
