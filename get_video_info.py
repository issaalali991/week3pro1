#!/usr/bin/env python3
"""
Alternative Methode: Extrahiert Video-Informationen über yt-dlp
"""
import subprocess
import json
import sys
import os

def get_video_info(video_url):
    """Extrahiert Video-Informationen mit yt-dlp"""
    yt_dlp_path = "/home/ubuntu/.local/bin/yt-dlp"
    
    try:
        # Hole JSON-Informationen
        result = subprocess.run(
            [yt_dlp_path, "--dump-json", "--no-warnings", video_url],
            capture_output=True,
            text=True,
            timeout=30
        )
        
        if result.returncode == 0:
            data = json.loads(result.stdout)
            return {
                'title': data.get('title', 'Unbekannt'),
                'description': data.get('description', ''),
                'duration': data.get('duration', 0),
                'uploader': data.get('uploader', 'Unbekannt'),
                'view_count': data.get('view_count', 0),
                'categories': data.get('categories', []),
                'tags': data.get('tags', [])
            }
    except subprocess.TimeoutExpired:
        return None
    except json.JSONDecodeError:
        return None
    except Exception as e:
        print(f"Fehler: {e}")
        return None
    
    return None

def summarize_from_description(description):
    """Erstellt eine Zusammenfassung aus der Beschreibung"""
    if not description or len(description.strip()) < 50:
        return ["Keine ausreichende Beschreibung verfügbar."]
    
    # Teile in Absätze
    paragraphs = [p.strip() for p in description.split('\n') if len(p.strip()) > 30]
    
    if len(paragraphs) == 0:
        # Falls keine Absätze, teile in Sätze
        import re
        sentences = re.split(r'[.!?]+', description)
        paragraphs = [s.strip() for s in sentences if len(s.strip()) > 30]
    
    # Nimm die wichtigsten Absätze (erste 3-5)
    return paragraphs[:5]

def main():
    video_url = "https://www.youtube.com/watch?v=mRkJTXDromw&list=LL&index=5&t=24s"
    
    print("="*70)
    print("YOUTUBE-VIDEO INFORMATIONEN")
    print("="*70)
    print(f"\n🔗 URL: {video_url}\n")
    
    print("Lade Video-Informationen herunter...")
    info = get_video_info(video_url)
    
    if not info:
        print("\n❌ Fehler: Konnte Video-Informationen nicht abrufen.")
        print("YouTube blockiert möglicherweise Anfragen von dieser IP.")
        return
    
    print("✅ Video-Informationen erfolgreich abgerufen!\n")
    
    # Zeige Informationen
    print("-"*70)
    print("📹 VIDEO-DETAILS")
    print("-"*70)
    print(f"Titel: {info['title']}")
    print(f"Kanal: {info['uploader']}")
    
    if info['duration']:
        minutes = info['duration'] // 60
        seconds = info['duration'] % 60
        print(f"Dauer: {minutes}:{seconds:02d}")
    
    if info['view_count']:
        print(f"Aufrufe: {info['view_count']:,}")
    
    if info['categories']:
        print(f"Kategorien: {', '.join(info['categories'])}")
    
    if info['tags']:
        print(f"Tags: {', '.join(info['tags'][:10])}")
    
    # Beschreibung und Zusammenfassung
    if info['description']:
        print("\n" + "-"*70)
        print("📝 VOLLSTÄNDIGE BESCHREIBUNG")
        print("-"*70)
        print(info['description'])
        
        summary = summarize_from_description(info['description'])
        
        print("\n" + "-"*70)
        print("💡 ZUSAMMENFASSUNG DER HAUPTIDEEN")
        print("-"*70)
        for i, point in enumerate(summary, 1):
            print(f"\n{i}. {point}")
    else:
        print("\n⚠️  Keine Beschreibung verfügbar.")
    
    # Speichere Ergebnisse
    with open('/workspace/video_info_summary.txt', 'w', encoding='utf-8') as f:
        f.write("="*70 + "\n")
        f.write("YOUTUBE-VIDEO INFORMATIONEN\n")
        f.write("="*70 + "\n\n")
        f.write(f"URL: {video_url}\n")
        f.write(f"Titel: {info['title']}\n")
        f.write(f"Kanal: {info['uploader']}\n")
        if info['duration']:
            minutes = info['duration'] // 60
            seconds = info['duration'] % 60
            f.write(f"Dauer: {minutes}:{seconds:02d}\n")
        if info['view_count']:
            f.write(f"Aufrufe: {info['view_count']:,}\n")
        f.write("\n" + "-"*70 + "\n")
        f.write("BESCHREIBUNG\n")
        f.write("-"*70 + "\n")
        f.write(info['description'] + "\n\n")
        if summary:
            f.write("-"*70 + "\n")
            f.write("ZUSAMMENFASSUNG DER HAUPTIDEEN\n")
            f.write("-"*70 + "\n")
            for i, point in enumerate(summary, 1):
                f.write(f"\n{i}. {point}\n")
    
    print(f"\n✅ Ergebnisse gespeichert in: /workspace/video_info_summary.txt")

if __name__ == "__main__":
    main()
