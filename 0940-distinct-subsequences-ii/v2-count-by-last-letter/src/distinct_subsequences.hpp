#pragma once

#include <string>
#include <vector>

class DistinctSubsequences {
public:
    int distinctSubseqII(const std::string& s) {
        int mod = 1'000'000'007;
        std::vector<long long> ends(26);
        long long total = 0;
        for (char c : s) {
            long long now = (total + 1) % mod;
            total = (total + now - ends[c - 'a'] + mod) % mod;
            ends[c - 'a'] = now;
        }
        return static_cast<int>(total);
    }
};
