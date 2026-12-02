from app.dao.song_dao import SongDAO


class SongService:

    def __init__(self):
        self.dao = SongDAO()


    def get_all_songs(self):
        return self.dao.get_all()


    def get_song(self, song_id):

        if song_id <= 0:
            raise ValueError("Song ID must be positive")

        song = self.dao.get_by_id(song_id)

        if not song:
            raise ValueError("Song not found")

        return song


    def search_songs(self, title):

        if not title.strip():
            raise ValueError("Song title cannot be empty")

        return self.dao.search_by_title(title)


    def add_song(self, title):

        title = title.strip()

        if not title:
            raise ValueError("Song title cannot be empty")

        return self.dao.create(title)


    def update_song(self, song_id, title):

        title = title.strip()

        if not title:
            raise ValueError("Song title cannot be empty")

        song = self.dao.get_by_id(song_id)

        if not song:
            raise ValueError("Song not found")

        return self.dao.update(song_id, title)


    def delete_song(self, song_id):

        song = self.dao.get_by_id(song_id)

        if not song:
            raise ValueError("Song not found")

        return self.dao.delete(song_id)