#!/usr/bin/env python3
"""
Skript zum Herunterladen und Zusammenfassen von YouTube-Video-Transkriptionen
Verwendet youtube-transcript-api als Alternative
"""
from youtube_transcript_api import YouTubeTranscriptApi
import re

def get_video_id(url):
    """Extrahiert die Video-ID aus der YouTube-URL"""
    # Verschiedene URL-Formate unterstützen
    patterns = [
        r'(?:v=|\/)([0-9A-Za-z_-]{11}).*',
        r'(?:embed\/)([0-9A-Za-z_-]{11})',
        r'(?:v\/)([0-9A-Za-z_-]{11})',
    ]
    
    for pattern in patterns:
        match = re.search(pattern, url)
        if match:
            return match.group(1)
    return None

def get_transcript(video_id):
    """Holt die Transkription für ein Video"""
    # Liste der zu versuchenden Sprachen
    languages = ['en', 'ar', 'de', 'fr', 'es']
    
    # Versuche verschiedene Sprachen
    for lang in languages:
        try:
            transcript_data = YouTubeTranscriptApi.get_transcript(video_id, languages=[lang])
            return transcript_data, lang
        except:
            continue
    
    # Versuche ohne Sprachangabe (nimmt Standard)
    try:
        transcript_data = YouTubeTranscriptApi.get_transcript(video_id)
        return transcript_data, 'auto'
    except Exception as e:
        print(f"Fehler beim Abrufen der Transkription: {e}")
        return None, None

def format_transcript(transcript_data):
    """Formatiert die Transkription zu lesbarem Text"""
    if not transcript_data:
        return ""
    
    text_parts = []
    for entry in transcript_data:
        text_parts.append(entry['text'])
    
    return ' '.join(text_parts)

def summarize_text(text):
    """Erstellt eine Zusammenfassung der Hauptideen"""
    if not text or len(text.strip()) < 50:
        return "Transkription zu kurz für eine Zusammenfassung."
    
    # Teile in Sätze
    sentences = re.split(r'[.!?]+', text)
    sentences = [s.strip() for s in sentences if len(s.strip()) > 15]
    
    if len(sentences) == 0:
        return text[:500] + "..." if len(text) > 500 else text
    
    # Extrahiere Hauptpunkte
    summary_points = []
    
    # Erster Punkt (Einführung)
    if len(sentences) > 0:
        summary_points.append(sentences[0])
    
    # Mittlere Punkte (Hauptinhalt)
    if len(sentences) > 4:
        # Nimm 2-3 Punkte aus der Mitte
        mid_start = len(sentences) // 3
        mid_end = 2 * len(sentences) // 3
        for i in range(mid_start, min(mid_start + 2, mid_end)):
            if i < len(sentences):
                summary_points.append(sentences[i])
    elif len(sentences) > 1:
        # Wenn weniger Sätze, nimm den mittleren
        summary_points.append(sentences[len(sentences) // 2])
    
    # Letzter Punkt (Fazit)
    if len(sentences) > 1:
        summary_points.append(sentences[-1])
    
    # Entferne Duplikate
    unique_points = []
    seen = set()
    for point in summary_points:
        point_lower = point.lower()[:50]  # Erste 50 Zeichen für Vergleich
        if point_lower not in seen:
            seen.add(point_lower)
            unique_points.append(point)
    
    return unique_points

def main():
    video_url = "https://www.youtube.com/watch?v=mRkJTXDromw&list=LL&index=5&t=24s"
    
    print("="*70)
    print("YOUTUBE-VIDEO ZUSAMMENFASSUNG")
    print("="*70)
    
    # Extrahiere Video-ID
    video_id = get_video_id(video_url)
    if not video_id:
        print(f"\n❌ Fehler: Konnte Video-ID nicht aus URL extrahieren: {video_url}")
        return
    
    print(f"\n📹 Video-ID: {video_id}")
    print(f"🔗 URL: {video_url}\n")
    
    # Hole Transkription
    print("Lade Transkription herunter...")
    transcript_data, language = get_transcript(video_id)
    
    if not transcript_data:
        print("\n❌ Fehler: Konnte keine Transkription für dieses Video finden.")
        print("\nMögliche Gründe:")
        print("- Das Video hat keine Untertitel/Transkription")
        print("- Die Untertitel sind nicht öffentlich verfügbar")
        print("- Das Video ist möglicherweise nicht verfügbar")
        return
    
    print(f"✅ Transkription gefunden (Sprache: {language})\n")
    
    # Formatiere Transkription
    full_text = format_transcript(transcript_data)
    
    # Erstelle Zusammenfassung
    summary_points = summarize_text(full_text)
    
    # Ausgabe
    print("-"*70)
    print("📝 VOLLSTÄNDIGE TRANSKRIPTION")
    print("-"*70)
    print(full_text)
    print()
    
    print("-"*70)
    print("💡 ZUSAMMENFASSUNG DER HAUPTIDEEN")
    print("-"*70)
    for i, point in enumerate(summary_points, 1):
        print(f"\n{i}. {point}")
    
    # Speichere Ergebnisse
    with open('/workspace/video_summary.txt', 'w', encoding='utf-8') as f:
        f.write("="*70 + "\n")
        f.write("YOUTUBE-VIDEO ZUSAMMENFASSUNG\n")
        f.write("="*70 + "\n\n")
        f.write(f"Video-ID: {video_id}\n")
        f.write(f"URL: {video_url}\n")
        f.write(f"Sprache: {language}\n\n")
        f.write("-"*70 + "\n")
        f.write("VOLLSTÄNDIGE TRANSKRIPTION\n")
        f.write("-"*70 + "\n")
        f.write(full_text + "\n\n")
        f.write("-"*70 + "\n")
        f.write("ZUSAMMENFASSUNG DER HAUPTIDEEN\n")
        f.write("-"*70 + "\n")
        for i, point in enumerate(summary_points, 1):
            f.write(f"\n{i}. {point}\n")
    
    print(f"\n✅ Ergebnisse gespeichert in: /workspace/video_summary.txt")
    print(f"📊 Statistiken:")
    print(f"   - Anzahl Zeichen: {len(full_text)}")
    print(f"   - Anzahl Hauptpunkte: {len(summary_points)}")

if __name__ == "__main__":
    main()
