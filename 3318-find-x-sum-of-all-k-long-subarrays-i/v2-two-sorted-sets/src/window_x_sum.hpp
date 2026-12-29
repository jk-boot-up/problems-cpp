#pragma once

#include <iterator>
#include <set>
#include <utility>
#include <vector>

#include "my_hash_map.hpp"

class WindowXSum {
    using Entry = std::pair<int, int>;  // count, value

    std::set<Entry> top, rest;  // the x strongest entries, and all others
    int sum = 0, x = 0;

public:
    std::vector<int> findXSum(const std::vector<int>& nums, int k, int x) {
        this->x = x;
        top.clear();
        rest.clear();
        sum = 0;
        MyHashMap<int, int> count;
        std::vector<int> out(nums.size() - k + 1);
        for (int i = 0; i < std::ssize(nums); ++i) {
            change(count, nums[i], 1);
            if (i >= k) change(count, nums[i - k], -1);
            if (i >= k - 1) out[i - k + 1] = sum;
        }
        return out;
    }

private:
    void change(MyHashMap<int, int>& count, int value, int by) {
        int old = count.getOrDefault(value, 0);
        if (top.erase({old, value}) > 0) sum -= old * value;
        else rest.erase({old, value});
        count[value] = old + by;
        if (old + by > 0) rest.insert({old + by, value});
        if (std::ssize(top) < x && !rest.empty()) raise();
        if (!rest.empty() && *rest.rbegin() > *top.begin()) {
            Entry weakest = *top.begin();
            top.erase(top.begin());
            sum -= weakest.first * weakest.second;
            raise();
            rest.insert(weakest);
        }
    }

    /** Moves the strongest entry of rest to top. */
    void raise() {
        Entry best = *rest.rbegin();
        rest.erase(std::prev(rest.end()));
        sum += best.first * best.second;
        top.insert(best);
    }
};
