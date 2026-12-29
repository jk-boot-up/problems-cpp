#pragma once

#include <vector>

class PeopleAwareOfSecret {
public:
    int peopleAwareOfSecret(int n, int delay, int forget) {
        int mod = 1'000'000'007;
        std::vector<long long> fresh(n + 1);
        fresh[1] = 1;
        long long know = 0;
        for (int day = 1; day <= n; ++day) {
            for (int later = day + delay; later < day + forget && later <= n; ++later)
                fresh[later] = (fresh[later] + fresh[day]) % mod;
            if (day + forget > n) know += fresh[day];
        }
        return static_cast<int>(know % mod);
    }
};
