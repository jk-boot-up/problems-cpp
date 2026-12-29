#pragma once

#include <iterator>
#include <utility>
#include <vector>

/** Given by LeetCode: the array can only be read through get() and length(). */
class MountainArray {
    std::vector<int> values;

public:
    explicit MountainArray(std::vector<int> values) : values(std::move(values)) {}

    int get(int index) const { return values.at(index); }

    int length() const { return std::ssize(values); }
};

class FindInMountainArray {
public:
    int findInMountainArray(int target, const MountainArray& mountainArr) {
        for (int i = 0; i < mountainArr.length(); ++i) {
            if (mountainArr.get(i) == target) return i;
        }
        return -1;
    }
};
