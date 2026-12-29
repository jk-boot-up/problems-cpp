#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class GrumpyBookstoreOwner {
public:
    int maxSatisfied(const std::vector<int>& customers, const std::vector<int>& grumpy, int minutes) {
        int calm = 0, saved = 0, best = 0;
        for (int i = 0; i < std::ssize(customers); ++i) {
            if (grumpy[i] == 0) calm += customers[i];
            else saved += customers[i];
            if (i >= minutes && grumpy[i - minutes] == 1) saved -= customers[i - minutes];
            best = std::max(best, saved);
        }
        return calm + best;
    }
};
