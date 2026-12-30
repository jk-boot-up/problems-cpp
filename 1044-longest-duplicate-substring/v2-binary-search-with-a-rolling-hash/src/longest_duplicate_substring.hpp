#pragma once

#include <iterator>
#include <string>
#include <vector>

#include "my_hash_map.hpp"

class LongestDuplicateSubstring {
    static constexpr long long MOD = (1LL << 61) - 1;
    static constexpr long long BASE = 911;

public:
    std::string longestDupSubstring(const std::string& s) {
        int lo = 0, hi = std::ssize(s) - 1, start = 0;
        while (lo < hi) {
            int length = lo + (hi - lo + 1) / 2, at = duplicate(s, length);
            if (at < 0) {
                hi = length - 1;
            } else {
                lo = length;
                start = at;
            }
        }
        return s.substr(start, lo);
    }

private:
    int duplicate(const std::string& s, int length) {
        MyHashMap<long long, std::vector<int>> starts;
        long long hash = 0, power = 1;
        for (int i = 0; i < length; ++i) power = times(power, BASE);
        for (int i = 0; i < std::ssize(s); ++i) {
            hash = (times(hash, BASE) + s[i]) % MOD;
            if (i >= length) hash = (hash - times(power, s[i - length]) + MOD) % MOD;
            if (i < length - 1) continue;
            int from = i - length + 1;
            std::vector<int>& same = starts[hash];
            for (int other : same) {
                if (s.compare(from, length, s, other, length) == 0) return from;
            }
            same.push_back(from);
        }
        return -1;
    }

    /** a * b mod 2^61 - 1. The product needs up to 122 bits, so it is computed as a 128-bit integer. */
    static long long times(long long a, long long b) {
        __extension__ using Wide = unsigned __int128;
        const Wide product = static_cast<Wide>(a) * static_cast<Wide>(b);
        long long sum = static_cast<long long>(product & MOD) + static_cast<long long>(product >> 61);
        return sum >= MOD ? sum - MOD : sum;
    }
};
