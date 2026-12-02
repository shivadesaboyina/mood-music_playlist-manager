from app.config import supabase


class PlaylistDAO:

    def get_all(self):
        response = (
            supabase
            .table("playlists")
            .select("*")
            .order("id")
            .execute()
        )

        return response.data or []

    def get_by_id(self, playlist_id):
        response = (
            supabase
            .table("playlists")
            .select("*")
            .eq("id", playlist_id)
            .limit(1)
            .execute()
        )

        data = response.data or []

        return data[0] if data else None

    def get_by_mood(self, mood_id):
        response = (
            supabase
            .table("playlists")
            .select("*")
            .eq("mood_id", mood_id)
            .order("id")
            .execute()
        )

        return response.data or []

    def create(self, name, mood_id):
        response = (
            supabase
            .table("playlists")
            .insert({
                "name": name,
                "mood_id": mood_id
            })
            .execute()
        )

        data = response.data or []

        return data[0] if data else None

    def update(self, playlist_id, name, mood_id):
        response = (
            supabase
            .table("playlists")
            .update({
                "name": name,
                "mood_id": mood_id
            })
            .eq("id", playlist_id)
            .execute()
        )

        data = response.data or []

        return data[0] if data else None

    def delete(self, playlist_id):

        # Remove playlist-song relationships first
        (
            supabase
            .table("playlist_songs")
            .delete()
            .eq("playlist_id", playlist_id)
            .execute()
        )

        # Then delete playlist
        (
            supabase
            .table("playlists")
            .delete()
            .eq("id", playlist_id)
            .execute()
        )

        return True

    def get_playlist_song_links(self, playlist_id):
        response = (
            supabase
            .table("playlist_songs")
            .select("*")
            .eq("playlist_id", playlist_id)
            .execute()
        )

        return response.data or []

    def add_song(self, playlist_id, song_id):
        response = (
            supabase
            .table("playlist_songs")
            .insert({
                "playlist_id": playlist_id,
                "song_id": song_id
            })
            .execute()
        )

        data = response.data or []

        return data[0] if data else None

    def remove_song(self, playlist_id, song_id):
        (
            supabase
            .table("playlist_songs")
            .delete()
            .eq("playlist_id", playlist_id)
            .eq("song_id", song_id)
            .execute()
        )

        return True