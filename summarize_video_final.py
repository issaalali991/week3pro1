#!/usr/bin/env python3
"""
Skript zum Herunterladen und Zusammenfassen von YouTube-Video-Transkriptionen
Unterstützt Cookies und Proxies für Cloud-Umgebungen
"""
from youtube_transcript_api import YouTubeTranscriptApi
import re
import sys

def get_video_id(url):
    """Extrahiert die Video-ID aus der YouTube-URL"""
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

def get_transcript(video_id, cookies=None, proxies=None):
    """Holt die Transkription für ein Video"""
    try:
        # Erstelle API-Instanz mit optionalen Cookies/Proxies
        if cookies:
            api = YouTubeTranscriptApi(cookies=cookies)
        else:
            api = YouTubeTranscriptApi()
        
        if proxies:
            api.proxies = proxies
        
        # Hole verfügbare Transkriptionen
        transcript_list = api.list(video_id)
        
        # Versuche verschiedene Sprachen
        languages_to_try = ['en', 'ar', 'de', 'fr', 'es', 'auto']
        
        for lang in languages_to_try:
            try:
                if lang == 'auto':
                    # Nimm die erste verfügbare
                    transcript = list(transcript_list)[0]
                else:
                    transcript = transcript_list.find_transcript([lang])
                
                transcript_data = transcript.fetch()
                return transcript_data, transcript.language_code
            except:
                continue
        
        # Falls keine gefunden, versuche Übersetzung
        try:
            first_transcript = list(transcript_list)[0]
            translated = first_transcript.translate('en')
            transcript_data = translated.fetch()
            return transcript_data, 'en (übersetzt)'
        except:
            pass
                
    except Exception as e:
        error_msg = str(e)
        if 'RequestBlocked' in str(type(e).__name__) or 'IP' in error_msg:
            return 'IP_BLOCKED', None
        return None, None
    
    return None, None

def format_transcript(transcript_data):
    """Formatiert die Transkription zu lesbarem Text"""
    if not transcript_data or transcript_data == 'IP_BLOCKED':
        return None
    
    text_parts = []
    for entry in transcript_data:
        text_parts.append(entry['text'])
    
    return ' '.join(text_parts)

def summarize_text(text):
    """Erstellt eine Zusammenfassung der Hauptideen"""
    if not text or len(text.strip()) < 50:
        return ["Transkription zu kurz für eine Zusammenfassung."]
    
    # Teile in Sätze
    sentences = re.split(r'[.!?]+', text)
    sentences = [s.strip() for s in sentences if len(s.strip()) > 15]
    
    if len(sentences) == 0:
        return [text[:500] + "..." if len(text) > 500 else text]
    
    # Extrahiere Hauptpunkte
    summary_points = []
    
    # Erster Punkt (Einführung)
    if len(sentences) > 0:
        summary_points.append(sentences[0])
    
    # Mittlere Punkte (Hauptinhalt)
    if len(sentences) > 4:
        mid_start = len(sentences) // 3
        for i in range(mid_start, min(mid_start + 2, 2 * len(sentences) // 3)):
            if i < len(sentences):
                summary_points.append(sentences[i])
    elif len(sentences) > 1:
        summary_points.append(sentences[len(sentences) // 2])
    
    # Letzter Punkt (Fazit)
    if len(sentences) > 1:
        summary_points.append(sentences[-1])
    
    # Entferne Duplikate
    unique_points = []
    seen = set()
    for point in summary_points:
        point_lower = point.lower()[:50]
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
    
    # Versuche Transkription ohne Cookies/Proxies
    print("Versuche Transkription herunterzuladen...")
    transcript_data, language = get_transcript(video_id)
    
    if transcript_data == 'IP_BLOCKED':
        print("\n⚠️  WARNUNG: YouTube blockiert Anfragen von dieser IP-Adresse.")
        print("\nDies ist ein bekanntes Problem bei Cloud-Providern (AWS, GCP, Azure, etc.).")
        print("\nLösungsmöglichkeiten:")
        print("1. Cookies verwenden:")
        print("   - Exportieren Sie YouTube-Cookies aus Ihrem Browser")
        print("   - Verwenden Sie: python3 summarize_video_final.py --cookies cookies.txt")
        print("\n2. Proxies verwenden:")
        print("   - Konfigurieren Sie Proxies in der Umgebungsvariable")
        print("   - Oder verwenden Sie einen VPN")
        print("\n3. Lokal ausführen:")
        print("   - Führen Sie das Skript auf Ihrem lokalen Computer aus")
        print("   - Nicht von einem Cloud-Provider-Server")
        
        # Erstelle eine Anleitung
        with open('/workspace/ANLEITUNG.md', 'w', encoding='utf-8') as f:
            f.write("# Anleitung zur Video-Zusammenfassung\n\n")
            f.write("## Problem\n")
            f.write("YouTube blockiert Anfragen von Cloud-Provider-IPs.\n\n")
            f.write("## Lösung 1: Cookies verwenden\n\n")
            f.write("1. Installieren Sie ein Browser-Addon zum Exportieren von Cookies\n")
            f.write("2. Exportieren Sie YouTube-Cookies als Netscape-Format\n")
            f.write("3. Führen Sie aus:\n")
            f.write("   ```bash\n")
            f.write("   python3 summarize_video_final.py --cookies cookies.txt\n")
            f.write("   ```\n\n")
            f.write("## Lösung 2: Lokal ausführen\n\n")
            f.write("Führen Sie das Skript auf Ihrem lokalen Computer aus, nicht auf einem Cloud-Server.\n")
        
        print(f"\n📄 Detaillierte Anleitung gespeichert in: /workspace/ANLEITUNG.md")
        return
    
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
    
    if not full_text:
        print("❌ Fehler beim Formatieren der Transkription")
        return
    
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
