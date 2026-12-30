#pragma once

#include <algorithm>
#include <iterator>
#include <optional>
#include <vector>

#include "my_hash_map.hpp"

class LongestRepeatedSubarray {
    static constexpr long long MOD = (1LL << 31) - 1;
    static constexpr long long BASE = 1'000'003;

public:
    int findLength(const std::vector<int>& nums1, const std::vector<int>& nums2) {
        int lo = 0, hi = std::ssize(nums1.size() < nums2.size() ? nums1 : nums2);
        while (lo < hi) {
            int length = lo + (hi - lo + 1) / 2;
            if (common(nums1, nums2, length)) lo = length;
            else hi = length - 1;
        }
        return lo;
    }

private:
    bool common(const std::vector<int>& a, const std::vector<int>& b, int length) {
        std::vector<long long> ha = hashes(a, length), hb = hashes(b, length);
        MyHashMap<long long, int> start;
        for (int i = 0; i < std::ssize(ha); ++i) start.putIfAbsent(ha[i], i);
        for (int j = 0; j < std::ssize(hb); ++j) {
            std::optional<int> i = start.get(hb[j]);
            // equal hashes can still be a collision, so compare the values too
            if (i.has_value() && std::equal(a.begin() + *i, a.begin() + *i + length, b.begin() + j)) return true;
        }
        return false;
    }

    std::vector<long long> hashes(const std::vector<int>& a, int length) {
        std::vector<long long> out(a.size() - length + 1);
        long long hash = 0, top = 1;
        for (int i = 1; i < length; ++i) top = top * BASE % MOD;
        for (int i = 0; i < std::ssize(a); ++i) {
            if (i >= length) hash = (hash + MOD - (a[i - length] + 1) * top % MOD) % MOD;
            hash = (hash * BASE + a[i] + 1) % MOD;
            if (i >= length - 1) out[i - length + 1] = hash;
        }
        return out;
    }
};
