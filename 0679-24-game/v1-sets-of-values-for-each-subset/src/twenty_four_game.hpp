#pragma once

#include <bit>
#include <cstdlib>
#include <numeric>
#include <vector>

#include "my_hash_set.hpp"

class TwentyFourGame {
public:
    bool judgePoint24(const std::vector<int>& cards) {
        std::vector<MyHashSet<long long>> values(16);  // fraction p/q stored as p * 2^20 + q
        for (int set = 1; set < 16; ++set) {
            MyHashSet<long long>& out = values[set];
            const auto bits = static_cast<unsigned>(set);
            if (std::has_single_bit(bits)) out.insert(pack(cards[std::countr_zero(bits)], 1));
            for (int a = (set - 1) & set; a > 0; a = (a - 1) & set) {
                for (long long x : values[a]) {
                    for (long long y : values[set ^ a]) {
                        long long p = x >> 20, q = x & 0xFFFFF, r = y >> 20, s = y & 0xFFFFF;
                        out.insert(pack(p * s + r * q, q * s));
                        out.insert(pack(std::abs(p * s - r * q), q * s));
                        out.insert(pack(p * r, q * s));
                        if (r != 0) out.insert(pack(p * s, q * r));
                    }
                }
            }
        }
        return values[15].contains(pack(24, 1));
    }

private:
    long long pack(long long p, long long q) {
        long long divisor = std::gcd(p, q);
        return ((p / divisor) << 20) + q / divisor;
    }
};
