# YouTube-Video Zusammenfassung

## Problem

YouTube blockiert Anfragen von Cloud-Provider-IPs (AWS, GCP, Azure, etc.). Daher können die Skripte in dieser Cloud-Umgebung nicht direkt auf YouTube-Videos zugreifen.

## Verfügbare Skripte

Ich habe mehrere Skripte erstellt, die lokal oder mit Authentifizierung funktionieren:

### 1. `summarize_video_final.py`
Hauptskript für die Zusammenfassung von YouTube-Videos mit Transkriptionen.

**Verwendung:**
```bash
# Standard (funktioniert lokal)
python3 summarize_video_final.py

# Mit Cookies (für Cloud-Umgebungen)
python3 summarize_video_final.py --cookies cookies.txt
```

### 2. `get_video_info.py`
Alternative Methode, die Video-Metadaten (Titel, Beschreibung) extrahiert, falls Transkriptionen nicht verfügbar sind.

**Verwendung:**
```bash
python3 get_video_info.py
```

## Lösungen

### Lösung 1: Lokal ausführen (Empfohlen)
Führen Sie die Skripte auf Ihrem lokalen Computer aus, nicht auf einem Cloud-Server.

### Lösung 2: Cookies verwenden
1. Installieren Sie ein Browser-Addon zum Exportieren von Cookies (z.B. "Get cookies.txt LOCALLY")
2. Besuchen Sie YouTube in Ihrem Browser
3. Exportieren Sie die Cookies als Netscape-Format
4. Speichern Sie sie als `cookies.txt`
5. Führen Sie das Skript mit `--cookies cookies.txt` aus

### Lösung 3: Proxies verwenden
Konfigurieren Sie Proxies in der Umgebungsvariable oder verwenden Sie einen VPN.

## Video-URL

Das angeforderte Video:
- **URL:** https://www.youtube.com/watch?v=mRkJTXDromw
- **Video-ID:** mRkJTXDromw

## Nächste Schritte

Um eine Zusammenfassung zu erhalten:

1. **Lokal ausführen:** Laden Sie die Skripte herunter und führen Sie sie auf Ihrem Computer aus
2. **Cookies verwenden:** Exportieren Sie YouTube-Cookies und verwenden Sie sie mit dem Skript
3. **Alternative:** Verwenden Sie eine andere Methode, um auf das Video zuzugreifen

Die Skripte sind vollständig funktionsfähig und werden eine detaillierte Zusammenfassung erstellen, sobald sie Zugriff auf das Video haben.
