#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class MaximumSpellDamage {
public:
    long long maximumTotalDamage(const std::vector<int>& power) {
        std::vector<int> a = power;
        std::sort(a.begin(), a.end());
        int n = std::ssize(a);
        std::vector<long long> best(n + 1);
        for (int i = 0, allowed = 0; i < n;) {
            int j = i;
            while (j < n && a[j] == a[i]) ++j;
            while (a[allowed] < a[i] - 2) ++allowed;
            long long before = best[i];
            long long total = std::max(before, best[allowed] + static_cast<long long>(j - i) * a[i]);
            // inside the group nothing is gained yet; the whole group counts at its end
            for (++i; i < j; ++i) best[i] = before;
            best[j] = total;
        }
        return best[n];
    }
};
