#pragma once

#include <algorithm>
#include <vector>

class MeetingRoomsIII {
public:
    int mostBooked(int n, const std::vector<std::vector<int>>& meetings) {
        std::vector<std::vector<int>> m = meetings;
        std::stable_sort(m.begin(), m.end(),
                         [](const std::vector<int>& a, const std::vector<int>& b) { return a[0] < b[0]; });
        std::vector<long long> freeAt(n);
        std::vector<int> count(n);
        for (const std::vector<int>& x : m) {
            int room = 0;
            for (int r = 0; r < n; ++r) {
                if (freeAt[r] <= x[0]) {
                    room = r;
                    break;
                }
                if (freeAt[r] < freeAt[room]) room = r;
            }
            freeAt[room] = (std::max<long long>(freeAt[room], x[0])) + x[1] - x[0];
            ++count[room];
        }
        int best = 0;
        for (int i = 1; i < n; ++i)
            if (count[i] > count[best]) best = i;
        return best;
    }
};
