from app.services.song_service import SongService
from app.services.playlist_service import PlaylistService
from app.dao.mood_dao import MoodDAO


song_service = SongService()
playlist_service = PlaylistService()
mood_dao = MoodDAO()


# =========================================================
# MOODS
# =========================================================

def show_moods():

    print("\n========== MOODS ==========")

    moods = mood_dao.get_all()

    if not moods:
        print("No moods found.")
        return

    for mood in moods:
        description = mood.get(
            "description",
            ""
        )

        print(
            f"{mood['id']}. "
            f"{mood['name']} - "
            f"{description}"
        )


# =========================================================
# SONGS
# =========================================================

def show_songs():

    print("\n========== SONGS ==========")

    songs = song_service.get_all_songs()

    if not songs:
        print("No songs found.")
        return

    for song in songs:

        print(
            f"{song['id']}. "
            f"{song['title']}"
        )


def search_songs():

    title = input(
        "\nEnter song title to search: "
    ).strip()

    if not title:
        print("\n❌ Search text cannot be empty.")
        return

    try:

        songs = song_service.search_songs(
            title
        )

        print(
            "\n========== SEARCH RESULTS =========="
        )

        if not songs:
            print("No matching songs found.")
            return

        for song in songs:

            print(
                f"{song['id']}. "
                f"{song['title']}"
            )

    except Exception as e:

        print(
            f"\n❌ Error: {e}"
        )


def add_song():

    title = input(
        "\nEnter new song title: "
    ).strip()

    if not title:
        print(
            "\n❌ Song title cannot be empty."
        )
        return

    try:

        song = song_service.add_song(
            title
        )

        print(
            "\n✅ Song added successfully!"
        )

        if song:
            print(
                f"Song ID: {song['id']}"
            )
            print(
                f"Title: {song['title']}"
            )

    except Exception as e:

        print(
            f"\n❌ Error: {e}"
        )


def update_song():

    try:

        song_id = int(
            input(
                "\nEnter song ID to update: "
            )
        )

        new_title = input(
            "Enter new song title: "
        ).strip()

        if not new_title:
            print(
                "\n❌ Song title cannot be empty."
            )
            return

        song = song_service.update_song(
            song_id,
            new_title
        )

        print(
            "\n✅ Song updated successfully!"
        )

        if song:
            print(
                f"ID: {song['id']}"
            )
            print(
                f"Title: {song['title']}"
            )

    except ValueError as e:

        print(
            f"\n❌ {e}"
        )

    except Exception as e:

        print(
            f"\n❌ Error: {e}"
        )


def delete_song():

    try:

        song_id = int(
            input(
                "\nEnter song ID to delete: "
            )
        )

        song_service.delete_song(
            song_id
        )

        print(
            "\n✅ Song deleted successfully!"
        )

    except ValueError as e:

        print(
            f"\n❌ {e}"
        )

    except Exception as e:

        print(
            f"\n❌ Error: {e}"
        )


# =========================================================
# PLAYLISTS
# =========================================================

def show_playlists():

    print(
        "\n========== PLAYLISTS =========="
    )

    playlists = (
        playlist_service
        .get_all_playlists()
    )

    if not playlists:

        print("No playlists found.")
        return

    for playlist in playlists:

        print(
            f"{playlist['id']}. "
            f"{playlist['name']} "
            f"(Mood ID: {playlist['mood_id']})"
        )


def create_playlist():

    try:

        name = input(
            "\nEnter playlist name: "
        ).strip()

        if not name:

            print(
                "\n❌ Playlist name cannot be empty."
            )
            return

        show_moods()

        mood_id = int(
            input(
                "\nEnter mood ID: "
            )
        )

        playlist = (
            playlist_service
            .create_playlist(
                name,
                mood_id
            )
        )

        print(
            "\n✅ Playlist created successfully!"
        )

        if playlist:

            print(
                f"Playlist ID: "
                f"{playlist['id']}"
            )

            print(
                f"Name: "
                f"{playlist['name']}"
            )

            print(
                f"Mood ID: "
                f"{playlist['mood_id']}"
            )

    except ValueError as e:

        print(
            f"\n❌ {e}"
        )

    except Exception as e:

        print(
            f"\n❌ Error: {e}"
        )


def update_playlist():

    try:

        playlist_id = int(
            input(
                "\nEnter playlist ID to update: "
            )
        )

        name = input(
            "Enter new playlist name: "
        ).strip()

        if not name:

            print(
                "\n❌ Playlist name cannot be empty."
            )
            return

        show_moods()

        mood_id = int(
            input(
                "\nEnter new mood ID: "
            )
        )

        playlist = (
            playlist_service
            .update_playlist(
                playlist_id,
                name,
                mood_id
            )
        )

        print(
            "\n✅ Playlist updated successfully!"
        )

        if playlist:

            print(
                f"Playlist ID: "
                f"{playlist['id']}"
            )

            print(
                f"Name: "
                f"{playlist['name']}"
            )

            print(
                f"Mood ID: "
                f"{playlist['mood_id']}"
            )

    except ValueError as e:

        print(
            f"\n❌ {e}"
        )

    except Exception as e:

        print(
            f"\n❌ Error: {e}"
        )


def delete_playlist():

    try:

        playlist_id = int(
            input(
                "\nEnter playlist ID to delete: "
            )
        )

        playlist_service.delete_playlist(
            playlist_id
        )

        print(
            "\n✅ Playlist deleted successfully!"
        )

    except ValueError as e:

        print(
            f"\n❌ {e}"
        )

    except Exception as e:

        print(
            f"\n❌ Error: {e}"
        )


# =========================================================
# PLAYLIST ↔ SONG
# =========================================================

def add_song_to_playlist():

    try:

        playlist_id = int(
            input(
                "\nEnter playlist ID: "
            )
        )

        song_id = int(
            input(
                "Enter song ID: "
            )
        )

        playlist_service.add_song_to_playlist(
            playlist_id,
            song_id
        )

        print(
            "\n✅ Song added to playlist!"
        )

    except ValueError as e:

        print(
            f"\n❌ {e}"
        )

    except Exception as e:

        print(
            f"\n❌ Error: {e}"
        )


def remove_song_from_playlist():

    try:

        playlist_id = int(
            input(
                "\nEnter playlist ID: "
            )
        )

        song_id = int(
            input(
                "Enter song ID: "
            )
        )

        playlist_service.remove_song_from_playlist(
            playlist_id,
            song_id
        )

        print(
            "\n✅ Song removed from playlist!"
        )

    except ValueError as e:

        print(
            f"\n❌ {e}"
        )

    except Exception as e:

        print(
            f"\n❌ Error: {e}"
        )


def view_playlist_songs():

    try:

        playlist_id = int(
            input(
                "\nEnter playlist ID: "
            )
        )

        playlist = (
            playlist_service
            .get_playlist(
                playlist_id
            )
        )

        songs = (
            playlist_service
            .get_playlist_songs(
                playlist_id
            )
        )

        print(
            f"\n========== "
            f"{playlist['name']} =========="
        )

        if not songs:

            print(
                "No songs in this playlist."
            )
            return

        for song in songs:

            print(
                f"{song['id']}. "
                f"{song['title']}"
            )

    except ValueError as e:

        print(
            f"\n❌ {e}"
        )

    except Exception as e:

        print(
            f"\n❌ Error: {e}"
        )


# =========================================================
# MOOD RECOMMENDATIONS
# =========================================================

def mood_recommendations():

    try:

        show_moods()

        mood_id = int(
            input(
                "\nEnter mood ID: "
            )
        )

        playlists = (
            playlist_service
            .get_playlists_by_mood(
                mood_id
            )
        )

        print(
            "\n========== "
            "MOOD RECOMMENDATIONS "
            "=========="
        )

        if not playlists:

            print(
                "No playlists found for this mood."
            )
            return

        for playlist in playlists:

            print(
                f"\n🎵 {playlist['name']}"
            )

            songs = (
                playlist_service
                .get_playlist_songs(
                    playlist['id']
                )
            )

            if not songs:

                print(
                    "   No songs available."
                )
                continue

            for song in songs:

                print(
                    f"   • {song['title']}"
                )

    except ValueError as e:

        print(
            f"\n❌ {e}"
        )

    except Exception as e:

        print(
            f"\n❌ Error: {e}"
        )


# =========================================================
# MAIN MENU
# =========================================================

def show_menu():

    while True:

        print("\n")
        print("=" * 60)
        print(
            "🎵 MOOD-BASED MUSIC PLAYLIST MANAGER"
        )
        print("=" * 60)

        print("\nSONG MANAGEMENT")
        print("1.  View Songs")
        print("2.  Search Songs")
        print("3.  Add Song")
        print("4.  Update Song")
        print("5.  Delete Song")

        print("\nMOOD MANAGEMENT")
        print("6.  View Moods")

        print("\nPLAYLIST MANAGEMENT")
        print("7.  View Playlists")
        print("8.  Create Playlist")
        print("9.  Update Playlist")
        print("10. Delete Playlist")

        print("\nPLAYLIST - SONG MANAGEMENT")
        print("11. Add Song to Playlist")
        print("12. Remove Song from Playlist")
        print("13. View Playlist Songs")

        print("\nRECOMMENDATION")
        print("14. Mood-Based Recommendations")

        print("\n0.  Exit")

        choice = input(
            "\nEnter your choice: "
        ).strip()

        if choice == "1":

            show_songs()

        elif choice == "2":

            search_songs()

        elif choice == "3":

            add_song()

        elif choice == "4":

            update_song()

        elif choice == "5":

            delete_song()

        elif choice == "6":

            show_moods()

        elif choice == "7":

            show_playlists()

        elif choice == "8":

            create_playlist()

        elif choice == "9":

            update_playlist()

        elif choice == "10":

            delete_playlist()

        elif choice == "11":

            add_song_to_playlist()

        elif choice == "12":

            remove_song_from_playlist()

        elif choice == "13":

            view_playlist_songs()

        elif choice == "14":

            mood_recommendations()

        elif choice == "0":

            print(
                "\nThank you for using "
                "Mood-Based Music Playlist Manager!"
            )

            break

        else:

            print(
                "\n❌ Invalid choice."
                " Please try again."
            )


if __name__ == "__main__":

    show_menu()