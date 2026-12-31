#!/usr/bin/env python3
"""Titelbilder fuer den Strang Recht/Bildung/Arbeit/Sicherheit im Schwerpunkt KI 2027.
Nutzt denselben Generator wie die bestehenden Cover. Braucht Pillow:
    python3 tools/make_trends_2027_covers_rjes.py
"""
from make_trends_2027_covers import cover, GOLD, VIOLET, CORAL, BLUE

COVERS = [
    ('eu-ai-act-2027-fahrplan', 'EU AI Act: der Fahrplan bis Dezember 2027', BLUE),
    ('ki-schule-pruefungen-2027', 'KI in der Schule: Rahmen da, Abiturregeln fehlen', GOLD),
    ('ki-sicherheit-2027', 'KI-Sicherheit: Agenten, Injection, neue Pflichten', CORAL),
    ('ki-betriebsrat-2027', 'KI und Betriebsrat: was 2027 verhandelt wird', VIOLET),
    ('ki-ausbildung-2027', 'KI in der Ausbildung: Rekordtief und neue Aufgaben', GOLD),
    ('ki-datenschutz-2027', 'KI und Datenschutz: was die Aufsicht verlangt', BLUE),
]

if __name__ == '__main__':
    for slug, headline, accent in COVERS:
        cover(slug, headline, accent)
