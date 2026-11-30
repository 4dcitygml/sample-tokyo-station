<!--
Copyright (c) 2026 4dcitygml
PR-Vorlage für Gebäudedaten in diesem Stadt-Repository.
Pull Requests öffnen die Personen der Stadt. Der Vorschlag eines
Beitragenden kommt als Issue an, und die Annahme veröffentlicht ihn mit einem
eigenen Text; diese Vorlage ist für einen von Hand geöffneten PR (eigene
Änderungen der Stadt, Sammelvorschläge). "Zielgebäude / Umfang" und
"Zusammenfassung der Änderungen" sind das Minimum. Administrative PRs
(source-update usw.) müssen alle Pflichtabschnitte ausfüllen. Bildrechte und
die Zustimmung zur Daten-Beitragsrichtlinie werden beim Senden eines
Vorschlags gegeben, nicht hier.
Der vollständige Maschinenvertrag:
https://github.com/4dcitygml/tools/blob/main/docs/exchange-contract.md
-->

## PR-Typ
<!-- Genau einen auswählen. Typen, deren eigene CI noch nicht umgesetzt ist, dürfen nicht als "Ready for review" markiert werden. -->
- [ ] `correction` (alltägliche Korrekturen an Attributen / Geometrie / Position / Texturen)
- [ ] `lifecycle` (Neubau, Teilung, Zusammenlegung)
- [ ] `identity-correction` (Korrektur einer falsch verknüpften ID in der veröffentlichten Historie)
- [ ] `source-update` (Übernahme einer amtlichen Quelle / Jahresedition)
- [ ] `semantic-correction` (nur unterstützte Pilotverfahren; erfordert die dafür freigegebene Tools-Version und Belege)
- [ ] `schema-update` (Ergänzung editionsspezifischer Artefakte und Validierungsprofile)
- [ ] `carry-forward` (Neubasierung der Repository-Änderungen auf eine neue offizielle Edition)
- [ ] `schema-migration` (registry-gesteuerte Neuserialisierung in eine neue Edition, wenn das Repository die Masterkopie ist)
- [ ] `layout` (semantikerhaltende Mesh-Unterteilung)
- [ ] `texture-gc`
- [ ] `revert`
- [ ] nur Dokumentation / Konfiguration (Code wird hier nicht angenommen — Werkzeuge bitte in `4dcitygml/tools` vorschlagen)

## Zielgebäude / Umfang
<!-- Die stabile Gebäude-ID (wie `building_id` in 4dcitygml.json sie festlegt) jedes betroffenen Gebäudes. Sammelvorschläge (mit Herkunftsmanifest): eine ID pro Commit. Administrative PRs: Mesh oder Manifest angeben. -->
-

## Zusammenfassung der Änderungen <!--sec:reason-->
<!-- Pflichtfeld — die CI stuft den PR als "Begründung fehlt" ein, wenn dieser Abschnitt leer bleibt. Was wurde geändert und warum (Positionskorrektur / Höhenkorrektur / Texturersatz usw.), plus Beleg (amtliche Quelle, eigenes Foto vor Ort, ...), in 1-2 Zeilen. -->


## Verwandte Issues
<!-- Fixes, wenn der PR das Issue schließt; Refs, wenn nur verwandt. "None", falls keines. -->


## Ergänzende Hinweise (optional)
<!-- Belegdokumente, Quellen der korrekten Werte, Punkte, auf die die Personen der Stadt achten sollen. -->
