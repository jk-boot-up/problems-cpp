#pragma once

#include <iterator>
#include <vector>

class SnapshotArray {
    struct Version {
        int snapId;
        int value;
    };

    std::vector<std::vector<Version>> history;
    int snapId = 0;

public:
    explicit SnapshotArray(int length) : history(length, {{0, 0}}) {}

    void set(int index, int val) {
        Version& last = history[index].back();
        if (last.snapId == snapId) last.value = val;
        else history[index].push_back({snapId, val});
    }

    int snap() { return snapId++; }

    int get(int index, int snap_id) {
        const std::vector<Version>& h = history[index];
        int lo = 0, hi = std::ssize(h) - 1;
        while (lo < hi) {
            int mid = lo + (hi - lo + 1) / 2;
            if (h[mid].snapId <= snap_id) lo = mid;
            else hi = mid - 1;
        }
        return h[lo].value;
    }
};
