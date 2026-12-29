#pragma once

#include <algorithm>
#include <bit>
#include <vector>

class FinishAllJobs {
public:
    int minimumTimeRequired(const std::vector<int>& jobs, int k) {
        int all = 1 << static_cast<int>(jobs.size());
        std::vector<int> sum(all);
        for (int mask = 1; mask < all; ++mask) {
            int low = std::countr_zero(static_cast<unsigned>(mask));
            sum[mask] = sum[mask & (mask - 1)] + jobs[low];
        }
        std::vector<int> time = sum;  // one worker does everything
        for (int worker = 2; worker <= k; ++worker) {
            for (int mask = all - 1; mask > 0; --mask)
                for (int mine = mask; mine > 0; mine = (mine - 1) & mask)
                    time[mask] = std::min(time[mask], std::max(sum[mine], time[mask ^ mine]));
        }
        return time[all - 1];
    }
};
