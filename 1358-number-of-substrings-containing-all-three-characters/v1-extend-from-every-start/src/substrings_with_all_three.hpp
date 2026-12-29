#pragma once

#include <iterator>
#include <string>

class SubstringsWithAllThree {
public:
    int numberOfSubstrings(const std::string& s) {
        int n = std::ssize(s), count = 0;
        for (int i = 0; i < n; ++i) {
            int seen = 0;
            for (int j = i; j < n; ++j) {
                seen |= 1 << (s[j] - 'a');
                if (seen < 7) continue;
                count += n - j;
                break;
            }
        }
        return count;
    }
};
