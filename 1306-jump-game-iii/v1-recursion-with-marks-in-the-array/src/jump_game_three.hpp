#pragma once

#include <iterator>
#include <vector>

class JumpGameThree {
public:
    bool canReach(std::vector<int>& arr, int start) {
        if (start < 0 || start >= std::ssize(arr) || arr[start] < 0) return false;
        if (arr[start] == 0) return true;
        int jump = arr[start];
        arr[start] = -jump;
        return canReach(arr, start + jump) || canReach(arr, start - jump);
    }
};
