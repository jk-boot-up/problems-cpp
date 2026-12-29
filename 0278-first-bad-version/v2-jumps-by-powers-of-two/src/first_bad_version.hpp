#pragma once

#include <functional>
#include <utility>

class FirstBadVersion {
    std::function<bool(int)> isBadVersion;

public:
    explicit FirstBadVersion(std::function<bool(int)> isBadVersion) : isBadVersion(std::move(isBadVersion)) {}

    int firstBadVersion(int n) {
        int good = 0;
        for (int jump = 1 << 30; jump > 0; jump /= 2)
            if (jump <= n - good && !isBadVersion(good + jump)) good += jump;
        return good + 1;
    }
};
