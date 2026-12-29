#pragma once

#include <iterator>
#include <string>
#include <vector>

class RepeatedSubstringPattern {
public:
    bool repeatedSubstringPattern(const std::string& s) {
        int n = std::ssize(s);
        std::vector<int> lps(n);
        for (int i = 1, len = 0; i < n;) {
            if (s[i] == s[len]) lps[i++] = ++len;
            else if (len > 0) len = lps[len - 1];
            else lps[i++] = 0;
        }
        int border = lps[n - 1];
        return border > 0 && n % (n - border) == 0;
    }
};
