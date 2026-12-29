#pragma once

#include <vector>

class PeopleAwareOfSecret {
public:
    int peopleAwareOfSecret(int n, int delay, int forget) {
        int mod = 1'000'000'007;
        std::vector<long long> fresh(n + 1);
        fresh[1] = 1;
        long long sharing = 0, know = 0;
        for (int day = 2; day <= n; ++day) {
            if (day > delay) sharing += fresh[day - delay];
            if (day > forget) sharing += mod - fresh[day - forget];
            fresh[day] = sharing %= mod;
        }
        for (int day = n - forget + 1; day <= n; ++day) know += fresh[day];
        return static_cast<int>(know % mod);
    }
};
