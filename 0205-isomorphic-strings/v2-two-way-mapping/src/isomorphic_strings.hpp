#pragma once

#include <iterator>
#include <string>
#include <vector>

class IsomorphicStrings {
public:
    bool isIsomorphic(const std::string& s, const std::string& t) {
        std::vector<int> sToT(256);
        std::vector<int> tToS(256);
        for (int i = 0; i < std::ssize(s); ++i) {
            char a = s[i], b = t[i];
            if (sToT[a] == 0 && tToS[b] == 0) {
                sToT[a] = b;
                tToS[b] = a;
            } else if (sToT[a] != b || tToS[b] != a) {
                return false;
            }
        }
        return true;
    }
};
