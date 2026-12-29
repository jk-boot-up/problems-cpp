#pragma once

#include <iterator>
#include <vector>

class CouplesHoldingHands {
public:
    int minSwapsCouples(std::vector<int> row) {
        std::vector<int> seat(row.size());
        for (int i = 0; i < std::ssize(row); ++i) seat[row[i]] = i;
        int swaps = 0;
        for (int i = 0; i < std::ssize(row); i += 2) {
            int partner = row[i] ^ 1, other = row[i + 1];
            if (other == partner) continue;
            int from = seat[partner];
            row[from] = other;
            seat[other] = from;
            row[i + 1] = partner;
            seat[partner] = i + 1;
            ++swaps;
        }
        return swaps;
    }
};
