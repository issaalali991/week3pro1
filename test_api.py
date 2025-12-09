from youtube_transcript_api import YouTubeTranscriptApi

video_id = "mRkJTXDromw"
api = YouTubeTranscriptApi()
try:
    transcript_list = api.list(video_id)
    print("Verfügbare Transkriptionen:")
    for transcript in transcript_list:
        print(f"  - {transcript.language_code} ({'auto' if transcript.is_generated else 'manual'})")
    
    # Versuche die erste verfügbare zu holen
    transcript = transcript_list.find_transcript(['en', 'ar', 'de'])
    data = transcript.fetch()
    print(f"\nErfolgreich! Sprache: {transcript.language_code}")
    print(f"Anzahl Einträge: {len(data)}")
    print(f"Erster Eintrag: {data[0]}")
except Exception as e:
    print(f"Fehler: {type(e).__name__}: {e}")
