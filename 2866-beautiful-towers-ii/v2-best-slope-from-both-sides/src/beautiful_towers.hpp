#pragma once

#include <algorithm>
#include <iterator>
#include <stack>
#include <vector>

class BeautifulTowers {
public:
    long long maximumSumOfHeights(const std::vector<int>& maxHeights) {
        int n = std::ssize(maxHeights);
        std::vector<long long> left = slopes(maxHeights), right = slopes({maxHeights.rbegin(), maxHeights.rend()});
        long long best = 0;
        for (int i = 0; i < n; ++i) best = std::max(best, left[i] + right[n - 1 - i] - maxHeights[i]);
        return best;
    }

private:
    /** sum[i]: the largest sum of a slope that rises from the left end up to tower i. */
    std::vector<long long> slopes(const std::vector<int>& h) {
        int n = std::ssize(h);
        std::vector<long long> sum(n);
        std::stack<int> stack;
        for (int i = 0; i < n; ++i) {
            while (!stack.empty() && h[stack.top()] >= h[i]) stack.pop();
            int lower = stack.empty() ? -1 : stack.top();
            sum[i] = static_cast<long long>(i - lower) * h[i] + (lower < 0 ? 0 : sum[lower]);
            stack.push(i);
        }
        return sum;
    }
};
