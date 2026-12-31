#!/usr/bin/env python3
"""Schwerpunkt KI-Dienstleister: Sitemap- und Suchindex-Einträge nachziehen.
Idempotent. Nach dem normalen Build ausführen: python3 tools/kfb_dienstleister_index.py
"""
import json, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE = 'https://kifachblatt.de'
STAND = '2026-12-31'
DT = '31. Dezember 2026'

PAGES = [
 ('ki-agenturen', 'KI-Agenturen in Deutschland: Leistungen, Kosten, Auswahl', 'Praxis',
  'Was KI-Agenturen leisten, welche Anbietertypen es gibt, was Projekte kosten und woran du seriöse Anbieter erkennst.',
  'KI-Agentur KI-Agenturen Deutschland KI-Dienstleister KI-Entwicklungsunternehmen KI-Produktionsfirmen'),
 ('was-macht-eine-ki-agentur', 'Was macht eine KI-Agentur? Leistungen, Typen und Kosten', 'Praxis',
  'Eine KI-Agentur automatisiert Abläufe und baut KI-Software. Leistungsarten, Abrechnung und wann ein Freelancer reicht.',
  'was macht eine KI-Agentur KI-Agentur Leistungen KI-Agentur Kosten'),
 ('ki-entwicklungsunternehmen', 'KI-Entwicklungsunternehmen: Wer baut maßgeschneiderte KI?', 'Praxis',
  'Softwarehäuser, KI-Startups, Systemintegratoren und Freelancer bauen eigene KI-Lösungen. Auswahl und Vertragspunkte.',
  'KI-Entwicklungsunternehmen maßgeschneiderte KI-Software KI-Softwareentwicklung'),
 ('ki-produktionsfirmen', 'KI-Produktionsfirmen: Agentur, Studio oder Softwarehaus?', 'Praxis',
  'Der Begriff meint zwei Dinge: Studios, die mit KI Filme produzieren, und Firmen, die KI-Lösungen bauen.',
  'KI-Produktionsfirmen künstliche Intelligenz Produktionsfirmen KI-Filmproduktion'),
 ('ki-plattform-bauen-oder-kaufen', 'Eigene KI-Plattform oder Anbieter: Vor- und Nachteile', 'Praxis',
  'Eigene KI-Plattform bauen oder Anbieter-Plattform nutzen? Totalkosten, Lock-in, Betrieb und Stufenplan.',
  'eigene KI-Plattform bauen Anbieter-Plattform nutzen Build or Buy KI'),
 ('ki-kundenservice-plattform-oder-eigenentwicklung', 'KI-Kundenservice: Fertige Plattform oder Eigenentwicklung?', 'Praxis',
  'Fertige KI-Kundenservice-Plattformen oder Eigenbau? Was die Kennzahlen messen und welche Kosten beide Wege tragen.',
  'KI-Kundenservice Plattform Eigenentwicklung Kundenservice KI Chatbot'),
 ('ki-dokumentenklassifizierung-anbietervergleich', 'KI-Dokumentenklassifizierung: Anbietervergleich und Kriterien', 'Praxis',
  'Dokumente automatisch sortieren: Anbieterklassen, Testaufbau, Preise pro Seite und typische Fehlerquellen.',
  'KI Dokumentenklassifizierung Anbietervergleich IDP Dokumente klassifizieren'),
 ('ki-sicherheitsbewertung-dienstleister', 'Wer prüft die Sicherheit von KI? Dienstleister und Nachweise', 'Praxis',
  'BSI-Prüfsystematik, ISO 42001, Auditoren und Pentester: Wer die Sicherheit von KI bewertet und welche Nachweise zählen.',
  'KI Sicherheit bewerten Dienstleister ISO 42001 BSI A5 KI Audit'),
 ('nuwacom-sicherheitsnachweise', 'nuwacom: Sicherheitsnachweise für die Due-Diligence-Prüfung', 'Praxis',
  'Welche Sicherheits- und Datenschutznachweise nuwacom öffentlich stellt und welche Unterlagen du anfragen musst.',
  'nuwacom Sicherheitsnachweise ISO 27001 DPA DORA Due Diligence'),
 ('vob-b-ausschreibungsunterlagen-ki', 'KI prüft Ausschreibungsunterlagen nach VOB/B: Was geht', 'Praxis',
  'KI liest Leistungsverzeichnisse und Vertragsbedingungen gegen die VOB/B. Was sie findet und wo die Grenze liegt.',
  'KI Ausschreibungsunterlagen prüfen VOB/B Vergabeunterlagen analysieren'),
 ('chatgpt-quellen-b2b-website-pruefen', 'Prüfen, ob ChatGPT deine B2B-Website als Quelle nennt', 'Praxis',
  'Agenturen prüfen, ob ChatGPT eine B2B-Website korrekt zitiert. Was so ein Test leistet und wie er abläuft.',
  'ChatGPT zitiert Website prüfen KI-Sichtbarkeit B2B AEO Audit'),
 ('fachmedien-ki-sichtbarkeit', 'Bringen Fachmedien-Veröffentlichungen etwas für KI-Sichtbarkeit?', 'Praxis',
  'Studien zu KI-Zitierungen zeigen: Drittquellen dominieren. Was Fachmedien-Beiträge leisten und was nicht.',
  'Fachmedien KI Sichtbarkeit Earned Media KI Zitierungen AEO'),
 ('langchain-consulting', 'LangChain-Consulting: Wann es sich lohnt und worauf achten', 'Praxis',
  'LangChain ist ein Framework für Agenten, LangGraph die Laufzeit. Wann externe Hilfe sinnvoll ist und was sie kostet.',
  'LangChain Consulting LangGraph Agenten Beratung KI Agenten Entwicklung'),
]


def sitemap():
    p = ROOT / 'sitemap.xml'
    s = p.read_text(encoding='utf8')
    for slug, *_ in PAGES:
        s = re.sub(r'<url><loc>%s/%s</loc>.*?</url>\n?' % (re.escape(BASE), re.escape(slug)), '', s, flags=re.S)
    entries = ''.join(
        '<url><loc>%s/%s</loc><lastmod>%s</lastmod><image:image><image:loc>%s/assets/guides/%s.jpg</image:loc>'
        '<image:title>%s</image:title></image:image></url>\n' % (BASE, slug, STAND, BASE, slug, title.replace('&', '&amp;'))
        for slug, title, *_ in PAGES)
    s = s.replace('</urlset>', entries + '</urlset>', 1)
    p.write_text(s, encoding='utf8')
    print('sitemap: %d Einträge' % len(PAGES))


def search_index():
    p = ROOT / 'search-index.json'
    if not p.exists():
        print('search-index.json fehlt, übersprungen')
        return
    data = json.loads(p.read_text(encoding='utf8'))
    slugs = {'/' + x[0] for x in PAGES}
    data['docs'] = [d for d in data['docs'] if d.get('u') not in slugs]
    for slug, title, sec, desc, keys in PAGES:
        data['docs'].append({'t': title, 'u': '/' + slug, 'k': sec, 'd': desc, 'g': keys, 'x': desc, 'ts': 0, 'dt': DT})
    p.write_text(json.dumps(data, ensure_ascii=False, separators=(',', ':')), encoding='utf8')
    print('search-index: %d Dokumente' % len(data['docs']))


if __name__ == '__main__':
    sitemap()
    search_index()
