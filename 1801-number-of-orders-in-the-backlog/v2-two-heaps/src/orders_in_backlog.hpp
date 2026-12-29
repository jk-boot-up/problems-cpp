#pragma once

#include <algorithm>
#include <queue>
#include <vector>

class OrdersInBacklog {
    struct Order {
        int price;
        int amount;
    };

    struct LowestOnTop {
        bool operator()(const Order& a, const Order& b) const { return a.price > b.price; }
    };

    struct HighestOnTop {
        bool operator()(const Order& a, const Order& b) const { return a.price < b.price; }
    };

public:
    int getNumberOfBacklogOrders(const std::vector<std::vector<int>>& orders) {
        std::priority_queue<Order, std::vector<Order>, HighestOnTop> buy;
        std::priority_queue<Order, std::vector<Order>, LowestOnTop> sell;
        for (const std::vector<int>& o : orders) {
            const int price = o[0];
            if (o[2] == 0) {
                int left = trade(sell, o[1], [&](int offered) { return offered <= price; });
                if (left > 0) buy.push({price, left});
            } else {
                int left = trade(buy, o[1], [&](int offered) { return offered >= price; });
                if (left > 0) sell.push({price, left});
            }
        }
        return static_cast<int>((drain(buy) + drain(sell)) % 1'000'000'007);
    }

private:
    /** Trades with the best orders of the other side; returns the amount that is left. */
    template <typename Heap, typename Accepts>
    int trade(Heap& other, int left, Accepts accepts) {
        while (left > 0 && !other.empty() && accepts(other.top().price)) {
            Order best = other.top();
            other.pop();
            int traded = std::min(left, best.amount);
            left -= traded;
            best.amount -= traded;
            if (best.amount > 0) other.push(best);
        }
        return left;
    }

    template <typename Heap>
    long long drain(Heap& heap) {
        long long total = 0;
        for (; !heap.empty(); heap.pop()) total += heap.top().amount;
        return total;
    }
};
