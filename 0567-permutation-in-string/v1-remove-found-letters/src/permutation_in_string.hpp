#pragma once

#include <iterator>
#include <string>

class PermutationInString {
public:
    bool checkInclusion(const std::string& s1, const std::string& s2) {
        for (int start = 0; start + std::ssize(s1) <= std::ssize(s2); ++start) {
            std::string rest = s1;
            for (int i = start; !rest.empty(); ++i) {
                int found = static_cast<int>(rest.find(s2.substr(i, 1)));
                if (found < 0) break;
                rest.erase(found, 1);
            }
            if (rest.empty()) return true;
        }
        return false;
    }
};
