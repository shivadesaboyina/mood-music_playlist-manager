from app.dao.playlist_dao import PlaylistDAO
from app.dao.song_dao import SongDAO
from app.dao.mood_dao import MoodDAO


class PlaylistService:

    def __init__(self):
        self.playlist_dao = PlaylistDAO()
        self.song_dao = SongDAO()
        self.mood_dao = MoodDAO()

    # =========================================================
    # PLAYLIST CRUD
    # =========================================================

    def get_all_playlists(self):
        return self.playlist_dao.get_all()

    def get_playlist(self, playlist_id):

        playlist = self.playlist_dao.get_by_id(
            playlist_id
        )

        if not playlist:
            raise ValueError(
                "Playlist not found."
            )

        return playlist

    def create_playlist(self, name, mood_id):

        name = name.strip()

        if not name:
            raise ValueError(
                "Playlist name cannot be empty."
            )

        mood = self.mood_dao.get_by_id(
            mood_id
        )

        if not mood:
            raise ValueError(
                "Mood does not exist."
            )

        return self.playlist_dao.create(
            name,
            mood_id
        )

    def update_playlist(
        self,
        playlist_id,
        name,
        mood_id
    ):

        name = name.strip()

        if not name:
            raise ValueError(
                "Playlist name cannot be empty."
            )

        playlist = self.playlist_dao.get_by_id(
            playlist_id
        )

        if not playlist:
            raise ValueError(
                "Playlist not found."
            )

        mood = self.mood_dao.get_by_id(
            mood_id
        )

        if not mood:
            raise ValueError(
                "Mood does not exist."
            )

        return self.playlist_dao.update(
            playlist_id,
            name,
            mood_id
        )

    def delete_playlist(self, playlist_id):

        playlist = self.playlist_dao.get_by_id(
            playlist_id
        )

        if not playlist:
            raise ValueError(
                "Playlist not found."
            )

        return self.playlist_dao.delete(
            playlist_id
        )

    # =========================================================
    # MOOD FILTERING
    # =========================================================

    def get_playlists_by_mood(self, mood_id):

        mood = self.mood_dao.get_by_id(
            mood_id
        )

        if not mood:
            raise ValueError(
                "Mood does not exist."
            )

        return self.playlist_dao.get_by_mood(
            mood_id
        )

    # =========================================================
    # PLAYLIST SONG MANAGEMENT
    # =========================================================

    def get_playlist_songs(self, playlist_id):

        playlist = self.playlist_dao.get_by_id(
            playlist_id
        )

        if not playlist:
            raise ValueError(
                "Playlist not found."
            )

        links = (
            self.playlist_dao
            .get_playlist_song_links(
                playlist_id
            )
        )

        if not links:
            return []

        song_ids = list({
            link["song_id"]
            for link in links
        })

        songs = []

        for song_id in song_ids:

            song = self.song_dao.get_by_id(
                song_id
            )

            if song:
                songs.append(song)

        return songs

    def add_song_to_playlist(
        self,
        playlist_id,
        song_id
    ):

        playlist = self.playlist_dao.get_by_id(
            playlist_id
        )

        if not playlist:
            raise ValueError(
                "Playlist not found."
            )

        song = self.song_dao.get_by_id(
            song_id
        )

        if not song:
            raise ValueError(
                "Song not found."
            )

        existing_links = (
            self.playlist_dao
            .get_playlist_song_links(
                playlist_id
            )
        )

        for link in existing_links:

            if link["song_id"] == song_id:
                raise ValueError(
                    "Song is already in this playlist."
                )

        return self.playlist_dao.add_song(
            playlist_id,
            song_id
        )

    def remove_song_from_playlist(
        self,
        playlist_id,
        song_id
    ):

        playlist = self.playlist_dao.get_by_id(
            playlist_id
        )

        if not playlist:
            raise ValueError(
                "Playlist not found."
            )

        links = (
            self.playlist_dao
            .get_playlist_song_links(
                playlist_id
            )
        )

        found = any(
            link["song_id"] == song_id
            for link in links
        )

        if not found:
            raise ValueError(
                "Song is not in this playlist."
            )

        return self.playlist_dao.remove_song(
            playlist_id,
            song_id
        )

    # =========================================================
    # MOOD-BASED RECOMMENDATIONS
    # =========================================================

    def get_mood_recommendations(self, mood_id):

        # ---------------------------------------------
        # 1. Check whether mood exists
        # ---------------------------------------------

        mood = self.mood_dao.get_by_id(
            mood_id
        )

        if not mood:
            raise ValueError(
                "Mood does not exist."
            )

        # ---------------------------------------------
        # 2. Get playlists belonging to this mood
        # ---------------------------------------------

        playlists = self.playlist_dao.get_by_mood(
            mood_id
        )

        if not playlists:
            return {
                "mood": mood,
                "playlists": [],
                "songs": []
            }

        # ---------------------------------------------
        # 3. Collect songs from all mood playlists
        # ---------------------------------------------

        songs = []
        added_song_ids = set()

        for playlist in playlists:

            playlist_id = playlist["id"]

            links = (
                self.playlist_dao
                .get_playlist_song_links(
                    playlist_id
                )
            )

            for link in links:

                song_id = link["song_id"]

                # Avoid duplicate songs
                if song_id in added_song_ids:
                    continue

                song = self.song_dao.get_by_id(
                    song_id
                )

                if song:

                    songs.append(song)

                    added_song_ids.add(
                        song_id
                    )

        # ---------------------------------------------
        # 4. Return recommendation result
        # ---------------------------------------------

        return {
            "mood": mood,
            "playlists": playlists,
            "songs": songs
        }