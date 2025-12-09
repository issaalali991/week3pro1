# Anleitung zur Video-Zusammenfassung

## Problem
YouTube blockiert Anfragen von Cloud-Provider-IPs.

## Lösung 1: Cookies verwenden

1. Installieren Sie ein Browser-Addon zum Exportieren von Cookies
2. Exportieren Sie YouTube-Cookies als Netscape-Format
3. Führen Sie aus:
   ```bash
   python3 summarize_video_final.py --cookies cookies.txt
   ```

## Lösung 2: Lokal ausführen

Führen Sie das Skript auf Ihrem lokalen Computer aus, nicht auf einem Cloud-Server.
