#pragma once

#include <iterator>
#include <optional>
#include <vector>

#include "my_hash_map.hpp"

class ContainsDuplicateIII {
public:
    bool containsNearbyAlmostDuplicate(const std::vector<int>& nums, int indexDiff, int valueDiff) {
        long long w = static_cast<long long>(valueDiff) + 1;
        MyHashMap<long long, long long> buckets;
        for (int i = 0; i < std::ssize(nums); ++i) {
            long long v = nums[i], id = floorDiv(v, w);
            if (buckets.contains(id)) return true;
            std::optional<long long> lo = buckets.get(id - 1), hi = buckets.get(id + 1);
            if (lo.has_value() && v - *lo <= valueDiff) return true;
            if (hi.has_value() && *hi - v <= valueDiff) return true;
            buckets[id] = v;
            if (i >= indexDiff) buckets.erase(floorDiv(nums[i - indexDiff], w));
        }
        return false;
    }

private:
    /** Division that rounds down; the / operator rounds towards zero. */
    static long long floorDiv(long long a, long long b) { return a >= 0 ? a / b : (a + 1) / b - 1; }
};
