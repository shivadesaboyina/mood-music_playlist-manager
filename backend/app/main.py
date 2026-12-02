import os
import base64
from urllib.parse import quote

import requests
from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from supabase import create_client, Client


# =========================================================
# LOAD ENVIRONMENT VARIABLES
# =========================================================

load_dotenv()


# =========================================================
# SUPABASE CONFIGURATION
# =========================================================

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

if not SUPABASE_URL:
    raise RuntimeError("SUPABASE_URL is missing from .env")

if not SUPABASE_KEY:
    raise RuntimeError("SUPABASE_KEY is missing from .env")

supabase: Client = create_client(
    SUPABASE_URL,
    SUPABASE_KEY
)


# =========================================================
# SPOTIFY CONFIGURATION
# =========================================================

SPOTIFY_CLIENT_ID = os.getenv("SPOTIFY_CLIENT_ID")
SPOTIFY_CLIENT_SECRET = os.getenv("SPOTIFY_CLIENT_SECRET")


# =========================================================
# FASTAPI APPLICATION
# =========================================================

app = FastAPI(
    title="Mood-Based Music Playlist Manager API",
    version="3.0.0"
)


# =========================================================
# CORS
# =========================================================

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:5500",
        "http://localhost:5500",
        "http://127.0.0.1:5173",
        "http://localhost:5173",
    ],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)


# =========================================================
# HOME
# =========================================================

@app.get("/")
def home():
    return {
        "status": "success",
        "message": "Mood Music API is running",
        "version": "3.0.0"
    }


# =========================================================
# GET MOODS
# =========================================================

@app.get("/moods")
def get_moods():

    try:

        response = (
            supabase
            .table("moods")
            .select("*")
            .execute()
        )

        moods = response.data or []

        return {
            "status": "success",
            "count": len(moods),
            "moods": moods
        }

    except Exception as e:

        print("Mood loading error:", e)

        return {
            "status": "error",
            "message": str(e),
            "moods": []
        }


# =========================================================
# GET SONGS BY MOOD
# =========================================================

@app.get("/songs/{mood_id}")
def get_songs_by_mood(mood_id: int):

    try:

        # -------------------------------------------------
        # FIND PLAYLISTS FOR MOOD
        # -------------------------------------------------

        playlists_response = (
            supabase
            .table("playlists")
            .select("id")
            .eq("mood_id", mood_id)
            .execute()
        )

        playlists = playlists_response.data or []

        if not playlists:

            return {
                "status": "success",
                "count": 0,
                "songs": []
            }

        playlist_ids = [
            playlist["id"]
            for playlist in playlists
        ]

        # -------------------------------------------------
        # FIND SONGS IN PLAYLISTS
        # -------------------------------------------------

        playlist_songs_response = (
            supabase
            .table("playlist_songs")
            .select("song_id")
            .in_("playlist_id", playlist_ids)
            .execute()
        )

        playlist_songs = (
            playlist_songs_response.data or []
        )

        if not playlist_songs:

            return {
                "status": "success",
                "count": 0,
                "songs": []
            }

        song_ids = list(
            set(
                item["song_id"]
                for item in playlist_songs
            )
        )

        # -------------------------------------------------
        # GET ACTUAL SONGS
        # -------------------------------------------------

        songs_response = (
            supabase
            .table("songs")
            .select("*")
            .in_("id", song_ids)
            .execute()
        )

        songs = songs_response.data or []

        return {
            "status": "success",
            "count": len(songs),
            "songs": songs
        }

    except Exception as e:

        print("Song loading error:", e)

        return {
            "status": "error",
            "message": str(e),
            "songs": []
        }


# =========================================================
# GET PLAYLISTS
# =========================================================

@app.get("/playlists")
def get_playlists():

    try:

        response = (
            supabase
            .table("playlists")
            .select("*")
            .execute()
        )

        playlists = response.data or []

        return {
            "status": "success",
            "count": len(playlists),
            "playlists": playlists
        }

    except Exception as e:

        return {
            "status": "error",
            "message": str(e),
            "playlists": []
        }


# =========================================================
# GET PLAYLIST
# =========================================================

@app.get("/playlists/{playlist_id}")
def get_playlist(playlist_id: int):

    try:

        response = (
            supabase
            .table("playlists")
            .select("*")
            .eq("id", playlist_id)
            .execute()
        )

        playlists = response.data or []

        if not playlists:

            return {
                "status": "error",
                "message": "Playlist not found"
            }

        return {
            "status": "success",
            "playlist": playlists[0]
        }

    except Exception as e:

        return {
            "status": "error",
            "message": str(e)
        }


# =========================================================
# GET PLAYLIST SONGS
# =========================================================

@app.get("/playlists/{playlist_id}/songs")
def get_playlist_songs(playlist_id: int):

    try:

        # Get song IDs
        links_response = (
            supabase
            .table("playlist_songs")
            .select("song_id")
            .eq("playlist_id", playlist_id)
            .execute()
        )

        links = links_response.data or []

        if not links:

            return {
                "status": "success",
                "count": 0,
                "songs": []
            }

        song_ids = list(
            set(
                link["song_id"]
                for link in links
            )
        )

        # Get songs
        songs_response = (
            supabase
            .table("songs")
            .select("*")
            .in_("id", song_ids)
            .execute()
        )

        songs = songs_response.data or []

        return {
            "status": "success",
            "count": len(songs),
            "songs": songs
        }

    except Exception as e:

        return {
            "status": "error",
            "message": str(e),
            "songs": []
        }


# =========================================================
# SPOTIFY TOKEN
# =========================================================

def get_spotify_token():

    if not SPOTIFY_CLIENT_ID:
        raise ValueError(
            "SPOTIFY_CLIENT_ID is missing from .env"
        )

    if not SPOTIFY_CLIENT_SECRET:
        raise ValueError(
            "SPOTIFY_CLIENT_SECRET is missing from .env"
        )

    credentials = (
        f"{SPOTIFY_CLIENT_ID}:{SPOTIFY_CLIENT_SECRET}"
    )

    encoded_credentials = base64.b64encode(
        credentials.encode()
    ).decode()

    response = requests.post(
        "https://accounts.spotify.com/api/token",

        headers={
            "Authorization":
                f"Basic {encoded_credentials}",

            "Content-Type":
                "application/x-www-form-urlencoded"
        },

        data={
            "grant_type": "client_credentials"
        },

        timeout=15
    )

    response.raise_for_status()

    return response.json()["access_token"]


# =========================================================
# MOOD SEARCH QUERIES
# =========================================================

MOOD_QUERIES = {

    "Happy":
        "happy upbeat pop",

    "Sad":
        "sad emotional songs",

    "Relax":
        "relax chill music",

    "Study":
        "study focus music",

    "Workout":
        "workout energetic music",

    "Relaxed":
        "relaxed chill music",

    "Energetic":
        "energetic dance music",

    "Romantic":
        "romantic love songs",

    "Focus":
        "focus concentration music"
}


# =========================================================
# FIND MOOD ID
# =========================================================

def get_mood_id_by_name(mood_name):

    try:

        response = (
            supabase
            .table("moods")
            .select("id")
            .ilike("name", mood_name)
            .execute()
        )

        moods = response.data or []

        if moods:
            return moods[0]["id"]

        return None

    except Exception as e:

        print(
            "Mood ID lookup error:",
            e
        )

        return None


# =========================================================
# SUPABASE FALLBACK SONGS
# =========================================================

def get_fallback_songs(mood_name):

    print(
        f"Using Supabase fallback for {mood_name}"
    )

    mood_id = get_mood_id_by_name(
        mood_name
    )

    if not mood_id:

        return []

    # -----------------------------------------------------
    # FIND PLAYLISTS
    # -----------------------------------------------------

    playlists_response = (
        supabase
        .table("playlists")
        .select("id")
        .eq("mood_id", mood_id)
        .execute()
    )

    playlists = (
        playlists_response.data or []
    )

    if not playlists:

        return []

    playlist_ids = [
        playlist["id"]
        for playlist in playlists
    ]

    # -----------------------------------------------------
    # FIND SONG LINKS
    # -----------------------------------------------------

    links_response = (
        supabase
        .table("playlist_songs")
        .select("song_id")
        .in_(
            "playlist_id",
            playlist_ids
        )
        .execute()
    )

    links = links_response.data or []

    if not links:

        return []

    song_ids = list(
        dict.fromkeys(
            link["song_id"]
            for link in links
        )
    )

    # -----------------------------------------------------
    # GET SONGS
    # -----------------------------------------------------

    songs_response = (
        supabase
        .table("songs")
        .select("*")
        .in_("id", song_ids)
        .execute()
    )

    songs = songs_response.data or []

    result = []

    for song in songs:

        title = song.get(
            "title",
            "Unknown Song"
        )

        # Spotify web search URL
        spotify_search_text = quote(
            title
        )

        spotify_url = (
            "https://open.spotify.com/search/"
            + spotify_search_text
        )

        result.append({

            "id":
                song.get("id"),

            "title":
                title,

            "artist":
                "Available on Spotify",

            "album":
                "Mood Music",

            "image":
                None,

            "spotify_url":
                spotify_url,

            "duration_ms":
                (
                    song.get("duration", 0)
                    * 1000
                    if song.get("duration")
                    else 0
                ),

            "source":
                "supabase"

        })

    return result


# =========================================================
# SPOTIFY SEARCH
# =========================================================

@app.get("/spotify/search/{mood_name}")
def search_spotify(mood_name: str):

    try:

        # -------------------------------------------------
        # GET QUERY
        # -------------------------------------------------

        query = MOOD_QUERIES.get(
            mood_name,
            mood_name
        )

        print(
            "Spotify search query:",
            query
        )

        # -------------------------------------------------
        # TRY SPOTIFY
        # -------------------------------------------------

        try:

            token = get_spotify_token()

            response = requests.get(

                "https://api.spotify.com/v1/search",

                headers={
                    "Authorization":
                        f"Bearer {token}"
                },

                params={
                    "q": query,
                    "type": "track",
                    "limit": 10,
                    "market": "IN"
                },

                timeout=15
            )

            response.raise_for_status()

            data = response.json()

            tracks = (
                data
                .get("tracks", {})
                .get("items", [])
            )

            songs = []

            for track in tracks:

                artists = track.get(
                    "artists",
                    []
                )

                artist_names = ", ".join(
                    artist["name"]
                    for artist in artists
                )

                album = track.get(
                    "album",
                    {}
                )

                album_images = album.get(
                    "images",
                    []
                )

                image_url = None

                if album_images:

                    image_url = (
                        album_images[0]["url"]
                    )

                songs.append({

                    "id":
                        track["id"],

                    "title":
                        track["name"],

                    "artist":
                        artist_names,

                    "album":
                        album.get(
                            "name",
                            "Unknown Album"
                        ),

                    "image":
                        image_url,

                    "spotify_url":
                        track[
                            "external_urls"
                        ]["spotify"],

                    "duration_ms":
                        track.get(
                            "duration_ms",
                            0
                        ),

                    "source":
                        "spotify"

                })

            # -------------------------------------------------
            # SPOTIFY WORKED
            # -------------------------------------------------

            if songs:

                return {

                    "status":
                        "success",

                    "source":
                        "spotify",

                    "mood":
                        mood_name,

                    "query":
                        query,

                    "count":
                        len(songs),

                    "songs":
                        songs

                }

        except Exception as spotify_error:

            print(
                "Spotify API unavailable:",
                spotify_error
            )

        # -------------------------------------------------
        # SPOTIFY FAILED
        # USE SUPABASE
        # -------------------------------------------------

        fallback_songs = (
            get_fallback_songs(
                mood_name
            )
        )

        return {

            "status":
                "success",

            "source":
                "supabase_fallback",

            "mood":
                mood_name,

            "query":
                query,

            "count":
                len(fallback_songs),

            "songs":
                fallback_songs,

            "message":
                "Spotify API unavailable. "
                "Showing songs from database."

        }

    except Exception as e:

        print(
            "Recommendation error:",
            e
        )

        return {

            "status":
                "error",

            "message":
                str(e),

            "songs":
                []

        }


# =========================================================
# MOOD RECOMMENDATIONS
# =========================================================

@app.get("/recommendations/{mood_id}")
def get_recommendations(mood_id: int):

    try:

        # Get mood
        mood_response = (
            supabase
            .table("moods")
            .select("*")
            .eq("id", mood_id)
            .execute()
        )

        moods = mood_response.data or []

        if not moods:

            return {

                "status":
                    "error",

                "message":
                    "Mood not found"

            }

        mood = moods[0]

        # Get songs
        songs_data = get_songs_by_mood(
            mood_id
        )

        songs = songs_data.get(
            "songs",
            []
        )

        return {

            "status":
                "success",

            "mood":
                mood,

            "song_count":
                len(songs),

            "songs":
                songs

        }

    except Exception as e:

        return {

            "status":
                "error",

            "message":
                str(e),

            "songs":
                []

        }