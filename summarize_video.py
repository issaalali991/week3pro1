#!/usr/bin/env python3
"""
Skript zum Herunterladen und Zusammenfassen von YouTube-Video-Transkriptionen
"""
import subprocess
import sys
import os
import json
import re

def extract_transcript(video_url):
    """Extrahiert die Transkription eines YouTube-Videos"""
    yt_dlp_path = "/home/ubuntu/.local/bin/yt-dlp"
    
    # Versuche, Transkription herunterzuladen
    output_file = "/workspace/video_transcript.vtt"
    
    # Versuche verschiedene Methoden
    methods = [
        # Methode 1: Auto-Subtitles
        [
            yt_dlp_path,
            "--write-auto-sub",
            "--sub-lang", "en,ar,de",
            "--skip-download",
            "--sub-format", "vtt",
            video_url,
            "-o", "/workspace/video_transcript"
        ],
        # Methode 2: Manuelle Subtitles
        [
            yt_dlp_path,
            "--write-sub",
            "--sub-lang", "en,ar,de",
            "--skip-download",
            "--sub-format", "vtt",
            video_url,
            "-o", "/workspace/video_transcript"
        ],
        # Methode 3: Nur Video-Info
        [
            yt_dlp_path,
            "--dump-json",
            video_url
        ]
    ]
    
    for i, method in enumerate(methods):
        try:
            print(f"Versuche Methode {i+1}...")
            result = subprocess.run(
                method,
                capture_output=True,
                text=True,
                timeout=60
            )
            
            if result.returncode == 0:
                if i == 2:  # JSON-Methode
                    data = json.loads(result.stdout)
                    return {
                        'title': data.get('title', 'Unbekannt'),
                        'description': data.get('description', 'Keine Beschreibung'),
                        'duration': data.get('duration', 0),
                        'transcript': None
                    }
                else:
                    # Suche nach VTT-Dateien
                    for ext in ['.vtt', '.en.vtt', '.ar.vtt', '.de.vtt']:
                        vtt_file = f"/workspace/video_transcript{ext}"
                        if os.path.exists(vtt_file):
                            with open(vtt_file, 'r', encoding='utf-8') as f:
                                return {
                                    'transcript': f.read(),
                                    'file': vtt_file
                                }
        except subprocess.TimeoutExpired:
            print(f"Methode {i+1} hat zu lange gedauert")
            continue
        except Exception as e:
            print(f"Fehler bei Methode {i+1}: {e}")
            continue
    
    return None

def parse_vtt(vtt_content):
    """Parst VTT-Format und extrahiert Text"""
    # Entferne VTT-Header und Timestamps
    lines = vtt_content.split('\n')
    text_lines = []
    
    for line in lines:
        line = line.strip()
        # Überspringe leere Zeilen, Timestamps und WebVTT-Header
        if not line or line.startswith('WEBVTT') or '-->' in line or line.startswith('NOTE'):
            continue
        # Entferne HTML-Tags
        line = re.sub(r'<[^>]+>', '', line)
        if line:
            text_lines.append(line)
    
    return ' '.join(text_lines)

def summarize_text(text):
    """Erstellt eine Zusammenfassung des Textes"""
    if not text:
        return "Keine Transkription verfügbar."
    
    # Einfache Zusammenfassung: Teile in Absätze und extrahiere Hauptpunkte
    sentences = re.split(r'[.!?]+', text)
    sentences = [s.strip() for s in sentences if len(s.strip()) > 20]
    
    # Nimm die wichtigsten Sätze (erste, mittlere, letzte)
    if len(sentences) > 0:
        summary_points = []
        if len(sentences) >= 3:
            summary_points.append(sentences[0])
            summary_points.append(sentences[len(sentences)//2])
            summary_points.append(sentences[-1])
        else:
            summary_points = sentences[:3]
        
        return "\n".join(f"- {point}" for point in summary_points)
    
    return text[:500] + "..." if len(text) > 500 else text

def main():
    video_url = "https://www.youtube.com/watch?v=mRkJTXDromw&list=LL&index=5&t=24s"
    
    print("Lade Video-Informationen herunter...")
    result = extract_transcript(video_url)
    
    if result is None:
        print("\n❌ Fehler: Konnte das Video nicht verarbeiten.")
        print("\nMögliche Lösungen:")
        print("1. YouTube erfordert möglicherweise Cookies für die Authentifizierung")
        print("2. Das Video hat möglicherweise keine Untertitel")
        print("3. Versuchen Sie, Cookies mit --cookies-from-browser zu verwenden")
        return
    
    print("\n" + "="*60)
    print("VIDEO-ZUSAMMENFASSUNG")
    print("="*60)
    
    if 'title' in result:
        print(f"\n📹 Titel: {result['title']}")
        if result.get('duration'):
            minutes = result['duration'] // 60
            seconds = result['duration'] % 60
            print(f"⏱️  Dauer: {minutes}:{seconds:02d}")
        if result.get('description'):
            print(f"\n📝 Beschreibung:\n{result['description'][:500]}...")
    
    if 'transcript' in result and result['transcript']:
        transcript_text = parse_vtt(result['transcript'])
        print(f"\n📄 Transkription ({len(transcript_text)} Zeichen):")
        print("-" * 60)
        
        summary = summarize_text(transcript_text)
        print("\n💡 Zusammenfassung der Hauptideen:")
        print("-" * 60)
        print(summary)
        
        # Speichere auch die vollständige Transkription
        with open('/workspace/full_transcript.txt', 'w', encoding='utf-8') as f:
            f.write(transcript_text)
        print(f"\n✅ Vollständige Transkription gespeichert in: /workspace/full_transcript.txt")
    else:
        print("\n⚠️  Keine Transkription verfügbar für dieses Video.")

if __name__ == "__main__":
    main()
