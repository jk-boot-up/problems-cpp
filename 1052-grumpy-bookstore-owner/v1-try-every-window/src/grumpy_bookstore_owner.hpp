#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class GrumpyBookstoreOwner {
public:
    int maxSatisfied(const std::vector<int>& customers, const std::vector<int>& grumpy, int minutes) {
        int best = 0;
        for (int from = 0; from + minutes <= std::ssize(customers); ++from) {
            int sum = 0;
            for (int i = 0; i < std::ssize(customers); ++i)
                if (grumpy[i] == 0 || (i >= from && i < from + minutes)) sum += customers[i];
            best = std::max(best, sum);
        }
        return best;
    }
};
