import { useEffect, useState } from "react";
import "./App.css";

const API_URL = "http://127.0.0.1:8000";

function App() {
  const [moods, setMoods] = useState([]);
  const [selectedMood, setSelectedMood] = useState(null);
  const [songs, setSongs] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  // Load moods
  useEffect(() => {
    loadMoods();
  }, []);

  async function loadMoods() {
    try {
      setError("");

      const response = await fetch(`${API_URL}/moods`);

      if (!response.ok) {
        throw new Error(`HTTP ${response.status}`);
      }

      const data = await response.json();

      setMoods(data.moods || []);

    } catch (err) {
      console.error(err);
      setError("Unable to load moods");
    }
  }

  // Load songs for selected mood
  async function selectMood(mood) {
    setSelectedMood(mood);
    setLoading(true);
    setSongs([]);
    setError("");

    try {
      const response = await fetch(
        `${API_URL}/recommendations/${mood.id}`
      );

      if (!response.ok) {
        throw new Error(`HTTP ${response.status}`);
      }

      const data = await response.json();

      setSongs(data.songs || []);

    } catch (err) {
      console.error(err);
      setError("Unable to load songs");
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="app">

      {/* HEADER */}
      <header className="header">
        <h1>🎵 Mood Music</h1>

        <p>
          Choose your mood and discover music
        </p>
      </header>

      <main className="container">

        {/* MOODS */}
        <section className="mood-section">

          <h2>How are you feeling?</h2>

          {error && (
            <div className="error">
              ❌ {error}
            </div>
          )}

          <div className="mood-container">

            {moods.map((mood) => (

              <button
                key={mood.id}
                className={
                  selectedMood?.id === mood.id
                    ? "mood-button selected"
                    : "mood-button"
                }
                onClick={() => selectMood(mood)}
              >
                {mood.name}
              </button>

            ))}

          </div>

        </section>

        {/* SONGS */}
        <section className="songs-section">

          <h2>Recommended Songs</h2>

          {!selectedMood && (
            <div className="welcome-box">
              🎧 Select a mood to discover songs
            </div>
          )}

          {loading && (
            <div className="loading">
              🎵 Loading recommended songs...
            </div>
          )}

          {selectedMood && !loading && songs.length === 0 && (
            <div className="welcome-box">
              😔 No songs found for this mood
            </div>
          )}

          {selectedMood && !loading && songs.length > 0 && (

            <>

              <div className="mood-title">

                <div>
                  <h2>
                    🎵 {selectedMood.name} Music
                  </h2>

                  <p>
                    {selectedMood.description ||
                      "Recommended songs for your mood"}
                  </p>
                </div>

                <span>
                  {songs.length} songs found
                </span>

              </div>

              <div className="songs-grid">

                {songs.map((song, index) => (

                  <div
                    className="song-card"
                    key={song.id}
                  >

                    <div className="song-number">
                      {index + 1}
                    </div>

                    <div className="song-icon">
                      🎵
                    </div>

                    <div className="song-info">

                      <h3>
                        {song.title}
                      </h3>

                      <p>
                        Available on Spotify
                      </p>

                      <small>
                        Mood Music
                      </small>

                    </div>

                    {song.spotify_url && (

                      <a
                        href={song.spotify_url}
                        target="_blank"
                        rel="noopener noreferrer"
                        className="spotify-button"
                      >
                        ▶ Open Spotify
                      </a>

                    )}

                  </div>

                ))}

              </div>

            </>

          )}

        </section>

      </main>

    </div>
  );
}

export default App;