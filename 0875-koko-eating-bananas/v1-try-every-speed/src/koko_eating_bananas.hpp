#pragma once

#include <vector>

class KokoEatingBananas {
public:
    int minEatingSpeed(const std::vector<int>& piles, int h) {
        int speed = 1;
        while (hours(piles, speed) > h) ++speed;
        return speed;
    }

private:
    long long hours(const std::vector<int>& piles, int speed) {
        long long hours = 0;
        for (int pile : piles) hours += (pile - 1) / speed + 1;
        return hours;
    }
};
