#pragma once

#include <iterator>
#include <queue>
#include <vector>

class PairRemoval {
public:
    int minimumPairRemoval(const std::vector<int>& nums) {
        int n = std::ssize(nums), falls = 0, operations = 0;
        std::vector<long long> value(n);
        std::vector<int> before(n);
        std::vector<int> after(n);
        std::vector<bool> gone(n);
        auto pairsOrder = [](const std::vector<long long>& a, const std::vector<long long>& b) {
            return a[0] != b[0] ? a[0] > b[0] : a[1] > b[1];
        };
        std::priority_queue<std::vector<long long>, std::vector<std::vector<long long>>, decltype(pairsOrder)> pairs(
            pairsOrder);
        for (int i = 0; i < n; ++i) {
            value[i] = nums[i];
            before[i] = i - 1;
            after[i] = i + 1;
            if (i + 1 < n) pairs.push({static_cast<long long>(nums[i]) + nums[i + 1], i});
            if (i + 1 < n && nums[i] > nums[i + 1]) ++falls;
        }
        while (falls > 0) {
            std::vector<long long> pair = pairs.top();
            pairs.pop();
            int i = static_cast<int>(pair[1]), j = after[i];
            if (gone[i] || j == n || value[i] + value[j] != pair[0]) continue;  // outdated
            int left = before[i], right = after[j];
            if (left >= 0 && value[left] > value[i]) --falls;
            if (value[i] > value[j]) --falls;
            if (right < n && value[j] > value[right]) --falls;
            value[i] = pair[0];
            gone[j] = true;
            after[i] = right;
            if (right < n) before[right] = i;
            ++operations;
            if (left >= 0) {
                if (value[left] > value[i]) ++falls;
                pairs.push({value[left] + value[i], left});
            }
            if (right < n) {
                if (value[i] > value[right]) ++falls;
                pairs.push({value[i] + value[right], i});
            }
        }
        return operations;
    }
};
