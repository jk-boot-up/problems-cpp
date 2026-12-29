#pragma once

#include <iterator>
#include <string>
#include <vector>

class AllBinaryCodes {
public:
    bool hasAllCodes(const std::string& s, int k) {
        int codes = 1 << k, missing = codes, window = 0;
        if (std::ssize(s) - k + 1 < codes) return false;
        std::vector<bool> seen(codes);
        for (int i = 0; i < std::ssize(s); ++i) {
            window = ((window << 1) | (s[i] - '0')) & (codes - 1);
            if (i < k - 1 || seen[window]) continue;
            seen[window] = true;
            if (--missing == 0) return true;
        }
        return false;
    }
};
