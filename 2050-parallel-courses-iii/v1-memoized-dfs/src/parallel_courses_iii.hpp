#pragma once

#include <algorithm>
#include <vector>

class ParallelCoursesIII {
    std::vector<std::vector<int>> needs;
    std::vector<int> time;
    std::vector<int> finish_;

public:
    int minimumTime(int n, const std::vector<std::vector<int>>& relations, const std::vector<int>& time) {
        this->time = time;
        needs = {};
        for (int i = 0; i < n; ++i) needs.emplace_back();
        for (const std::vector<int>& r : relations) needs[r[1] - 1].push_back(r[0] - 1);
        finish_ = std::vector<int>(n);
        int months = 0;
        for (int i = 0; i < n; ++i) months = std::max(months, finish(i));
        return months;
    }

private:
    int finish(int c) {
        if (finish_[c] > 0) return finish_[c];
        int start = 0;
        for (int p : needs[c]) start = std::max(start, finish(p));
        return finish_[c] = start + time[c];
    }
};
