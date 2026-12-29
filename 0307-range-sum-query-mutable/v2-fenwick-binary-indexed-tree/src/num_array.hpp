#pragma once

#include <iterator>
#include <vector>

class NumArray {
    std::vector<int> values;
    std::vector<int> tree;

public:
    explicit NumArray(const std::vector<int>& nums) {
        values = nums;
        tree = std::vector<int>(nums.size() + 1);
        for (int i = 0; i < std::ssize(nums); ++i) add(i + 1, nums[i]);
    }

private:
    void add(int i, int delta) {
        for (; i < std::ssize(tree); i += i & -i) tree[i] += delta;
    }

    int prefix(int i) {
        int s = 0;
        for (; i > 0; i -= i & -i) s += tree[i];
        return s;
    }

public:
    void update(int index, int val) {
        add(index + 1, val - values[index]);
        values[index] = val;
    }

    int sumRange(int left, int right) { return prefix(right + 1) - prefix(left); }
};
