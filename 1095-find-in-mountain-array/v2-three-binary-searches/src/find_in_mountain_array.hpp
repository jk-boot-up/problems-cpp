#pragma once

#include <iterator>
#include <numeric>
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
        int lo = 0, hi = mountainArr.length() - 1;
        while (lo < hi) {
            int mid = std::midpoint(lo, hi);
            if (mountainArr.get(mid) < mountainArr.get(mid + 1)) lo = mid + 1;
            else hi = mid;
        }
        int peak = lo, left = search(mountainArr, target, 0, peak, true);
        return left >= 0 ? left : search(mountainArr, target, peak, mountainArr.length() - 1, false);
    }

private:
    int search(const MountainArray& a, int target, int lo, int hi, bool rising) {
        while (lo <= hi) {
            int mid = std::midpoint(lo, hi), value = a.get(mid);
            if (value == target) return mid;
            if ((value < target) == rising) lo = mid + 1;
            else hi = mid - 1;
        }
        return -1;
    }
};
