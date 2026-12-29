#include "../src/twitter.hpp"

#include "check.hpp"

TEST(example) {
    Twitter t;
    t.postTweet(1, 5);
    expectEqual({5}, t.getNewsFeed(1));
    t.follow(1, 2);
    t.postTweet(2, 6);
    expectEqual({6, 5}, t.getNewsFeed(1));
    t.unfollow(1, 2);
    expectEqual({5}, t.getNewsFeed(1));
}

TEST(onlyTenNewest) {
    Twitter t;
    for (int i = 0; i < 12; ++i) t.postTweet(1, i);
    expectEqual({11, 10, 9, 8, 7, 6, 5, 4, 3, 2}, t.getNewsFeed(1));
}
