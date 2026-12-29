#include "../src/music_playlists.hpp"

#include "check.hpp"

static MusicPlaylists solution;

TEST(examples) {
    expectEqual(6, solution.numMusicPlaylists(3, 3, 1));
    expectEqual(6, solution.numMusicPlaylists(2, 3, 0));
    expectEqual(2, solution.numMusicPlaylists(2, 3, 1));
    expectEqual(36, solution.numMusicPlaylists(3, 4, 0));
}
