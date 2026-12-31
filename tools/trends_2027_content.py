# -*- coding: utf-8 -*-
"""Inhalte fuer den Schwerpunkt KI 2027 (tools/kfb_trends_2027.py rendert daraus HTML).
Jede Seite: slug, title, kicker, section, dek, keywords, minutes, hero_alt, hero_caption,
answer (HTML), tldr (Liste), sections (id, h2, html), faq, sources, related, card_*.
Zitate im Text als <sup class="cr"><a href="#q1">[1]</a></sup>.
"""

C = '<sup class="cr"><a href="#q%d">[%d]</a></sup>'
def c(*n):
    return ''.join(C % (i, i) for i in n)

PAGES = []

PAGES.append({
 'slug': 'ki-investitionen-2027',
 'title': 'KI-Investitionen 2027: 40,3 Milliarden und was die Zahl misst',
 'kicker': 'Markt · KI 2027',
 'section': 'Markt',
 'dek': 'Der deutsche KI-Markt wächst 2027 um 40 Prozent auf 40,3 Milliarden Euro. Woher die Zahl kommt, was sie nicht sagt und was Einkäufer daraus ableiten.',
 'keywords': 'KI-Investitionen 2027, KI-Markt Deutschland 2027, KI Ausgaben 2027, IDC KI Spending, Bitkom KI Markt',
 'minutes': 8,
 'hero_alt': 'Symbolbild: gestapelte Balken wachsen nach rechts, der letzte Balken ist gestrichelt.',
 'hero_caption': 'Eigene Grafik (Redaktion). Prognose und Messung liegen bei KI-Ausgaben nah beieinander.',
 'answer': '<p>Für 2027 erwartet Bitkom auf Basis von IDC-Daten KI-Ausgaben von 40,3 Milliarden Euro in Deutschland, 40 Prozent mehr als 2026 ' + c(1, 2) + '. Die Zahl umfasst Software, Dienstleistungen und Hardware, die für KI gekauft werden. Sie sagt nichts darüber, ob die Ausgaben etwas bewirken: 57 Prozent der Unternehmen nutzen KI, aber nur drei Prozent schöpfen das Potenzial nach eigener Einschätzung stark aus ' + c(2) + '.</p>',
 'tldr': [
  '2026: 28,7 Milliarden Euro, plus 48 Prozent. 2027: 40,3 Milliarden Euro, plus 40 Prozent ' + c(1) + '.',
  'Generative KI macht 2026 mit 11,5 Milliarden Euro rund 40 Prozent der Ausgaben aus, 2025 waren es 5,7 Milliarden ' + c(1) + '.',
  'Software ist der größte Block: 16,0 Milliarden Euro, Dienstleistungen 6,8, Hardware 5,8 Milliarden ' + c(1) + '.',
  '85 Prozent der Unternehmen halten Deutschland für zu stark abhängig von US-Cloud-Anbietern, ein Jahr zuvor waren es 78 Prozent ' + c(2) + '.',
 ],
 'sections': [
  {'id': 'zahl', 'h2': 'Woher die 40,3 Milliarden kommen', 'html':
   '<p>Die Prognose stammt nicht aus einer Mitgliederbefragung, sondern aus dem IDC Worldwide AI and Generative AI Spending Guide, Ausgabe August 2026. Bitkom veröffentlicht daraus die Deutschland-Zahlen. Für 2026 nennt die Quelle 28,7 Milliarden Euro, ein Plus von 48 Prozent gegenüber 19,4 Milliarden im Vorjahr. Für 2027 dann 40,3 Milliarden ' + c(1, 2) + '.</p>'
   '<p>Ein Spending Guide zählt, was Unternehmen, öffentliche Stellen und andere Organisationen für KI ausgeben. Er zählt nicht, was diese Ausgaben an Wert schaffen, und er zählt auch keine eingesparten Kosten. Wer die Zahl in einer Präsentation verwendet, sollte sie deshalb als Marktgröße beschriften und nicht als Nutzenversprechen.</p>'},
  {'id': 'zusammensetzung', 'h2': 'Wie sich die Ausgaben aufteilen', 'html':
   '<div class="table-scroll"><table class="data"><caption>KI-Ausgaben in Deutschland 2026 nach Segment (Bitkom/IDC)</caption>'
   '<thead><tr><th scope="col">Segment</th><th scope="col">2026</th><th scope="col">Veränderung</th><th scope="col">Antrieb</th></tr></thead><tbody>'
   '<tr><td class="nw">KI-Software</td><td>16,0 Mrd. €</td><td>+65 %</td><td>Lizenzen, Copiloten, eigene Anwendungen</td></tr>'
   '<tr><td class="nw">KI-Dienstleistungen</td><td>6,8 Mrd. €</td><td>+30 %</td><td>Beratung, Integration, Betrieb</td></tr>'
   '<tr><td class="nw">KI-Hardware</td><td>5,8 Mrd. €</td><td>+32 %</td><td>Beschleuniger, Server, Speicher</td></tr>'
   '<tr><td class="nw">davon generative KI</td><td>11,5 Mrd. €</td><td>+102 %</td><td>Chat, Coding, Bild- und Videowerkzeuge</td></tr>'
   '</tbody></table></div>'
   '<p>Software wächst am schnellsten, weil immer mehr Anwendungen KI eingebaut haben, ohne dass der Einkauf sie als KI-Produkt führt. Genau das ist die Falle bei der Interpretation: Ein Teil der 16 Milliarden ist keine neue Ausgabe, sondern eine verschobene. Wo früher eine Textverarbeitungslizenz stand, steht heute ein Abo mit KI-Funktion.</p>'},
  {'id': 'was-sie-nicht-sagt', 'h2': 'Was die Zahl nicht sagt', 'html':
   '<p>Drei Dinge fehlen in jeder Marktzahl. Erstens der Nutzen: Nur drei Prozent der Unternehmen sagen, sie schöpfen das KI-Potenzial eher stark aus, kein Unternehmen sagt, es tue es vollständig ' + c(2) + '. Zweitens die Verteilung: Ein großer Teil der Ausgaben dürfte auf wenige große Häuser entfallen, während kleine Betriebe weiter zögern. Drittens die Abhängigkeit: 71 Prozent der Unternehmen nutzen Cloud-Angebote aus den USA, aber nur acht Prozent bevorzugen sie ' + c(2) + '.</p>'
   '<p>Bitkom-Präsident Ralf Wintergerst formuliert die Erwartung an das Jahr so: 2027 müsse das Jahr werden, in dem aus Pilotprojekten produktive Anwendungen werden ' + c(2) + '. Das ist eine Zielmarke, keine Prognose. Wer sie ernst nimmt, plant 2027 weniger neue Piloten und mehr Ablösung alter.</p>'},
  {'id': 'wohin', 'h2': 'Wo das Geld physisch landet', 'html':
   '<p>Ein wachsender Teil der KI-Ausgaben ist Infrastruktur. Die Investitionen in deutsche Rechenzentren erreichen 2026 nach Bitkom 23,5 Milliarden Euro, ein Plus von 57 Prozent gegenüber 15 Milliarden im Vorjahr. Der Anteil der KI- und HPC-Kapazität an der gesamten IT-Anschlussleistung steigt von 20 Prozent im Jahr 2026 auf erwartete 36 Prozent 2030 und 55 Prozent 2035 ' + c(3) + '.</p>'
   '<p>Für Einkäufer ist das relevant, weil Rechenzeit in Deutschland knapp bleibt. Die Trendprognose für 2030 liegt bei 5.500 Megawatt Anschlussleistung, das politische Ziel bei rund 6.000. Nur 20 Prozent der befragten Branchenvertreter erwarten eine rasche Umsetzung der Rechenzentrumsstrategie ' + c(3) + '. Wer 2027 Kapazität braucht, verhandelt also in einem Markt, in dem Fläche, Netzanschluss und Strom die Engpässe sind, nicht die Server.</p>'},
  {'id': 'einkauf', 'h2': 'Was Einkäufer daraus mitnehmen', 'html':
   '<ul class="check">'
   '<li>Preise für Modelle fallen, Preise für Betrieb steigen. Kalkuliere Rechenzeit, Netzwerk und Personal getrennt von der API-Zeile.</li>'
   '<li>Rechne mit Konsolidierung: Wenn Software KI eingebaut bekommt, verschwinden Einzellizenzen. Prüfe Verträge auf automatische Upgrades und Preisanpassungen.</li>'
   '<li>Verlange Nutzungsnachweise statt Modellnamen. Ein Anbieter, der nur Modellgrößen nennt, hat 2026 nicht geliefert.</li>'
   '<li>Kalkuliere Souveränität ein. 85 Prozent der Unternehmen halten die Abhängigkeit von US-Clouds für zu groß ' + c(2) + ', beschafft wird trotzdem dort. Der Widerspruch kostet 2027 Geld, wenn Ausstiegsszenarien fehlen.</li>'
   '</ul>'},
 ],
 'faq': [
  {'q': 'Wie hoch sind die KI-Investitionen in Deutschland 2027?', 'a': 'Bitkom erwartet auf Basis von IDC-Daten 40,3 Milliarden Euro für KI-Software, Dienstleistungen und Hardware. 2026 waren es 28,7 Milliarden Euro.'},
  {'q': 'Was zählt IDC zu KI-Ausgaben?', 'a': 'Ausgaben für KI-Software, Dienstleistungen und Hardware, einschließlich generativer KI. Nicht enthalten sind indirekte Kosten wie Personal, Schulung oder der Umbau von Prozessen.'},
  {'q': 'Ist der KI-Markt damit ein verlässlicher Indikator für den Nutzen?', 'a': 'Nein. Die Ausgaben beschreiben Nachfrage. Ob sie sich rechnet, zeigt sich an Durchlaufzeiten, Fehlerquoten und Nacharbeitsanteil, nicht an der Marktsumme.'},
 ],
 'sources': [
  {'title': '28,7 Milliarden Euro für KI: Deutscher Markt wächst um 48 Prozent', 'publisher': 'Bitkom e. V.', 'date': '22.09.2026', 'url': 'https://www.bitkom.org/Presse/Presseinformation/Deutscher-KI-Markt-waechst-um-48-Prozent'},
  {'title': 'Bitkom erwartet 2027 sprunghaften Anstieg der KI-Investitionen in Deutschland', 'publisher': 'Reuters über onvista', 'date': '30.12.2026', 'url': 'https://www.onvista.de/news/2026/12-30-bitkom-erwartet-2027-sprunghaften-anstieg-der-ki-investitionen-in-deutschland-0-20-26598233'},
  {'title': 'KI-Boom treibt Rechenzentren in Deutschland – dennoch bauen USA und China Vorsprung aus', 'publisher': 'Bitkom e. V.', 'date': '03.11.2026', 'url': 'https://www.bitkom.org/Presse/Presseinformation/KI-Boom-treibt-Rechenzentren-in-Deutschland'},
  {'title': 'Top Strategic Technology Trends for 2027', 'publisher': 'Gartner', 'date': '20.10.2026', 'url': 'https://www.gartner.com/en/articles/top-technology-trends-2027'},
  {'title': 'KI-Agenten auf dem Vormarsch, aber Datengrundlagen bleiben 2027 oberste Priorität', 'publisher': 'BARC', 'date': '30.11.2026', 'url': 'https://barc.com/de/news/ki-agenten-auf-dem-vormarsch-aber-datengrundlagen-bleiben-2027-oberste-prioritaet-neue-barc-studie/'},
 ],
 'related': ['ki-trends-2027', 'ki-budget-2027', 'ki-rechenzentren-2027', 'ki-souveraenitaet-2027'],
 'card_kind': 'Markt',
 'card_title': 'KI-Investitionen 2027',
 'card_text': '40,3 Milliarden Euro, woher die Zahl kommt und was sie nicht sagt.',
})

PAGES.append({
 'slug': 'ki-agenten-2027',
 'title': 'KI-Agenten 2027: Was produktiv wird und was abgebrochen wird',
 'kicker': 'Agenten · KI 2027',
 'section': 'Agenten',
 'dek': 'Über 40 Prozent der Agenten-Projekte enden bis Ende 2027 laut Gartner. Woran das liegt, welche Anbieter echt sind und welche Prüfliste vor dem Start hilft.',
 'keywords': 'KI-Agenten 2027, Agentic AI 2027, KI-Agenten Unternehmen, Agenten-Projekte scheitern, AI Agent Identity',
 'minutes': 9,
 'hero_alt': 'Symbolbild: mehrere kleine Figuren laufen auf ein Tor zu, eine bleibt davor stehen.',
 'hero_caption': 'Eigene Grafik (Redaktion). Agenten brauchen eine Kontrollinstanz, nicht nur ein Ziel.',
 'answer': '<p>Gartner erwartet, dass mehr als 40 Prozent der Agentic-AI-Projekte bis Ende 2027 abgebrochen werden: wegen steigender Kosten, unklaren Geschäftswerts oder unzureichender Risikokontrolle ' + c(1) + '. Gleichzeitig hält der Analyst an der Richtung fest: 2028 sollen 15 Prozent der alltäglichen Arbeitsentscheidungen autonom fallen, und ein Drittel der Unternehmenssoftware soll Agenten enthalten ' + c(1) + '. Beides gilt gleichzeitig. Der Unterschied zwischen den beiden Gruppen ist selten das Modell, sondern der Zuschnitt des Projekts.</p>',
 'tldr': [
  'Über 40 Prozent Abbruchquote bis Ende 2027, genannt werden Kosten, unklarer Wert und fehlende Risikokontrolle ' + c(1) + '.',
  'Von Tausenden Agenten-Anbietern hält Gartner nur rund 130 für echt; der Rest betreibt "Agent Washing" ' + c(1) + '.',
  'Agentic AI springt bei BARC um neun Plätze nach oben, auf Rang 10 der wichtigsten Data- und KI-Trends ' + c(3) + '.',
  'Agenten-Identität ist 2027 ein eigener Technologietrend: Gartner erwartet, dass bis 2028 ein Viertel der Sicherheitsvorfälle mit Missbrauch von Agenten zusammenhängt ' + c(2) + '.',
 ],
 'sections': [
  {'id': 'stand', 'h2': 'Der Stand: viel Bewegung, viel Ausschuss', 'html':
   '<p>Agenten sind 2026 in fast jedem Werkzeugkasten angekommen und 2027 in der Bewertung. Die BARC-Befragung zeigt den Sprung: Agentic AI und Workflow-Automatisierung klettern um neun Positionen von Platz 19 auf Platz 10 der wichtigsten Trends ' + c(3) + '. Gleichzeitig bleibt Datenqualität auf Platz 1. Die Reihenfolge ist die Botschaft: Die Praxis will Agenten, traut ihren Daten aber noch nicht.</p>'
   '<p>Gartner beschreibt die Angebotsseite drastischer. Von den Tausenden Firmen, die Agenten versprechen, seien nur rund 130 wirklich welche. Der Rest benenne Assistenten, Chatbots und Regelautomatisierung um ' + c(1) + '. Für Einkäufer heißt das: Der Anbietermarkt ist zu großen Teilen ein Etikettenmarkt.</p>'},
  {'id': 'wann', 'h2': 'Wann ein Agent die richtige Antwort ist', 'html':
   '<p>Die sauberste Trennlinie verläuft entlang der Aufgabe, nicht der Technik:</p>'
   '<ul>'
   '<li><b>Entscheidung:</b> Es gibt mehrere Wege und eine Bewertung. Hier passt ein Agent, weil er Lage prüfen, Optionen abwägen und eine Wahl begründen kann.</li>'
   '<li><b>Routine:</b> Der Ablauf ist immer gleich. Hier ist klassische Automatisierung billiger, schneller und leichter zu prüfen.</li>'
   '<li><b>Nachschlagen:</b> Es geht um eine Antwort aus Unterlagen. Hier reicht ein Assistent mit Suche und Quellenangabe.</li>'
   '</ul>'
   '<p>Gartner empfiehlt genau diese Aufteilung und rät, Agenten nur dort einzusetzen, wo sie klaren Wert liefern ' + c(1) + '. In der Praxis scheitern Projekte oft daran, dass ein Assistent als Agent verkauft wird: Das System darf dann handeln, obwohl es nur antworten kann.</p>'},
  {'id': 'abbruch', 'h2': 'Die vier Gründe, warum Projekte abgebrochen werden', 'html':
   '<div class="table-scroll"><table class="data"><caption>Abbruchgründe und wie man sie vor dem Start erkennt (eigene Zusammenstellung nach Gartner)</caption>'
   '<thead><tr><th scope="col">Grund</th><th scope="col">Frühes Warnzeichen</th><th scope="col">Gegenmittel</th></tr></thead><tbody>'
   '<tr><td class="nw">Steigende Kosten</td><td>Jeder Durchlauf verbraucht mehr Token als geplant, Testläufe laufen unbegrenzt</td><td>Kosten je erfolgreichem Vorgang messen, nicht je Aufruf</td></tr>'
   '<tr><td class="nw">Unklarer Geschäftswert</td><td>Niemand kann sagen, welche Zahl sich ändern soll</td><td>Eine Kennzahl, ein Ausgangswert, ein Zielwert vor dem Start</td></tr>'
   '<tr><td class="nw">Fehlende Risikokontrolle</td><td>Agent hat Zugriff auf mehr Systeme als für die Aufgabe nötig</td><td>Eigene Identität, minimale Rechte, Protokollpflicht</td></tr>'
   '<tr><td class="nw">Altlasten</td><td>Die Integration dauert länger als der Agent zu bauen</td><td>Schnittstelle zuerst, Agent danach</td></tr>'
   '</tbody></table></div>'
   '<p>Der Kostenpunkt wird oft unterschätzt. Ein Agent, der im Mittel drei Anläufe braucht, kostet dreimal so viel wie geplant, ohne dass die Rechnung pro Aufruf das zeigt. Deshalb ist die richtige Einheit nicht der Tokenpreis, sondern der Preis je abgeschlossenem Vorgang.</p>'},
  {'id': 'identitaet', 'h2': 'Identität ist die eigentliche Neuerung', 'html':
   '<p>Der wichtigste technische Baustein für 2027 ist unspektakulär: der Agent braucht eine eigene Identität. Gartner führt "AI agent identity" als eigenen strategischen Technologietrend und erwartet, dass bis 2028 ein Viertel der Sicherheitsvorfälle in Unternehmen mit dem Missbrauch von Agenten zusammenhängt ' + c(2) + '. Wer einem Agenten die Zugangsdaten eines Mitarbeiters gibt, kann später nicht sagen, wer was getan hat.</p>'
   '<p>Praktisch bedeutet das: eigenes Konto, eigene Rechte, eigene Ablaufprotokolle, eigene Löschfristen. Der BVDW beschreibt in einem Whitepaper zu Agentic AI, welche Voraussetzungen für Freigaben, Protokolle und Zuständigkeiten nötig sind, und nennt sechs ethische Prinzipien als Fundament ' + c(4) + '. Das ist keine Papierübung: Ohne diese Struktur ist der Agent im Audit nicht erklärbar.</p>'},
  {'id': 'pruefliste', 'h2': 'Prüfliste vor dem Start', 'html':
   '<ul class="check">'
   '<li>Eine Kennzahl mit Ausgangswert, Zielwert und Messzeitraum, die sich ohne den Agenten nicht verbessert hätte.</li>'
   '<li>Ein klarer Fehlerfall: Was passiert, wenn der Agent unsicher ist? Wer entscheidet dann?</li>'
   '<li>Kosten je abgeschlossenem Vorgang, inklusive Fehlversuchen und Nacharbeit.</li>'
   '<li>Eigene Identität mit minimalen Rechten und vollständigem Protokoll.</li>'
   '<li>Ein Ausstiegsszenario: Wie wird der Agent abgeschaltet, ohne den Ablauf zu stoppen?</li>'
   '<li>Ein Verantwortlicher nach der Übergabe, nicht nur während des Projekts.</li>'
   '</ul>'
   '<p>Wer diese sechs Punkte vor dem ersten Testlauf beantwortet, gehört zu der Gruppe, die Gartner nicht in der Abbruchstatistik führt. Wer sie nach dem ersten Erfolgserlebnis beantwortet, meist nicht.</p>'},
 ],
 'faq': [
  {'q': 'Warum werden so viele KI-Agenten-Projekte abgebrochen?', 'a': 'Gartner nennt steigende Kosten, unklaren Geschäftswert und unzureichende Risikokontrolle. Dazu kommt, dass viele als Agent verkaufte Produkte nur Assistenten oder Regelautomatisierung sind.'},
  {'q': 'Woran erkenne ich einen echten Agenten-Anbieter?', 'a': 'An drei Nachweisen: eigene Identität und Rechtevergabe für den Agenten, Protokolle über jeden Schritt und eine Kennzahl je abgeschlossenem Vorgang. Wer nur Modellnamen und Demos zeigt, hat den Betriebsteil nicht gelöst.'},
  {'q': 'Welche Aufgaben sollte ein Agent 2027 übernehmen?', 'a': 'Aufgaben mit mehreren möglichen Wegen und einer Bewertung. Routineabläufe gehören in klassische Automatisierung, reines Nachschlagen in einen Assistenten mit Quellenangabe.'},
  {'q': 'Brauche ich für Agenten eine eigene Governance?', 'a': 'Ja, sobald der Agent auf produktive Systeme zugreift. Nötig sind mindestens eine Identität mit minimalen Rechten, Freigaberegeln für riskante Schritte, ein Protokoll und eine benannte verantwortliche Rolle.'},
 ],
 'sources': [
  {'title': 'Gartner Predicts Over 40% of Agentic AI Projects Will Be Canceled by End of 2027', 'publisher': 'Gartner', 'date': '25.06.2025', 'url': 'https://www.gartner.com/en/newsroom/press-releases/2025-06-25-gartner-predicts-over-40-percent-of-agentic-ai-projects-will-be-canceled-by-end-of-2027'},
  {'title': 'Top Strategic Technology Trends for 2027', 'publisher': 'Gartner', 'date': '20.10.2026', 'url': 'https://www.gartner.com/en/articles/top-technology-trends-2027'},
  {'title': 'KI-Agenten auf dem Vormarsch, aber Datengrundlagen bleiben 2027 oberste Priorität', 'publisher': 'BARC', 'date': '30.11.2026', 'url': 'https://barc.com/de/news/ki-agenten-auf-dem-vormarsch-aber-datengrundlagen-bleiben-2027-oberste-prioritaet-neue-barc-studie/'},
  {'title': 'Wenn KI handelt: Vertrauen und Verantwortung in Zeiten von Agentic AI (Whitepaper)', 'publisher': 'BVDW', 'date': 'Januar 2026', 'url': 'https://www.bvdw.org/wp-content/uploads/2026/01/Vertrauen-und-Verantwortung-in-Zeiten-von-Agentic-AI.pdf'},
 ],
 'related': ['ki-governance-2027', 'ki-trends-2027', 'ki-datenqualitaet-2027', 'ki-budget-2027'],
 'card_kind': 'Agenten',
 'card_title': 'KI-Agenten 2027',
 'card_text': 'Was produktiv wird, warum 40 Prozent abgebrochen werden.',
})

PAGES.append({
 'slug': 'ki-governance-2027',
 'title': 'KI-Governance 2027: Regeln für Agenten, Rollen, Nachweise',
 'kicker': 'Steuerung · KI 2027',
 'section': 'Governance',
 'dek': '2027 entscheidet nicht das Modell, sondern die Kontrolle. Was KI-Governance umfasst, welche Nachweise zählen und wie man in sechs Schritten anfängt.',
 'keywords': 'KI-Governance 2027, KI-Governance Unternehmen, AI Agent Identity, ISO 42001, KI-Richtlinie, KI-Compliance',
 'minutes': 9,
 'hero_alt': 'Symbolbild: ein Reglerbrett mit mehreren Schaltern, die auf feste Positionen zeigen.',
 'hero_caption': 'Eigene Grafik (Redaktion). Governance heißt 2027 vor allem: festlegen, wer was darf.',
 'answer': '<p>KI-Governance ist 2027 kein Compliance-Anhang mehr, sondern die Bedingung dafür, dass Agenten überhaupt auf produktive Systeme dürfen. Gartner beschreibt den Wechsel so: Unternehmen entscheiden nicht mehr, ob KI funktioniert, sondern wie sie autonome Systeme sicher skalieren und das Verhalten von Maschinen steuern ' + c(1) + '. Konkret braucht es dafür vier Dinge: ein Verzeichnis aller KI-Systeme, eigene Identitäten und Rechte für Agenten, Freigaben für riskante Schritte und ein Protokoll, das im Audit trägt.</p>',
 'tldr': [
  'Gartner setzt 2027 Agenten-Identität und Kontextplattformen auf die Liste der strategischen Technologien, weil Autonomie ohne Kontrollebene nicht skaliert ' + c(1) + '.',
  'BARC führt Daten- und KI-Governance auf Platz 3 der wichtigsten Trends, hinter Datenqualität und Datensicherheit ' + c(3) + '.',
  'Bis 2028 sollen laut Gartner 25 Prozent der Sicherheitsvorfälle mit Missbrauch von KI-Agenten zusammenhängen ' + c(1) + '.',
  'Die KI-Verordnung verlangt KI-Kompetenz seit Februar 2025; Hochrisiko-Pflichten greifen ab August und Dezember 2027 ' + c(4) + '.',
 ],
 'sections': [
  {'id': 'warum', 'h2': 'Warum Governance 2027 zum Engpass wird', 'html':
   '<p>Solange KI antwortet, reicht eine Richtlinie. Sobald sie handelt, braucht es eine Verfassung. Der Unterschied liegt in der Haftung: Ein Assistent, der falsch antwortet, erzeugt eine Korrektur. Ein Agent, der falsch bucht, erzeugt einen Schaden. Deshalb verschiebt sich der Aufwand 2027 von der Auswahl des Modells zur Frage, wer dem System welche Rechte gibt.</p>'
   '<p>Die Zahlen stützen das. In der BARC-Befragung von 1.019 Fachleuten stehen Datenqualität, Datensicherheit und Daten- sowie KI-Governance auf den Plätzen 1 bis 3, vor allen neuen KI-Technologien ' + c(3) + '. Gleichzeitig steigt Agentic AI um neun Plätze. Die Prioritätenliste beschreibt also keinen Rückzug, sondern eine Reihenfolge: erst die Grundlage, dann die Autonomie.</p>'},
  {'id': 'bausteine', 'h2': 'Die fünf Bausteine einer funktionierenden Governance', 'html':
   '<div class="table-scroll"><table class="data"><caption>Was KI-Governance umfasst und woran man merkt, dass ein Baustein fehlt</caption>'
   '<thead><tr><th scope="col">Baustein</th><th scope="col">Inhalt</th><th scope="col">Fehlt er, zeigt sich das so</th></tr></thead><tbody>'
   '<tr><td class="nw">Verzeichnis</td><td>Alle KI-Systeme, Zweck, Datenquelle, Verantwortlicher</td><td>Niemand kann sagen, wie viele Systeme im Haus laufen</td></tr>'
   '<tr><td class="nw">Identitäten</td><td>Eigene Konten für Agenten, minimale Rechte, Rotation</td><td>Agenten laufen mit den Zugängen von Mitarbeitenden</td></tr>'
   '<tr><td class="nw">Freigaben</td><td>Schwellen, ab denen ein Mensch zustimmt</td><td>Jede Aktion ist entweder ganz verboten oder ganz frei</td></tr>'
   '<tr><td class="nw">Protokoll</td><td>Eingaben, Entscheidungen, Werkzeugaufrufe, Ergebnis</td><td>Im Audit lässt sich ein Vorgang nicht rekonstruieren</td></tr>'
   '<tr><td class="nw">Prüfung</td><td>Testfälle, Fehlerquoten, Stichproben im Betrieb</td><td>Die Qualität wird nach Gefühl beurteilt</td></tr>'
   '</tbody></table></div>'
   '<p>Wer diese fünf Punkte hat, kann wachsen. Wer nur eine Richtlinie hat, hat Papier. Der Unterschied fällt spätestens dann auf, wenn ein Agent eine Entscheidung getroffen hat, die jemand erklären muss.</p>'},
  {'id': 'identitaet', 'h2': 'Agenten-Identität: der unterschätzte Baustein', 'html':
   '<p>Ein Agent, der im Namen eines Mitarbeiters handelt, ist technisch nicht von ihm zu unterscheiden. Genau das ist das Problem. Dass Agenten zugleich das Feld mit der höchsten Abbruchquote sind, mehr als 40 Prozent bis Ende 2027 ' + c(2) + ', macht die Sache nicht einfacher. Gartner führt Agenten-Identität als eigenen Trend und prognostiziert, dass bis 2028 ein Viertel der Sicherheitsvorfälle mit dem Missbrauch von Agenten zusammenhängt ' + c(1) + '. Die Zahl ist eine Prognose, die Richtung ist eindeutig: Nicht-menschliche Identitäten werden zum größten unkontrollierten Zugang im Unternehmen.</p>'
   '<p>Die Mindestanforderung ist einfach: eigener Account, eigene Rolle, eigene Fristen, eigenes Protokoll. Alles darüber, also kurzlebige Zertifikate, Rechteanforderung zur Laufzeit und automatische Sperre bei Auffälligkeit, ist Kür. Aber ohne die Mindestanforderung ist jeder Agent ein geteiltes Passwort mit guter Laune.</p>'},
  {'id': 'standards', 'h2': 'Welche Standards wirklich helfen', 'html':
   '<p>Für ein Managementsystem ist ISO/IEC 42001 der Bezugspunkt. Die Norm beschreibt Anforderungen an ein KI-Managementsystem, also an Rollen, Risikobewertung, Lebenszyklus und Überwachung, und ist zertifizierbar ' + c(5) + '. Sie ersetzt keine Rechtsprüfung, gibt aber eine Struktur, die ein Auditor wiedererkennt.</p>'
   '<p>Für Sicherheitsfragen kommt die Prüfsystematik des BSI ins Spiel, die in einem eigenen Schwerpunkt beschrieben ist. Wichtig ist die Reihenfolge: erst das Verzeichnis und die Rollen, dann die Zertifizierung. Eine Zertifizierung ohne Verzeichnis dokumentiert vor allem, dass ein Beratungshaus beschäftigt war.</p>'},
  {'id': 'recht', 'h2': 'Was das Recht 2027 verlangt', 'html':
   '<p>Die KI-Verordnung staffelt ihre Pflichten. Allgemeine Bestimmungen und Verbote gelten seit Februar 2025, die Pflichten für Anbieter von Modellen mit allgemeinem Verwendungszweck seit August 2025. Die meisten Vorschriften und die Durchsetzung folgen im August 2026. Hochrisiko-KI, die in regulierte Produkte eingebettet ist, ist ab 2. August 2027 dran, Systeme nach Anhang III ab 2. Dezember 2027, Anhang I ab 2. August 2028 ' + c(4) + '.</p>'
   '<p>Für Betreiber ist der wichtigste Punkt oft der unspektakulärste: die Pflicht zur KI-Kompetenz der Beschäftigten. Sie gilt seit Februar 2025 und ist damit 2027 kein neues Thema mehr, sondern ein Nachweis, den man haben sollte. Wer sie mit einem Satz in der Richtlinie erledigt, wird im Zweifel nicht bestehen.</p>'},
  {'id': 'sechs-schritte', 'h2': 'In sechs Schritten anfangen', 'html':
   '<ol class="steps">'
   '<li><b>Verzeichnis anlegen.</b> Jedes KI-System mit Zweck, Datenquelle, Verantwortlichem und Status. Zwei Wochen Arbeit, danach Pflege.</li>'
   '<li><b>Rollen festlegen.</b> Wer entscheidet über neue Systeme, wer prüft Änderungen, wer darf abschalten?</li>'
   '<li><b>Identitäten trennen.</b> Kein Agent mit persönlichen Zugängen. Rechte auf das Nötige begrenzen.</li>'
   '<li><b>Schwellen definieren.</b> Ab welchem Betrag, welcher Wirkung, welchem Adressaten entscheidet ein Mensch?</li>'
   '<li><b>Protokollieren.</b> Eingabe, Werkzeugaufruf, Ergebnis, Freigabe. So lange, wie es für Audits nötig ist.</li>'
   '<li><b>Messen.</b> Fehlerquote je Vorgang, Nacharbeitsanteil, Eingriffsquote. Ohne diese drei Zahlen ist Governance Theater.</li>'
   '</ol>'},
 ],
 'faq': [
  {'q': 'Was gehört zu KI-Governance im Unternehmen?', 'a': 'Ein Verzeichnis aller KI-Systeme, definierte Rollen und Entscheidungswege, eigene Identitäten und minimale Rechte für Agenten, Freigabeschwellen für riskante Aktionen, Protokolle und eine regelmäßige Prüfung der Fehlerquoten.'},
  {'q': 'Ist ISO/IEC 42001 Pflicht?', 'a': 'Nein, die Norm ist ein freiwilliger Standard für ein KI-Managementsystem. Sie ist zertifizierbar und wird im Einkauf zunehmend als Nachweis verlangt, ersetzt aber keine Rechtsprüfung.'},
  {'q': 'Was muss ich bis 2027 wegen der KI-Verordnung tun?', 'a': 'Die Pflicht zur KI-Kompetenz gilt bereits seit Februar 2025. Hochrisiko-Pflichten für eingebettete Systeme greifen ab 2. August 2027, für Anhang III ab 2. Dezember 2027. Welche Pflichten dich treffen, hängt von Rolle und System ab.'},
  {'q': 'Wie viele Mitarbeitende braucht KI-Governance?', 'a': 'Nicht zwingend eine eigene Abteilung. Wichtig sind eine benannte verantwortliche Person, ein Prüfweg für Änderungen und eine Stelle, die im Zweifel abschalten darf.'},
 ],
 'sources': [
  {'title': 'Top Strategic Technology Trends for 2027', 'publisher': 'Gartner', 'date': '20.10.2026', 'url': 'https://www.gartner.com/en/articles/top-technology-trends-2027'},
  {'title': 'Gartner Predicts Over 40% of Agentic AI Projects Will Be Canceled by End of 2027', 'publisher': 'Gartner', 'date': '25.06.2025', 'url': 'https://www.gartner.com/en/newsroom/press-releases/2025-06-25-gartner-predicts-over-40-percent-of-agentic-ai-projects-will-be-canceled-by-end-of-2027'},
  {'title': 'KI-Agenten auf dem Vormarsch, aber Datengrundlagen bleiben 2027 oberste Priorität', 'publisher': 'BARC', 'date': '30.11.2026', 'url': 'https://barc.com/de/news/ki-agenten-auf-dem-vormarsch-aber-datengrundlagen-bleiben-2027-oberste-prioritaet-neue-barc-studie/'},
  {'title': 'Zeitplan für die Umsetzung des EU-KI-Gesetzes', 'publisher': 'Europäische Kommission, AI Act Service Desk', 'date': 'abgerufen 31.12.2026', 'url': 'https://ai-act-service-desk.ec.europa.eu/de/ai-act/timeline/zeitplan-fuer-die-umsetzung-des-eu-ki-gesetzes'},
  {'title': 'ISO/IEC 42001:2023 – Information technology, Artificial intelligence, Management system', 'publisher': 'ISO', 'date': '2023', 'url': 'https://www.iso.org/standard/42001'},
 ],
 'related': ['ki-agenten-2027', 'ki-richtlinie-vorlage', 'ki-trends-2027', 'ki-datenqualitaet-2027'],
 'card_kind': 'Steuerung',
 'card_title': 'KI-Governance 2027',
 'card_text': 'Identitäten, Freigaben, Protokolle: was Agenten erst erlaubt.',
})

PAGES.append({
 'slug': 'ki-budget-2027',
 'title': 'KI-Budget 2027: Was Unternehmen wirklich einplanen müssen',
 'kicker': 'Kosten · KI 2027',
 'section': 'Kosten',
 'dek': 'Tokens sind billig, der Betrieb nicht. Fünf Kostenblöcke, echte API-Preise, eine Beispielrechnung und die Fehler, die 2027 jedes KI-Budget sprengen.',
 'keywords': 'KI-Budget 2027, KI Kosten Unternehmen, API Preise 2026, Tokenpreise, KI Betriebskosten, KI Projektkosten',
 'minutes': 10,
 'hero_alt': 'Symbolbild: fünf übereinanderliegende Schichten eines Budgets, die oberste ist die kleinste.',
 'hero_caption': 'Eigene Grafik (Redaktion). Die API-Zeile ist der kleinste Block im KI-Budget.',
 'answer': '<p>Die Modellkosten sind 2026 so weit gefallen, dass sie in den meisten Projekten nicht mehr der größte Posten sind. Für 2027 zählen fünf Blöcke: Tokens und API, Plattform und Betrieb, Integration, Governance und Schulung. Wer nur die API-Zeile kalkuliert, plant typischerweise den kleineren Teil und wundert sich später über Laufzeit, Rechtevergabe und Nacharbeit.</p>',
 'tldr': [
  'Die API-Zeile ist klein: Ein Support-Chatbot mit 20.000 Anfragen im Monat kostet je nach Modell zwischen rund 30 und 900 Euro monatlich.',
  'Caching und Batch senken die Kosten deutlich. OpenAI nennt 50 Prozent Rabatt für Batch-Verarbeitung, gecachte Eingaben kosten einen Bruchteil.',
  'Offene Modelle liegen laut Hugging Face bei etwa einem Zehntel der Kosten geschlossener Modelle bei ähnlicher Qualität ' + c(5) + '.',
  'Der Betrieb ist der wachsende Block: Die Investitionen in deutsche Rechenzentren steigen 2026 um 57 Prozent auf 23,5 Milliarden Euro ' + c(6) + '.',
 ],
 'sections': [
  {'id': 'bloecke', 'h2': 'Die fünf Kostenblöcke', 'html':
   '<div class="table-scroll"><table class="data"><caption>Kostenblöcke im KI-Budget und typische Größenordnung (eigene Zusammenstellung)</caption>'
   '<thead><tr><th scope="col">Block</th><th scope="col">Was dazugehört</th><th scope="col">Größenordnung</th></tr></thead><tbody>'
   '<tr><td class="nw">Tokens und API</td><td>Eingabe, Ausgabe, Caching, Batch, Werkzeugaufrufe</td><td>oft einstelliger Prozentanteil</td></tr>'
   '<tr><td class="nw">Plattform und Betrieb</td><td>Hosting, Vektordatenbank, Monitoring, Vorfallsbereitschaft</td><td>wächst mit Nutzung, nicht mit Modell</td></tr>'
   '<tr><td class="nw">Integration</td><td>Schnittstellen zu CRM, ERP, Ticketsystem, Berechtigungen</td><td>der größte Einmalposten</td></tr>'
   '<tr><td class="nw">Governance</td><td>Verzeichnis, Freigaben, Protokolle, Tests, Audits</td><td>dauerhaft, nicht einmalig</td></tr>'
   '<tr><td class="nw">Schulung</td><td>Befähigung der Nutzenden, KI-Kompetenz nach Verordnung</td><td>wird gern gestrichen und später nachgeholt</td></tr>'
   '</tbody></table></div>'
   '<p>Die Reihenfolge ist keine Priorisierung, sondern eine Warnung: In fast jedem gescheiterten Projekt wurde der erste Block sauber gerechnet und der dritte vergessen.</p>'},
  {'id': 'preise', 'h2': 'Was Token 2026 tatsächlich kosten', 'html':
   '<div class="table-scroll"><table class="data"><caption>API-Preise je Million Token, Standardstufe, Stand 28./29.12.2026 (Umrechnung mit 1,0695 USD/EUR, EZB vom 24.12.2026)</caption>'
   '<thead><tr><th scope="col">Modell</th><th scope="col">Eingabe</th><th scope="col">Ausgabe</th><th scope="col">gecachte Eingabe</th></tr></thead><tbody>'
   '<tr><td class="nw">GPT-6.2 Sol ' + c(1) + '</td><td>2,00 $ / 1,87 €</td><td>10,00 $ / 9,35 €</td><td>0,10 $ / 0,09 €</td></tr>'
   '<tr><td class="nw">GPT-6.3 Astra ' + c(1) + '</td><td>8,00 $ / 7,48 €</td><td>40,00 $ / 37,40 €</td><td>0,40 $ / 0,37 €</td></tr>'
   '<tr><td class="nw">Claude Sonnet 5.5 ' + c(2) + '</td><td>2,00 $ / 1,87 €</td><td>10,00 $ / 9,35 €</td><td>0,10 $ / 0,09 €</td></tr>'
   '<tr><td class="nw">Claude Opus 5.5 ' + c(2) + '</td><td>4,00 $ / 3,74 €</td><td>20,00 $ / 18,70 €</td><td>0,20 $ / 0,19 €</td></tr>'
   '<tr><td class="nw">Gemini 3.8 Flash ' + c(3) + '</td><td>0,75 $ / 0,70 €</td><td>3,75 $ / 3,51 €</td><td>0,075 $ / 0,07 €</td></tr>'
   '<tr><td class="nw">DeepSeek V4.1 Flash ' + c(4) + '</td><td>0,30 $ / 0,28 €</td><td>1,20 $ / 1,12 €</td><td>0,006 $ / 0,01 €</td></tr>'
   '</tbody></table></div>'
   '<p>Zwei Rabatte verändern die Rechnung stärker als die Modellwahl. OpenAI gewährt für Batch-Verarbeitung 50 Prozent auf die Standardraten ' + c(1) + '. Und gecachte Eingaben kosten bei allen großen Anbietern einen Bruchteil des Normalpreises, weil derselbe Kontext nicht neu berechnet wird. Ein Assistent mit langem Systemprompt und festen Unterlagen profitiert davon stärker als ein Chat mit wechselnden Fragen.</p>'},
  {'id': 'beispiel', 'h2': 'Beispielrechnung: Support-Chatbot mit 20.000 Anfragen', 'html':
   '<p>Angenommen werden 20.000 Anfragen im Monat, je 4.000 Token Eingabe, davon 80 Prozent aus zwischengespeicherten Unterlagen, und 400 Token Ausgabe. Das sind 80 Millionen Eingabe- und 8 Millionen Ausgabetoken im Monat.</p>'
   '<div class="table-scroll"><table class="data"><caption>Monatliche Tokenkosten für dasselbe Aufkommen, ohne Einmal- und Betriebskosten</caption>'
   '<thead><tr><th scope="col">Modell</th><th scope="col">ohne Caching</th><th scope="col">mit 80 % Cache-Treffern</th></tr></thead><tbody>'
   '<tr><td class="nw">GPT-6.2 Sol</td><td>240 $ / 224 €</td><td>118 $ / 111 €</td></tr>'
   '<tr><td class="nw">Claude Sonnet 5.5</td><td>240 $ / 224 €</td><td>118 $ / 111 €</td></tr>'
   '<tr><td class="nw">GPT-6.3 Astra</td><td>960 $ / 898 €</td><td>470 $ / 439 €</td></tr>'
   '<tr><td class="nw">DeepSeek V4.1 Flash</td><td>34 $ / 31 €</td><td>17 $ / 16 €</td></tr>'
   '</tbody></table></div>'
   '<p>Die Spanne zwischen billigstem und teuerstem Modell beträgt hier Faktor 28. Trotzdem ist keine dieser Zeilen der Grund, warum ein Projekt scheitert: Die Integration in das Ticketsystem, die Rechtevergabe, die Testfälle und der Betrieb über zwölf Monate kosten in aller Regel ein Vielfaches.</p>'},
  {'id': 'fehler', 'h2': 'Die vier Budgetfehler, die 2027 auffallen', 'html':
   '<ul>'
   '<li><b>Pilot ohne Betrieb.</b> Nach dem Pilotprojekt fehlt Geld für Monitoring, Vorfallsbereitschaft und Pflege. Das System läuft, aber niemand merkt, wenn es falsch läuft.</li>'
   '<li><b>Tokens ohne Werkzeuge.</b> Werkzeugaufrufe, also Suche, Rechnen, Datenbankzugriff, kosten zusätzliche Tokens und zusätzliche Zeit. Wer nur die Antwort kalkuliert, liegt zu niedrig.</li>'
   '<li><b>Caching ignoriert.</b> Bei festen Unterlagen sinken die Kosten um mehr als die Hälfte, ohne dass sich am Ergebnis etwas ändert ' + c(1) + '.</li>'
   '<li><b>Schulung gestrichen.</b> Die KI-Kompetenz ist seit Februar 2025 Pflicht, und ohne Schulung sinkt die Nutzung nach drei Monaten auf null.</li>'
   '</ul>'},
  {'id': 'planung', 'h2': 'Wie ein belastbares Budget aussieht', 'html':
   '<p>Drei Zahlen reichen für den Anfang: Kosten je abgeschlossenem Vorgang, Anteil der Vorgänge ohne menschlichen Eingriff und Nacharbeitsquote. Wer diese drei monatlich misst, kann jedes weitere Budget begründen oder streichen. Wer sie nicht misst, diskutiert 2027 über Modellnamen statt über Ergebnisse.</p>'
   '<p>Für die Modellwahl gilt: Beginne mit dem günstigsten Modell, das die Aufgabe besteht, und teste die nächstteurere Stufe nur bei belegten Fehlern. Der Unterschied zwischen einem Flash-Modell und einem Flaggschiff beträgt ein Vielfaches, während die Genauigkeit bei klar umrissenen Aufgaben oft nah beieinanderliegt.</p>'},
 ],
 'faq': [
  {'q': 'Was kostet ein KI-Projekt 2027 wirklich?', 'a': 'Die Tokens sind meist der kleinste Posten. Integration, Betrieb, Governance und Schulung machen den Großteil aus. Eine belastbare Planung rechnet Kosten je abgeschlossenem Vorgang statt Preis je Million Token.'},
  {'q': 'Sind offene Modelle wirklich günstiger?', 'a': 'Beim Tokenpreis deutlich, laut Hugging Face etwa ein Zehntel vergleichbarer geschlossener Modelle. Dazu kommen aber Aufwand für Betrieb, Hardware und Aktualisierung, die bei einem API-Anbieter im Preis enthalten sind.'},
  {'q': 'Lohnt sich Caching?', 'a': 'Bei festen Kontexten ja. Gecachte Eingaben kosten bei den großen Anbietern einen Bruchteil des Normalpreises. Im Beispiel mit 80 Prozent Cache-Treffern halbiert sich die Monatsrechnung.'},
  {'q': 'Wie plane ich Governance-Kosten ein?', 'a': 'Als dauerhaften Posten, nicht als Projekt. Nötig sind ein gepflegtes Verzeichnis, Freigaberegeln, Protokolle und regelmäßige Stichproben. Wer das einmalig einplant, zahlt später doppelt.'},
 ],
 'sources': [
  {'title': 'API-Preise (Pricing)', 'publisher': 'OpenAI', 'date': 'Stand 28.12.2026', 'url': 'https://developers.openai.com/api/docs/pricing'},
  {'title': 'Claude API Pricing', 'publisher': 'Anthropic', 'date': 'Stand 28.12.2026', 'url': 'https://docs.anthropic.com/en/docs/about-claude/pricing'},
  {'title': 'Gemini API Preise', 'publisher': 'Google', 'date': 'Stand 29.12.2026', 'url': 'https://ai.google.dev/gemini-api/docs/pricing'},
  {'title': 'DeepSeek API Pricing', 'publisher': 'DeepSeek', 'date': 'Stand 28.12.2026', 'url': 'https://api-docs.deepseek.com/quick_start/pricing/'},
  {'title': 'State of Open Source on Hugging Face: Fall 2026', 'publisher': 'Hugging Face', 'date': '30.11.2026', 'url': 'https://huggingface.co/blog/huggingface/state-of-os-hf-fall-2026'},
  {'title': 'KI-Boom treibt Rechenzentren in Deutschland – dennoch bauen USA und China Vorsprung aus', 'publisher': 'Bitkom e. V.', 'date': '03.11.2026', 'url': 'https://www.bitkom.org/Presse/Presseinformation/KI-Boom-treibt-Rechenzentren-in-Deutschland'},
 ],
 'related': ['ki-trends-2027', 'ki-investitionen-2027', 'small-language-models-2027', 'ki-governance-2027'],
 'card_kind': 'Kosten',
 'card_title': 'KI-Budget 2027',
 'card_text': 'Fünf Kostenblöcke, echte Preise, eine Beispielrechnung.',
})

PAGES.append({
 'slug': 'ki-richtlinie-vorlage',
 'title': 'KI-Richtlinie im Unternehmen: Aufbau und Prüfpunkte',
 'kicker': 'Praxis · KI 2027',
 'section': 'Praxis',
 'dek': 'Was eine KI-Richtlinie regeln muss, welche Abschnitte wirklich gebraucht werden und wo die Pflicht zur KI-Kompetenz ansetzt. Mit Gliederung zum Übernehmen.',
 'keywords': 'KI-Richtlinie Vorlage, KI-Richtlinie Unternehmen, KI-Nutzungsrichtlinie, KI-Kompetenz Pflicht, KI-Richtlinie Aufbau',
 'minutes': 8,
 'hero_alt': 'Symbolbild: ein aufgeschlagenes Regelwerk mit Lesezeichen, daneben ein Stift.',
 'hero_caption': 'Eigene Grafik (Redaktion). Eine Richtlinie ist dann nützlich, wenn sie Entscheidungen vorwegnimmt.',
 'answer': '<p>Eine KI-Richtlinie regelt fünf Dinge: welches System wofür benutzt werden darf, wer neue Systeme freigibt, welche Daten hinein dürfen, wer verantwortlich ist und wie Beschäftigte qualifiziert werden. Die Pflicht zur KI-Kompetenz gilt seit Februar 2025, unabhängig von der Größe des Betriebs ' + c(1) + '. Eine Richtlinie, die nur Verbote auflistet, erfüllt weder diese Pflicht noch den Zweck.</p>',
 'tldr': [
  'Fünf Abschnitte reichen: Geltungsbereich, erlaubte Systeme, Datenregeln, Rollen, Qualifizierung.',
  'Die KI-Kompetenzpflicht gilt seit Februar 2025 und betrifft Betreiber wie Anbieter ' + c(1) + '.',
  'Daten- und KI-Governance steht bei BARC auf Platz 3 der wichtigsten Trends, hinter Datenqualität und Datensicherheit ' + c(3) + '.',
  'Eine Richtlinie ohne Verzeichnis der genutzten Systeme ist nicht prüfbar. Das Verzeichnis ist der erste Schritt, nicht der letzte.',
 ],
 'sections': [
  {'id': 'wofuer', 'h2': 'Wofür eine Richtlinie da ist', 'html':
   '<p>Eine KI-Richtlinie beantwortet Fragen, die sonst jeden einzeln beschäftigen: Darf ich Kundendaten in ein Chatfenster kopieren? Wer entscheidet, ob ein Werkzeug eingeführt wird? Was passiert, wenn ein Modell etwas Falsches behauptet? Je klarer diese Fragen vorab beantwortet sind, desto weniger Zeit geht im Alltag verloren.</p>'
   '<p>Sie ist kein Rechtsdokument und ersetzt keine Vertragsprüfung. Sie ist eine Betriebsanweisung mit rechtlichem Rahmen. Wer sie mit Paragrafen überfrachtet, bekommt ein Papier, das niemand liest.</p>'},
  {'id': 'aufbau', 'h2': 'Der Aufbau, der sich bewährt hat', 'html':
   '<div class="table-scroll"><table class="data"><caption>Abschnitte einer KI-Richtlinie und was hineingehört</caption>'
   '<thead><tr><th scope="col">Abschnitt</th><th scope="col">Inhalt</th><th scope="col">Länge</th></tr></thead><tbody>'
   '<tr><td class="nw">Zweck und Geltungsbereich</td><td>Für wen, für welche Systeme, ab wann</td><td>halbe Seite</td></tr>'
   '<tr><td class="nw">Erlaubte Systeme</td><td>Liste mit Freigabestatus, Zweck und Ansprechpartner</td><td>eine Seite, gepflegt</td></tr>'
   '<tr><td class="nw">Datenregeln</td><td>Welche Daten in welche Klasse dürfen, was nie hinein gehört</td><td>eine Seite</td></tr>'
   '<tr><td class="nw">Rollen und Freigaben</td><td>Wer beantragt, wer prüft, wer darf abschalten</td><td>halbe Seite</td></tr>'
   '<tr><td class="nw">Qualifizierung</td><td>Wer geschult wird, wie oft, mit welchem Nachweis</td><td>halbe Seite</td></tr>'
   '<tr><td class="nw">Kontrolle</td><td>Stichproben, Fehlermeldungen, Umgang mit Vorfällen</td><td>halbe Seite</td></tr>'
   '</tbody></table></div>'
   '<p>Der zweite Abschnitt ist der wichtigste und der einzige, der laufend Arbeit macht. Eine Liste erlaubter Systeme ohne Pflege ist nach drei Monaten falsch. Deshalb gehört in die Richtlinie ein Verfahren: Wer ein neues Werkzeug will, stellt einen Antrag, und die Liste wird an einer Stelle geführt.</p>'},
  {'id': 'daten', 'h2': 'Datenregeln: der Teil, der wirklich schützt', 'html':
   '<p>Drei Datenklassen genügen für den Anfang: öffentlich, intern, personenbezogen oder vertraulich. Für jede Klasse steht in der Richtlinie, ob sie in ein externes Modell darf. Personenbezogene Daten gehören nur in Systeme mit Auftragsverarbeitungsvertrag und geklärter Datenresidenz.</p>'
   '<p>Zusätzlich braucht es eine Regel für das, was nie hineingehört: Zugangsdaten, Vertragsentwürfe mit Kunden ohne Freigabe, Gesundheitsdaten. Diese Liste ist kürzer als jede Datenschutzrichtlinie und wird trotzdem am häufigsten gebraucht.</p>'},
  {'id': 'kompetenz', 'h2': 'KI-Kompetenz ist Pflicht, nicht Kür', 'html':
   '<p>Seit Februar 2025 verlangt die KI-Verordnung, dass Beschäftigte, die mit KI-Systemen arbeiten, über ausreichende KI-Kompetenz verfügen ' + c(1) + '. Was "ausreichend" heißt, hängt von Aufgabe und System ab. Eine Richtlinie sollte deshalb festhalten, welche Rollen welche Schulung brauchen und wie der Nachweis aussieht.</p>'
   '<p>Praktisch reicht selten ein Video. Bewährt hat sich eine Kombination aus einer Stunde Grundlagen, einer Stunde zu den freigegebenen Werkzeugen und einer Stunde zu typischen Fehlern des Modells. Entscheidend ist der Bezug zum eigenen Arbeitsplatz, nicht die Vollständigkeit.</p>'},
  {'id': 'fehler', 'h2': 'Fünf Fehler, die fast jede erste Fassung hat', 'html':
   '<ul>'
   '<li><b>Reine Verbotsliste.</b> Die Richtlinie sagt, was nicht erlaubt ist, aber nicht, was erlaubt ist. Ergebnis: Die Leute nutzen weiter, was sie kennen, nur heimlich.</li>'
   '<li><b>Kein Verzeichnis.</b> Niemand weiß, wie viele Systeme im Haus laufen. Damit ist jede weitere Aussage unprüfbar.</li>'
   '<li><b>Keine Freigabefrist.</b> Anträge verschwinden, weil niemand entscheiden muss.</li>'
   '<li><b>Keine Rollen.</b> Alle sind zuständig, niemand haftet.</li>'
   '<li><b>Kein Bezug zum Betrieb.</b> Die Richtlinie passt auf ein Softwareunternehmen, nicht auf eine Werkstatt oder eine Kanzlei.</li>'
   '</ul>'},
  {'id': 'gliederung', 'h2': 'Gliederung zum Übernehmen', 'html':
   '<ol class="steps">'
   '<li><b>Zweck.</b> Ein Absatz: wofür KI im Haus genutzt wird und was diese Richtlinie regelt.</li>'
   '<li><b>Geltungsbereich.</b> Alle Beschäftigten, alle Systeme, auch kostenlose im Browser.</li>'
   '<li><b>Freigegebene Systeme.</b> Tabelle mit Werkzeug, Zweck, Datenklasse, Ansprechpartner, Stand.</li>'
   '<li><b>Datenregeln.</b> Drei Klassen, klare Verbote, Verweis auf die Datenschutzorganisation.</li>'
   '<li><b>Antragsverfahren.</b> Formular, Prüfschritte, Frist, Entscheidungsbefugnis.</li>'
   '<li><b>Rollen.</b> Verantwortliche Person, Prüfgruppe, Abschaltbefugnis.</li>'
   '<li><b>Qualifizierung.</b> Schulung je Rolle, Nachweis, Wiederholung.</li>'
   '<li><b>Kontrolle und Vorfälle.</b> Stichproben, Meldeweg, Umgang mit Fehlern.</li>'
   '<li><b>Inkrafttreten und Überprüfung.</b> Datum, nächste Prüfung, Änderungsweg.</li>'
   '</ol>'
   '<p>Wer diese neun Punkte hat, kann die Richtlinie in einer Woche schreiben. Wer mit einer Vorlage aus dem Netz startet und nur den Firmennamen einsetzt, merkt spätestens beim ersten Antrag, dass die wichtigen Teile fehlen.</p>'},
 ],
 'faq': [
  {'q': 'Ist eine KI-Richtlinie Pflicht?', 'a': 'Eine ausdrückliche Pflicht zu einer Richtlinie gibt es nicht. Pflicht ist die KI-Kompetenz der Beschäftigten seit Februar 2025, und für Betreiber bestimmter Systeme kommen Transparenz- und Aufsichtspflichten hinzu. In der Praxis ist eine Richtlinie der praktikabelste Weg, beides nachzuweisen.'},
  {'q': 'Wie lang sollte eine KI-Richtlinie sein?', 'a': 'Vier bis sechs Seiten reichen. Entscheidend ist der gepflegte Abschnitt mit den freigegebenen Systemen und die klaren Datenregeln, nicht der Umfang.'},
  {'q': 'Wer muss die Richtlinie unterschreiben?', 'a': 'Die Geschäftsführung oder die Bereichsleitung, die die Befugnisse tatsächlich hat. Eine Richtlinie ohne benannte verantwortliche Person bleibt wirkungslos.'},
  {'q': 'Reicht eine Datenschutzrichtlinie nicht aus?', 'a': 'Nein. Sie regelt personenbezogene Daten, nicht die Frage, welches System für welche Aufgabe zugelassen ist und wer Änderungen freigibt. Beides greift ineinander, ersetzt sich aber nicht.'},
 ],
 'sources': [
  {'title': 'Zeitplan für die Umsetzung des EU-KI-Gesetzes', 'publisher': 'Europäische Kommission, AI Act Service Desk', 'date': 'abgerufen 31.12.2026', 'url': 'https://ai-act-service-desk.ec.europa.eu/de/ai-act/timeline/zeitplan-fuer-die-umsetzung-des-eu-ki-gesetzes'},
  {'title': 'Top Strategic Technology Trends for 2027', 'publisher': 'Gartner', 'date': '20.10.2026', 'url': 'https://www.gartner.com/en/articles/top-technology-trends-2027'},
  {'title': 'KI-Agenten auf dem Vormarsch, aber Datengrundlagen bleiben 2027 oberste Priorität', 'publisher': 'BARC', 'date': '30.11.2026', 'url': 'https://barc.com/de/news/ki-agenten-auf-dem-vormarsch-aber-datengrundlagen-bleiben-2027-oberste-prioritaet-neue-barc-studie/'},
  {'title': 'ISO/IEC 42001:2023 – Information technology, Artificial intelligence, Management system', 'publisher': 'ISO', 'date': '2023', 'url': 'https://www.iso.org/standard/42001'},
 ],
 'related': ['ki-governance-2027', 'ki-kleinunternehmen-2027', 'ki-budget-2027', 'ki-trends-2027'],
 'card_kind': 'Praxis',
 'card_title': 'KI-Richtlinie',
 'card_text': 'Neun Abschnitte, die eine Richtlinie wirklich braucht.',
})

PAGES.append({
 'slug': 'small-language-models-2027',
 'title': 'Small Language Models 2027: Wann kleine Modelle reichen',
 'kicker': 'Modelle · KI 2027',
 'section': 'Modelle',
 'dek': 'Gartner erwartet 2027 dreimal so viel Nutzung kleiner, aufgabenbezogener Modelle wie großer LLMs. Wann das aufgeht, was es kostet und wo die Grenzen liegen.',
 'keywords': 'Small Language Models 2027, SLM Unternehmen, kleine Sprachmodelle, On-Device KI, Modellgröße Kosten',
 'minutes': 9,
 'hero_alt': 'Symbolbild: viele kleine Bausteine neben einem großen, der größere ist eingerahmt.',
 'hero_caption': 'Eigene Grafik (Redaktion). Kleine Modelle gewinnen dort, wo die Aufgabe eng ist.',
 'answer': '<p>Gartner erwartet, dass Unternehmen bis 2027 kleine, aufgabenspezifische Modelle dreimal so häufig einsetzen wie allgemeine große Sprachmodelle ' + c(1) + '. Der Grund ist nicht Romantik, sondern Rechnung: Diese Modelle antworten schneller, brauchen weniger Rechenleistung und senken die Betriebskosten ' + c(1) + '. Voraussetzung sind eigene Testfälle und gepflegte Daten, sonst tauscht man ein bekanntes Problem gegen ein unbekanntes.</p>',
 'tldr': [
  'Prognose: 2027 nutzen Unternehmen kleine, aufgabenspezifische Modelle dreimal so stark wie große LLMs ' + c(1) + '.',
  'Der Vorteil liegt bei Latenz, Rechenleistung und Betriebskosten, nicht bei Allgemeinwissen ' + c(1) + '.',
  'Auf Hugging Face setzen rund 44 Prozent der veröffentlichten Spaces Modelle mit weniger als einer Milliarde Parameter ein ' + c(2) + '.',
  'Preislich liegen kleine Modelle je Million Token bei einem Bruchteil der Flaggschiffe, im Beispiel 0,15 gegen 8 Dollar Eingabe ' + c(3, 4) + '.',
 ],
 'sections': [
  {'id': 'prognose', 'h2': 'Was die Prognose sagt und was sie nicht sagt', 'html':
   '<p>Die Gartner-Prognose ist eine Nutzungsaussage, keine Qualitätsaussage. Sie besagt, dass kleine Modelle häufiger aufgerufen werden, nicht dass sie die großen ersetzen. In der Praxis heißt das: Ein Haus betreibt weiter ein großes Modell für schwierige Fälle und viele kleine für die tägliche Arbeit.</p>'
   '<p>Gartner nennt als Grund ausdrücklich die abnehmende Antwortgenauigkeit großer Modelle bei Aufgaben mit spezifischem Fachkontext. Ein Modell, das alles ein bisschen weiß, ist bei einer engen Fachaufgabe oft schlechter als ein kleines, das genau diese Aufgabe trainiert hat ' + c(1) + '. Der Hebel ist also nicht die Größe, sondern die Passung.</p>'},
  {'id': 'warum', 'h2': 'Drei Gründe, die für klein sprechen', 'html':
   '<div class="table-scroll"><table class="data"><caption>Wann kleine Modelle gewinnen (eigene Zusammenstellung)</caption>'
   '<thead><tr><th scope="col">Grund</th><th scope="col">Wirkung</th><th scope="col">Voraussetzung</th></tr></thead><tbody>'
   '<tr><td class="nw">Latenz</td><td>Antwort in Bruchteilen der Zeit, wichtig in Formularen und Telefonie</td><td>Aufgabe klar umrissen</td></tr>'
   '<tr><td class="nw">Kosten</td><td>Weniger Token, weniger Rechenzeit, oft lokal betreibbar</td><td>Testfälle, die Qualität belegen</td></tr>'
   '<tr><td class="nw">Kontrolle</td><td>Daten bleiben im Haus oder auf dem Gerät</td><td>Betrieb und Updates geregelt</td></tr>'
   '</tbody></table></div>'
   '<p>Der dritte Punkt wird 2027 unterschätzt. Wo Daten das Haus nicht verlassen dürfen, ist ein kleines Modell auf eigener Hardware oft die einzige Option, die ohne langwierige Freigabe funktioniert.</p>'},
  {'id': 'wann-klein-reicht', 'h2': 'Wann klein reicht und wann nicht', 'html':
   '<p>Kleine Modelle tragen Aufgaben mit klarer Form: klassifizieren, extrahieren, zusammenfassen, umformulieren, prüfen. Sie tragen selten Aufgaben, die Weltwissen über viele Bereiche brauchen, mehrsprachig sauber sein müssen oder sehr lange Unterlagen in einem Durchgang verarbeiten sollen.</p>'
   '<ul>'
   '<li><b>Reicht:</b> Rechnungen in Felder überführen, Tickets vorsortieren, Antworten in einem festen Ton umschreiben, Standardfragen aus freigegebenen Unterlagen beantworten.</li>'
   '<li><b>Reicht nicht:</b> Beratung in Randfällen, Texte mit vielen Quellen und Widersprüchen, Aufgaben, bei denen ein Fehler teuer ist und niemand gegenprüft.</li>'
   '</ul>'
   '<p>Der praktische Test ist immer derselbe: 200 echte Fälle aus dem eigenen Betrieb, beide Modelle blind bewerten, Fehlerquote je Aufgabe vergleichen. Wer diesen Test nicht macht, entscheidet über Modellgröße nach Gefühl.</p>'},
  {'id': 'kosten', 'h2': 'Was der Unterschied kostet', 'html':
   '<div class="table-scroll"><table class="data"><caption>Preise je Million Token, Standardstufe, Stand 28.12.2026 (USD)</caption>'
   '<thead><tr><th scope="col">Modell</th><th scope="col">Eingabe</th><th scope="col">Ausgabe</th></tr></thead><tbody>'
   '<tr><td class="nw">Mistral Small 4 ' + c(3) + '</td><td>0,15</td><td>0,60</td></tr>'
   '<tr><td class="nw">Ministral 3 (8B) ' + c(3) + '</td><td>0,15</td><td>0,15</td></tr>'
   '<tr><td class="nw">GPT-6 Luna ' + c(4) + '</td><td>0,10</td><td>0,50</td></tr>'
   '<tr><td class="nw">GPT-6.3 Astra ' + c(4) + '</td><td>8,00</td><td>40,00</td></tr>'
   '</tbody></table></div>'
   '<p>Der Preisunterschied ist Faktor 50 und mehr. Er wird aber erst dann zum Vorteil, wenn die Qualität hält. Deshalb gehört zur Modellwahl ein Testset, das aus dem eigenen Betrieb stammt und mindestens die Fälle enthält, die 2026 schiefgegangen sind.</p>'},
  {'id': 'weg', 'h2': 'Der Weg dorthin in fünf Schritten', 'html':
   '<ol class="steps">'
   '<li><b>Aufgabe zerlegen.</b> Große Aufgabe in kleine Schritte, die je eine klare Ausgabe haben.</li>'
   '<li><b>Testset bauen.</b> 200 echte Fälle mit erwartetem Ergebnis, aus dem eigenen Alltag.</li>'
   '<li><b>Klein starten.</b> Das kleinste Modell testen, das die Aufgabe besteht.</li>'
   '<li><b>Nachhelfen.</b> Erst mit Beispielen im Prompt, dann mit Suche über eigene Unterlagen, zuletzt mit Fine-Tuning.</li>'
   '<li><b>Betrieb klären.</b> Wer aktualisiert das Modell, wer prüft nach einem Update, wer darf zurückrollen?</li>'
   '</ol>'
   '<p>Schritt fünf ist der, an dem kleine Modelle scheitern. Ein lokal betriebenes Modell ohne Updateweg ist ein Sicherheitsrisiko mit guter Latenz.</p>'},
 ],
 'faq': [
  {'q': 'Was ist ein Small Language Model?', 'a': 'Eine Abgrenzung über die Größe: meist Modelle mit wenigen Milliarden Parametern, oft für eine Aufgabe oder eine Domäne trainiert. Die Grenze ist nicht genormt, in der Praxis liegt sie grob unter zehn Milliarden Parametern.'},
  {'q': 'Ersetzen kleine Modelle große 2027?', 'a': 'Nein. Gartner erwartet nur, dass sie dreimal so häufig genutzt werden. Große Modelle bleiben für schwierige, offene Aufgaben im Einsatz.'},
  {'q': 'Wann lohnt sich ein lokales Modell?', 'a': 'Wenn Daten das Haus nicht verlassen dürfen, die Latenz zählt und die Aufgabe eng genug ist, dass ein kleines Modell sie sicher besteht. Der Betrieb muss dabei mitgeplant werden.'},
 ],
 'sources': [
  {'title': 'Gartner Predicts by 2027, Organizations Will Use Small, Task-Specific AI Models Three Times More Than General-Purpose Large Language Models', 'publisher': 'Gartner', 'date': '09.04.2025', 'url': 'https://www.gartner.com/en/newsroom/press-releases/2025-04-09-gartner-predicts-by-2027-organizations-will-use-small-task-specific-ai-models-three-times-more-than-general-purpose-large-language-models'},
  {'title': 'State of Open Source on Hugging Face: Fall 2026', 'publisher': 'Hugging Face', 'date': '30.11.2026', 'url': 'https://huggingface.co/blog/huggingface/state-of-os-hf-fall-2026'},
  {'title': 'Mistral AI – Inference Pricing', 'publisher': 'Mistral AI', 'date': 'Stand 28.12.2026', 'url': 'https://docs.mistral.ai/inference/pricing'},
  {'title': 'API-Preise (Pricing)', 'publisher': 'OpenAI', 'date': 'Stand 28.12.2026', 'url': 'https://developers.openai.com/api/docs/pricing'},
 ],
 'related': ['ki-budget-2027', 'open-weight-modelle-2027', 'ki-trends-2027', 'ki-kleinunternehmen-2027'],
 'card_kind': 'Modelle',
 'card_title': 'Small Language Models 2027',
 'card_text': 'Wann klein reicht, was es kostet, wo die Grenze liegt.',
})

PAGES.append({
 'slug': 'open-weight-modelle-2027',
 'title': 'Open-Weight-Modelle 2027: Lücke klein, Fragen offen',
 'kicker': 'Modelle · KI 2027',
 'section': 'Modelle',
 'dek': 'Offene Modelle liegen laut Hugging Face nur noch wenige Monate zurück, bei rund einem Zehntel der Kosten. Was das für Beschaffung, Lizenzen und Betrieb heißt.',
 'keywords': 'Open-Weight-Modelle 2027, offene KI-Modelle, Open Source LLM, Modelllizenzen, chinesische KI-Modelle',
 'minutes': 9,
 'hero_alt': 'Symbolbild: zwei gleich hohe Türme, einer aus offenen Ringen, einer massiv.',
 'hero_caption': 'Eigene Grafik (Redaktion). Offene Gewichte sind keine Nische mehr, sondern eine Beschaffungsfrage.',
 'answer': '<p>Offene Modelle haben 2026 den Anschluss gefunden: Laut Hugging Face liegen die besten offenen Veröffentlichungen nur noch zwei bis fünf Monate hinter geschlossenen Modellen, bei deutlich niedrigeren Tokenpreisen ' + c(1) + '. Der Hub hostet über drei Millionen öffentliche Modelle, und die meisten der beliebtesten offenen Modelle stammen inzwischen aus China, von Qwen, Kimi und DeepSeek ' + c(1) + '. Für Unternehmen verschiebt sich damit die Frage von "offen oder geschlossen" zu "welche Lizenz, welcher Betrieb, welche Prüfung".</p>',
 'tldr': [
  'Offene Modelle liegen laut Hugging Face zwei bis fünf Monate hinter der geschlossenen Spitze, je nach Benchmark ' + c(1) + '.',
  'Beim Preis ist der Abstand größer als bei der Qualität: GLM-5.2 kostete 4,40 Dollar Ausgabe je Million Token gegen 50 Dollar bei Claude Fable 5 ' + c(1) + '.',
  'Die Mehrheit der beliebtesten offenen Modelle kommt aus China, vor allem Qwen, Kimi und DeepSeek ' + c(1) + '.',
  'In der Wissenschaft bleibt die Lücke größer: Auf Terminal-Bench-Science lagen offene Modelle bei 13 Prozent, das beste geschlossene bei 63 Prozent ' + c(1) + '.',
 ],
 'sections': [
  {'id': 'lage', 'h2': 'Die Lage: schnell, billig, mehrheitlich chinesisch', 'html':
   '<p>Hugging Face beschreibt den Wandel in seinem Halbjahresbericht zum offenen Ökosystem. Qwen3.8-27B erreichte mehr als 13.000 Likes im ersten Monat, die schnellste Aufnahme eines Modells überhaupt, und überschritt 18.000 innerhalb von drei Monaten ' + c(1) + '. Insgesamt wächst der Hub auf über drei Millionen öffentliche Modelle, eine Million Datensätze und anderthalb Millionen Spaces.</p>'
   '<p>Wichtiger als die Popularität ist die Herkunft: Die meisten der beliebtesten offenen Modelle stammen von Laboren aus China ' + c(1) + '. Wer offene Gewichte einsetzt, arbeitet 2027 mit hoher Wahrscheinlichkeit mit einem Modell, dessen Entwicklung und Dokumentation überwiegend außerhalb Europas entstanden ist. Das ist keine Wertung, aber ein Punkt für die Beschaffung.</p>'},
  {'id': 'kosten', 'h2': 'Der Preisabstand ist größer als der Qualitätsabstand', 'html':
   '<p>Die Composite-Auswertung von AI World ordnet die führenden offenen Veröffentlichungen je nach Benchmark zwei bis fünf Monate hinter vergleichbaren geschlossenen Modellen ein ' + c(1) + '. Beim Preis liegen die Dinge anders: GLM-5.2 übertraf Claude Fable 5 in einer Design-Auswertung, bei 4,40 Dollar Ausgabepreis je Million Token gegen 50 Dollar ' + c(1) + '. Das ist rund ein Zehntel.</p>'
   '<p>Für Einkäufer heißt das: Der Preisvorteil ist real, aber er verschiebt sich. Wenn ein geschlossenes Modell die Aufgabe in einem Durchgang löst und ein offenes drei Anläufe braucht, ist der Preisvorteil weg. Deshalb zählt wie immer der Preis je abgeschlossenem Vorgang.</p>'},
  {'id': 'grenzen', 'h2': 'Wo offene Modelle weiter hinterherhängen', 'html':
   '<p>Die Lücke ist nicht gleichmäßig. In der Wissenschaft und bei langen Agentenaufgaben bleibt sie deutlich. Im Artificial-Analysis-Index v5 erreichten die stärksten Modelle mit offenen Gewichten 32 Punkte gegen 58 beim besten geschlossenen Modell. Auf Terminal-Bench-Science, der wissenschaftliche Arbeitsabläufe testet, lag das beste offene Modell bei 13 Prozent, das beste geschlossene bei 63 Prozent ' + c(1) + '. Die meisten getesteten offenen Modelle blieben unter zehn Prozent.</p>'
   '<p>Für die Praxis bedeutet das eine klare Arbeitsteilung: offene Modelle für Aufgaben mit klarer Form und vielen Aufrufen, geschlossene Modelle für die Fälle, in denen ein Fehler teuer ist und die Aufgabe offen formuliert ist.</p>'},
  {'id': 'lizenzen', 'h2': 'Lizenzen: der Teil, der im Einkauf landet', 'html':
   '<p>Offene Gewichte sind nicht automatisch frei nutzbar. Drei Klassen sind üblich: permissive Lizenzen wie Apache 2.0, Nutzungsbedingungen mit Einschränkungen und reine Forschungs- oder Testlizenzen. Wer ein Modell produktiv einsetzt, muss die Lizenz lesen, nicht die Modellkarte überfliegen.</p>'
   '<p>Drei Fragen entscheiden die meisten Fälle: Darf das Modell kommerziell genutzt werden? Gibt es eine Grenze bei der Nutzerzahl oder beim Umsatz? Und dürfen abgeleitete Modelle weitergegeben werden? Wer diese drei Fragen nicht beantworten kann, hat die Lizenz nicht geprüft.</p>'},
  {'id': 'beschaffung', 'h2': 'Fünf Prüfpunkte vor dem Einsatz', 'html':
   '<ul class="check">'
   '<li>Lizenz lesen und die drei Kernfragen beantworten: kommerziell, Grenzen, Weitergabe.</li>'
   '<li>Herkunft und Pflege prüfen: Wer veröffentlicht, wie oft gibt es Updates, gibt es Sicherheitsmeldungen?</li>'
   '<li>Betrieb klären: eigene Hardware oder Anbieter, wer aktualisiert, wer rollt zurück?</li>'
   '<li>Testset aus dem eigenen Betrieb, mindestens 200 Fälle, blind bewertet.</li>'
   '<li>Ausstiegsszenario: Wie wird auf ein anderes Modell gewechselt, ohne die Anwendung neu zu bauen?</li>'
   '</ul>'
   '<p>Der letzte Punkt trennt Experimente von Systemen. Wer die Prompts, Werkzeuge und Auswertungen vom Modell entkoppelt, kann wechseln. Wer alles auf ein Modell zuschneidet, zahlt den Wechsel später doppelt.</p>'},
 ],
 'faq': [
  {'q': 'Sind offene Modelle 2027 so gut wie geschlossene?', 'a': 'Bei vielen Aufgaben annähernd, in der Wissenschaft und bei langen Agentenaufgaben deutlich schlechter. Hugging Face beziffert den Rückstand auf zwei bis fünf Monate bei vergleichbaren Benchmarks, mit großen Unterschieden je Aufgabe.'},
  {'q': 'Darf ich ein offenes Modell kommerziell nutzen?', 'a': 'Das hängt von der Lizenz ab. Permissive Lizenzen wie Apache 2.0 erlauben das in der Regel, andere Modelle haben Grenzen bei Umsatz, Nutzerzahl oder Verwendung. Prüfen muss das der Betreiber, nicht der Anbieter.'},
  {'q': 'Warum kommen so viele offene Modelle aus China?', 'a': 'Weil große chinesische Labore ihre Gewichte veröffentlichen und die Community sie schnell aufnimmt. Hugging Face stellt fest, dass die Mehrheit der beliebtesten offenen Modelle 2026 aus China kam.'},
 ],
 'sources': [
  {'title': 'State of Open Source on Hugging Face: Fall 2026', 'publisher': 'Hugging Face', 'date': '30.11.2026', 'url': 'https://huggingface.co/blog/huggingface/state-of-os-hf-fall-2026'},
  {'title': 'Top Strategic Technology Trends for 2027', 'publisher': 'Gartner', 'date': '20.10.2026', 'url': 'https://www.gartner.com/en/articles/top-technology-trends-2027'},
  {'title': 'KI-Boom treibt Rechenzentren in Deutschland – dennoch bauen USA und China Vorsprung aus', 'publisher': 'Bitkom e. V.', 'date': '03.11.2026', 'url': 'https://www.bitkom.org/Presse/Presseinformation/KI-Boom-treibt-Rechenzentren-in-Deutschland'},
 ],
 'related': ['small-language-models-2027', 'ki-budget-2027', 'ki-souveraenitaet-2027', 'ki-trends-2027'],
 'card_kind': 'Modelle',
 'card_title': 'Open-Weight-Modelle 2027',
 'card_text': 'Zwei bis fünf Monate Rückstand, ein Zehntel der Kosten.',
})

PAGES.append({
 'slug': 'ki-rechenzentren-2027',
 'title': 'KI-Rechenzentren 2027: Strom, Standorte, Genehmigungen',
 'kicker': 'Infrastruktur · KI 2027',
 'section': 'Infrastruktur',
 'dek': '23,5 Milliarden Euro Investitionen, 23 Milliarden Kilowattstunden, 5.500 Megawatt Prognose: was der KI-Boom in Deutschland baut und wo es klemmt.',
 'keywords': 'KI Rechenzentren 2027, Rechenzentren Deutschland, Stromverbrauch KI, Rechenzentrumsstandorte, Megawatt KI',
 'minutes': 9,
 'hero_alt': 'Symbolbild: Reihen von Serverschränken, davor eine Stromleitung mit Messanzeige.',
 'hero_caption': 'Eigene Grafik (Redaktion). Kapazität wird in Megawatt verhandelt, nicht in Servern.',
 'answer': '<p>Die Investitionen in deutsche Rechenzentren erreichen 2026 mit 23,5 Milliarden Euro einen Rekord, ein Plus von 57 Prozent ' + c(1) + '. Der Strombedarf liegt bei rund 23 Milliarden Kilowattstunden und soll bis 2030 auf 35 bis 38 Milliarden steigen ' + c(1, 2) + '. Der Ausbau bleibt trotzdem hinter dem politischen Ziel zurück: Die Trendprognose für 2030 liegt bei 5.500 Megawatt, das Ziel bei rund 6.000 ' + c(1) + '.</p>',
 'tldr': [
  'Investitionen 2026: 23,5 Milliarden Euro, plus 57 Prozent gegenüber 15 Milliarden im Vorjahr ' + c(1) + '.',
  'KI- und HPC-Anteil an der IT-Leistung: 20 Prozent 2026, erwartete 36 Prozent 2030 und 55 Prozent 2035 ' + c(1) + '.',
  'Strombedarf: 23 Milliarden Kilowattstunden 2026, 35 bis 38 Milliarden 2030, 56 bis 70 Milliarden 2035 ' + c(1) + '.',
  'Hessen bleibt mit rund 1.200 Megawatt der größte Standort, Brandenburg baut 1.301 Megawatt zusätzlich ' + c(1) + '.',
 ],
 'sections': [
  {'id': 'zahlen', 'h2': 'Die Zahlen hinter dem Ausbau', 'html':
   '<p>In Deutschland stehen gut 2.000 Rechenzentren mit mehr als 100 Kilowatt Anschlussleistung, darunter rund 100 große mit mehr als fünf Megawatt. Die gesamte IT-Anschlussleistung wächst 2026 auf 3.300 Megawatt und soll sich bis 2035 auf rund 9.700 Megawatt fast verdreifachen ' + c(1) + '. Allein die KI-Kapazität steigt von 670 Megawatt auf über 2.100 Megawatt 2030 und 5.300 Megawatt 2035.</p>'
   '<p>Zum Vergleich: Für die USA werden 2035 rund 160 Gigawatt erwartet, für China 90 Gigawatt, für Europa insgesamt 37 Gigawatt ' + c(1) + '. Deutschland ist damit Europas größter Standort und global ein mittlerer.</p>'},
  {'id': 'standorte', 'h2': 'Wo gebaut wird', 'html':
   '<div class="table-scroll"><table class="data"><caption>Rechenzentrumskapazität nach Bundesland (Bitkom-Studie 2026)</caption>'
   '<thead><tr><th scope="col">Region</th><th scope="col">Leistung</th><th scope="col">Besonderheit</th></tr></thead><tbody>'
   '<tr><td class="nw">Hessen</td><td>rund 1.200 MW</td><td>2.000 MW zusätzlich im Bau, Raum Frankfurt-Rhein-Main</td></tr>'
   '<tr><td class="nw">Bayern</td><td>rund 440 MW</td><td>zweitgrößter Standort</td></tr>'
   '<tr><td class="nw">Nordrhein-Westfalen</td><td>rund 390 MW</td><td>450 MW im Bau</td></tr>'
   '<tr><td class="nw">Brandenburg</td><td>rund 104 MW</td><td>1.301 MW im Bau, stärkster Zuwachs</td></tr>'
   '</tbody></table></div>'
   '<p>Für Unternehmen außerhalb dieser Regionen wird Latenz damit zum Auswahlkriterium. Wer Anwendungen mit harten Antwortzeiten betreibt, findet Kapazität zunehmend dort, wo Strom und Fläche verfügbar sind, nicht dort, wo die Belegschaft sitzt.</p>'},
  {'id': 'strom', 'h2': 'Strom, Effizienz und die Grenzen des Netzes', 'html':
   '<p>Der Energiebedarf wächst langsamer als die Rechenleistung, weil die Effizienz steigt. Der durchschnittliche PUE-Wert deutscher Rechenzentren sank von 1,63 im Jahr 2020 auf 1,42 im Jahr 2026. Moderne Server arbeiten bis zu dreimal so energieeffizient wie Systeme aus 2021 ' + c(1) + '. Beim Wasser zeigt der WUE-Wert einen Rückgang von 0,55 im Jahr 2023 auf 0,4 im Jahr 2025.</p>'
   '<p>Trotzdem bleiben Netzanschluss, Flächen und Genehmigungen die Engpässe. Bitkom fordert wettbewerbsfähige Strompreise, einen schnelleren Netzausbau, effizientere Vergabe von Anschlusskapazität und vereinfachte Verfahren ' + c(1) + '. Von den befragten Branchenvertretern halten nur 33 Prozent die Ausbauziele für ausreichend ambitioniert, und nur 20 Prozent erwarten eine rasche Umsetzung ' + c(1) + '.</p>'},
  {'id': 'was-das-fuer-unternehmen-heisst', 'h2': 'Was das für Unternehmen bedeutet', 'html':
   '<ul>'
   '<li><b>Rechenzeit bleibt knapp.</b> Wer 2027 Kapazität braucht, verhandelt über Laufzeiten und Reservierungen, nicht nur über Preise.</li>'
   '<li><b>Region wird Teil der Architektur.</b> Datenresidenz und Latenz zusammenzudenken spart später Umbauten.</li>'
   '<li><b>Strompreis ist ein IT-Thema.</b> Der Anteil der Energiekosten an der Rechnung steigt, während die Tokenpreise fallen.</li>'
   '<li><b>Kleine Modelle passen zur Infrastruktur.</b> 68 Prozent der Befragten erwarten, dass in Deutschland vor allem kleinere KI-Modelle trainiert werden ' + c(1) + '. Für Anwender heißt das: Der Wettbewerb um die größten Modelle findet woanders statt.</li>'
   '</ul>'},
 ],
 'faq': [
  {'q': 'Wie viel Strom verbrauchen Rechenzentren in Deutschland?', 'a': 'Rund 23 Milliarden Kilowattstunden im Jahr 2026. Bitkom erwartet 35 bis 38 Milliarden bis 2030 und 56 bis 70 Milliarden bis 2035.'},
  {'q': 'Wie viel Rechenzentrumskapazität hat Deutschland?', 'a': '2026 rund 3.300 Megawatt IT-Anschlussleistung. Für 2030 erwartet die Trendprognose 5.500 Megawatt, das politische Ziel liegt bei rund 6.000.'},
  {'q': 'Wird der Ausbau langsamer?', 'a': 'Er wächst, bleibt aber hinter dem Ziel zurück. Als Engpässe gelten Netzanschluss, Flächen, Strompreise und Genehmigungsverfahren.'},
 ],
 'sources': [
  {'title': 'KI-Boom treibt Rechenzentren in Deutschland – dennoch bauen USA und China Vorsprung aus', 'publisher': 'Bitkom e. V.', 'date': '03.11.2026', 'url': 'https://www.bitkom.org/Presse/Presseinformation/KI-Boom-treibt-Rechenzentren-in-Deutschland'},
  {'title': 'Bitkom erwartet 2027 sprunghaften Anstieg der KI-Investitionen in Deutschland', 'publisher': 'Reuters über onvista', 'date': '30.12.2026', 'url': 'https://www.onvista.de/news/2026/12-30-bitkom-erwartet-2027-sprunghaften-anstieg-der-ki-investitionen-in-deutschland-0-20-26598233'},
  {'title': '28,7 Milliarden Euro für KI: Deutscher Markt wächst um 48 Prozent', 'publisher': 'Bitkom e. V.', 'date': '22.09.2026', 'url': 'https://www.bitkom.org/Presse/Presseinformation/Deutscher-KI-Markt-waechst-um-48-Prozent'},
 ],
 'related': ['ki-investitionen-2027', 'ki-souveraenitaet-2027', 'ki-trends-2027', 'open-weight-modelle-2027'],
 'card_kind': 'Infrastruktur',
 'card_title': 'KI-Rechenzentren 2027',
 'card_text': '23,5 Milliarden Euro, 23 Milliarden Kilowattstunden, 5.500 Megawatt.',
})

PAGES.append({
 'slug': 'ki-arbeitsmarkt-2027',
 'title': 'KI und Arbeitsmarkt 2027: Was Studien wirklich zeigen',
 'kicker': 'Arbeit · KI 2027',
 'section': 'Arbeit',
 'dek': 'Das IAB findet keinen Beschäftigungseinbruch durch KI, aber ein Warnsignal bei Berufseinsteigern. Was die Zahlen tragen und welche Schlüsse zu weit gehen.',
 'keywords': 'KI Arbeitsmarkt 2027, KI Jobs Deutschland, IAB Studie KI, KI Berufseinsteiger, KI Beschäftigung',
 'minutes': 8,
 'hero_alt': 'Symbolbild: zwei Kurven, die sich kreuzen, daneben eine dritte, die flach bleibt.',
 'hero_caption': 'Eigene Grafik (Redaktion). Die Kurven laufen je nach Altersgruppe auseinander.',
 'answer': '<p>Das Institut für Arbeitsmarkt- und Berufsforschung findet für Deutschland bisher keinen Beschäftigungseinbruch durch KI. In Berufen mit hoher KI-Betroffenheit wuchs die Vollzeitbeschäftigung seit 2022 sogar stärker als in weniger betroffenen Berufen. Ein Warnsignal zeigt sich bei den 20- bis 29-Jährigen: Dort ging die Beschäftigung in stark betroffenen Berufen um 1,2 Prozentpunkte stärker zurück, statistisch allerdings nicht signifikant ' + c(1) + '.</p>',
 'tldr': [
  'Kein flächendeckender Abbau: In KI-Berufen wuchs die Vollzeitbeschäftigung bei den 30- bis 39-Jährigen um fast 6 Prozentpunkte stärker als in weniger betroffenen Berufen ' + c(1) + '.',
  'Bei den 20- bis 29-Jährigen zeigt sich ein negativer Zusammenhang von 1,2 Prozentpunkten, der über die Zeit stärker wird, aber nicht signifikant ist ' + c(1) + '.',
  'Die Konjunktur erklärt mehr als die Technik: In schwächelnden Sektoren ging die Beschäftigung junger Menschen zwischen 2022 und 2025 um 4,2 Prozent zurück ' + c(1) + '.',
  'Das IW Köln findet bisher keinen Nachteil auf dem Arbeitsmarkt durch hohe KI-Nähe des Berufs ' + c(3) + '.',
 ],
 'sections': [
  {'id': 'befund', 'h2': 'Der Befund in einem Absatz', 'html':
   '<p>Das IAB hat die Entwicklung der Vollzeitbeschäftigung in Berufen mit hoher und niedriger KI-Betroffenheit seit 2022 verglichen. Ergebnis: In stark betroffenen Berufen war das Wachstum bei den 30- bis 39-Jährigen um fast sechs Prozentpunkte und bei den 40- bis 64-Jährigen um rund fünf Prozentpunkte höher als in weniger betroffenen Berufen ' + c(1) + '. Ein allgemeiner Einbruch lässt sich daraus nicht ableiten.</p>'
   '<p>Das IW Köln kommt in einem eigenen Kurzbericht zum selben Schluss: Eine hohe KI-Nähe des Berufs war bisher kein Nachteil auf dem Arbeitsmarkt ' + c(3) + '. Zwei unabhängige Institute, zwei ähnliche Befunde.</p>'},
  {'id': 'altersgruppen', 'h2': 'Wo es doch weh tut', 'html':
   '<div class="table-scroll"><table class="data"><caption>Vollzeitbeschäftigung in KI-Berufen gegenüber weniger betroffenen Berufen (IAB, 2022 bis 2025)</caption>'
   '<thead><tr><th scope="col">Altersgruppe</th><th scope="col">Unterschied</th><th scope="col">Einordnung</th></tr></thead><tbody>'
   '<tr><td class="nw">30 bis 39 Jahre</td><td>fast +6 Prozentpunkte</td><td>KI-Berufe wachsen deutlich stärker</td></tr>'
   '<tr><td class="nw">40 bis 64 Jahre</td><td>rund +5 Prozentpunkte</td><td>ebenfalls stärkeres Wachstum</td></tr>'
   '<tr><td class="nw">20 bis 29 Jahre</td><td>−1,2 Prozentpunkte</td><td>negativ, aber nicht signifikant, über die Zeit stärker werdend</td></tr>'
   '</tbody></table></div>'
   '<p>Die Autoren betonen, dass eine höhere KI-Betroffenheit nicht zwingend eine schwächere Beschäftigungsentwicklung bedeutet. Der Zusammenhang bei jungen Beschäftigten sei statistisch nicht signifikant, verstärke sich aber über die Zeit ' + c(1) + '. Ein Warnsignal sehen sie im Verarbeitenden Gewerbe und in nicht akademisch geprägten Berufen.</p>'},
  {'id': 'konjunktur', 'h2': 'Die Konjunktur erklärt mehr als die Technik', 'html':
   '<p>Die wichtigste Zahl der Studie ist keine KI-Zahl: In wirtschaftlich schwächelnden Sektoren ging die Beschäftigung junger Menschen zwischen 2022 und 2025 um 4,2 Prozent zurück ' + c(1) + '. Die Wirtschaftsschwäche hat laut IAB deutlich mehr zum Rückgang beigetragen als die Technik. Wer aus der Beschäftigungsstatistik eine KI-Folge macht, übersieht diesen Teil.</p>'
   '<p>Für 2027 heißt das: Die Arbeitsmarktfrage wird weniger davon abhängen, wie gut Modelle werden, als davon, wie sich Auftragslage und Zinsen entwickeln. KI verschiebt die Aufgaben, nicht die Zahl der Aufträge.</p>'},
  {'id': 'was-feht', 'h2': 'Was die Studien nicht zeigen', 'html':
   '<p>Drei Dinge lassen sich aus den Zahlen nicht ableiten. Erstens keine Prognose: Beide Institute beschreiben die Vergangenheit bis 2025, nicht die Zukunft. Zweitens keine Kausalität: Dass ein Beruf KI-nah ist, heißt nicht, dass KI die Beschäftigung verändert hat. Drittens keine Aussage über Aufgaben: Die Statistik zählt Stellen, nicht Tätigkeiten.</p>'
   '<p>Wer 2027 Personal plant, sollte deshalb auf Aufgaben schauen. Wo ein Modell einen Teilschritt übernimmt, entsteht selten eine ganze Stelle weniger, sondern eine andere Stelle: weniger Erfassung, mehr Prüfung, mehr Kommunikation.</p>'},
  {'id': 'unternehmen', 'h2': 'Was Unternehmen 2027 tun können', 'html':
   '<ul class="check">'
   '<li>Berufseinsteiger nicht allein lassen: Die Fälle, in denen KI-Nähe negativ wirkt, betreffen junge Beschäftigte in Routinetätigkeiten.</li>'
   '<li>Aufgaben statt Stellen beschreiben: Welche Schritte übernimmt das Modell, welche bleiben, welche kommen hinzu?</li>'
   '<li>Weiterbildung mit Bezug zum Arbeitsplatz, nicht als allgemeiner Kurs.</li>'
   '<li>Fehlerkultur: Wer einen Modellfehler meldet, sollte nicht der Leidtragende sein.</li>'
   '</ul>'},
 ],
 'faq': [
  {'q': 'Vernichtet KI 2027 Arbeitsplätze in Deutschland?', 'a': 'Die vorliegenden Studien zeigen für die Jahre bis 2025 keinen allgemeinen Abbau. Das IAB findet bei Berufseinsteigern ein negatives, aber statistisch nicht signifikantes Signal. Prognosen für 2027 lassen sich daraus nicht ableiten.'},
  {'q': 'Welche Berufe sind besonders betroffen?', 'a': 'Berufe mit vielen Routineaufgaben und hohem Textanteil. Das IAB sieht Warnsignale im Verarbeitenden Gewerbe und in nicht akademisch geprägten Berufen, nicht nur bei Akademikern.'},
  {'q': 'Was bedeutet KI-Nähe eines Berufs?', 'a': 'Der Anteil der Tätigkeiten, die ein Sprachmodell theoretisch unterstützen könnte. Hohe KI-Nähe heißt nicht automatisch weniger Beschäftigung, wie das IW Köln zeigt.'},
 ],
 'sources': [
  {'title': 'KI bisher kein Jobkiller, aber Berufseinsteiger zunehmend betroffen (Presseinformation)', 'publisher': 'IAB', 'date': '13.10.2026', 'url': 'https://iab.de/presseinfo/ki-bisher-kein-jobkiller-aber-berufseinsteiger-zunehmend-betroffen/'},
  {'title': 'KI als Jobkiller für Berufseinsteiger? Entwarnung mit Vorbehalt', 'publisher': 'IAB-Forum', 'date': 'Oktober 2026', 'url': 'https://iab-forum.de/ki-als-jobkiller-fuer-berufseinsteiger-entwarnung-mit-vorbehalt/'},
  {'title': 'KI-Nähe des Berufs bisher kein Nachteil auf dem Arbeitsmarkt (IW-Kurzbericht)', 'publisher': 'Institut der deutschen Wirtschaft', 'date': '2026', 'url': 'https://www.iwkoeln.de/fileadmin/user_upload/Studien/Kurzberichte/PDF/2026/IW-Kurzbericht_2026-KI-N%C3%A4he-und-Arbeitslosigkeit.pdf'},
  {'title': 'Bitkom erwartet 2027 sprunghaften Anstieg der KI-Investitionen in Deutschland', 'publisher': 'Reuters über onvista', 'date': '30.12.2026', 'url': 'https://www.onvista.de/news/2026/12-30-bitkom-erwartet-2027-sprunghaften-anstieg-der-ki-investitionen-in-deutschland-0-20-26598233'},
 ],
 'related': ['ki-im-handwerk-2027', 'ki-kleinunternehmen-2027', 'ki-trends-2027', 'ki-governance-2027'],
 'card_kind': 'Arbeit',
 'card_title': 'KI und Arbeitsmarkt 2027',
 'card_text': 'Kein Jobkiller, aber ein Warnsignal bei Berufseinsteigern.',
})

PAGES.append({
 'slug': 'ki-im-handwerk-2027',
 'title': 'KI im Handwerk 2027: Vier Prozent sind erst der Anfang',
 'kicker': 'Branche · KI 2027',
 'section': 'Branche',
 'dek': 'Nur vier Prozent der Handwerksbetriebe nutzen KI, 84 Prozent sehen darin kein Thema. Was die Bitkom-Studie zeigt und wo der Einstieg 2027 realistisch ist.',
 'keywords': 'KI im Handwerk 2027, Handwerk künstliche Intelligenz, KI Handwerksbetrieb, Bitkom Handwerk Studie',
 'minutes': 8,
 'hero_alt': 'Symbolbild: Werkzeuge auf einer Werkbank, eines davon mit leuchtendem Display.',
 'hero_caption': 'Eigene Grafik (Redaktion). Im Handwerk entscheidet die Werkbank, nicht das Modell.',
 'answer': '<p>Nach der Bitkom-Studie zum Handwerk setzen vier Prozent der Betriebe KI ein, neun Prozent planen es, und 84 Prozent sagen, es sei kein Thema ' + c(1) + '. Gleichzeitig erwarten 33 Prozent, dass KI die Geschäftsmodelle im Handwerk komplett verändern wird, und 35 Prozent sehen einen Wettbewerbsvorteil für Betriebe, die früh einsteigen ' + c(1) + '. Die Lücke zwischen Erwartung und Nutzung ist damit größer als in fast jeder anderen Branche.</p>',
 'tldr': [
  '4 Prozent nutzen KI, 9 Prozent planen sie, 84 Prozent halten sie für kein Thema ' + c(1) + '.',
  '29 Prozent sagen, sie haben Mitarbeitende, die mit KI umgehen können ' + c(1) + '.',
  '41 Prozent erwarten, dass KI zu Stellenabbau im eigenen Betrieb führt ' + c(1) + '.',
  'Grundlage ist eine telefonische Befragung von 504 Handwerksunternehmen ' + c(1) + '.',
 ],
 'sections': [
  {'id': 'befund', 'h2': 'Was die Studie zeigt', 'html':
   '<div class="table-scroll"><table class="data"><caption>KI im Handwerk: Einstellung und Nutzung (Bitkom, 504 Betriebe)</caption>'
   '<thead><tr><th scope="col">Aussage</th><th scope="col">Zustimmung</th></tr></thead><tbody>'
   '<tr><td class="nw">KI im Einsatz</td><td>4 %</td></tr>'
   '<tr><td class="nw">KI geplant</td><td>9 %</td></tr>'
   '<tr><td class="nw">KI ist kein Thema</td><td>84 %</td></tr>'
   '<tr><td class="nw">KI verändert Geschäftsmodelle komplett</td><td>33 %</td></tr>'
   '<tr><td class="nw">Frühe Einsteiger haben Wettbewerbsvorteil</td><td>35 %</td></tr>'
   '<tr><td class="nw">Mitarbeitende können mit KI umgehen</td><td>29 %</td></tr>'
   '<tr><td class="nw">KI führt zu Stellenabbau im eigenen Betrieb</td><td>41 %</td></tr>'
   '</tbody></table></div>'
   '<p>Die Zahlen passen nicht recht zusammen, und genau das ist der Befund: Eine Branche erwartet Veränderung, sieht Vorteile, hat aber weder Werkzeuge noch Personal dafür. Wer 2027 im Handwerk etwas einführt, hat weniger Konkurrenz als in jedem Büroberuf.</p>'},
  {'id': 'wo-es-passt', 'h2': 'Wo KI im Betrieb wirklich hilft', 'html':
   '<p>Handwerksbetriebe haben drei Arten von Textarbeit, die sich lohnt: Angebote schreiben, Anfragen beantworten, Unterlagen sortieren. Dazu kommen Planung und Nachkalkulation. Alles andere ist Spielerei.</p>'
   '<ul>'
   '<li><b>Angebot aus dem Aufmaß:</b> Aus Stichpunkten und Fotos ein Angebot mit Positionen und Preisen vorbereiten. Der Meister prüft und gibt frei.</li>'
   '<li><b>Anfragen:</b> Standardfragen zu Terminen, Preisen und Leistungen beantworten, mit Übergabe an einen Menschen bei Unklarheit.</li>'
   '<li><b>Unterlagen:</b> Lieferscheine, Rechnungen und Prüfprotokolle in die richtigen Ordner und Felder bringen.</li>'
   '<li><b>Nachkalkulation:</b> Ist-Zeiten mit Angebotswerten vergleichen und Abweichungen benennen.</li>'
   '</ul>'
   '<p>In allen vier Fällen bleibt die Entscheidung beim Betrieb. Das ist keine Einschränkung, sondern der Grund, warum es im Handwerk überhaupt funktioniert.</p>'},
  {'id': 'einstieg', 'h2': 'Der realistische Einstieg', 'html':
   '<ol class="steps">'
   '<li><b>Eine Aufgabe wählen.</b> Nicht drei. Die, die am häufigsten vorkommt und am meisten Zeit kostet.</li>'
   '<li><b>Zwei Wochen mitschreiben.</b> Wie oft, wie lange, mit welchem Ergebnis. Ohne diese Zahlen ist der Nutzen nicht belegbar.</li>'
   '<li><b>Kleines Modell, feste Regeln.</b> Für Angebotstexte und Antworten reichen kleine Modelle, oft in einem Standardwerkzeug.</li>'
   '<li><b>Freigabe einbauen.</b> Jedes Ergebnis geht an einen Menschen, bevor es das Haus verlässt.</li>'
   '<li><b>Nach vier Wochen messen.</b> Zeit je Vorgang, Nacharbeit, Beschwerden. Dann entscheiden, ob es bleibt.</li>'
   '</ol>'
   '<p>Wichtig ist Punkt zwei. Handwerksbetriebe kennen ihre Zeitverluste, aber selten in Zahlen. Wer sie einmal erfasst, kann später auch mit der Bank, dem Steuerberater oder der Kammer über Investitionen reden.</p>'},
  {'id': 'huerden', 'h2': 'Was im Weg steht', 'html':
   '<p>Die Bitkom-Studie nennt Zeitmangel, Kosten und Unsicherheit im Umgang mit neuen Technologien als Hürden ' + c(1) + '. Dazu kommt ein Punkt, der selten offen angesprochen wird: 41 Prozent erwarten, dass KI zu Stellenabbau führt ' + c(1) + '. Wer diese Sorge ignoriert, bekommt keine Mitwirkung.</p>'
   '<p>Der Zentralverband des Deutschen Handwerks bündelt seine Hinweise zum Einsatz unter dem Stichwort Unternehmensführung, von der Betriebsorganisation bis zur Kundenkommunikation ' + c(3) + '. Der praktikable Umgang ist, den Nutzen zuerst bei der Verwaltung zu suchen, nicht bei der Montage. Wer die Angebotserstellung beschleunigt, gewinnt Zeit für die Baustelle. Das ist für die Belegschaft nachvollziehbarer als jede Grundsatzrede über Produktivität.</p>'},
 ],
 'faq': [
  {'q': 'Wie viele Handwerksbetriebe nutzen KI?', 'a': 'Laut Bitkom-Studie 2026 vier Prozent. Neun Prozent planen den Einsatz, 84 Prozent sagen, KI sei kein Thema.'},
  {'q': 'Was kostet KI im Handwerk?', 'a': 'Für Standardwerkzeuge meist ein Abo im zweistelligen Eurobereich pro Monat und Nutzer. Teuer wird die Anbindung an vorhandene Software und die Zeit für die Einführung.'},
  {'q': 'Braucht ein kleiner Betrieb dafür eine Agentur?', 'a': 'Für die ersten Schritte nicht. Sinnvoll wird externe Hilfe, wenn Daten aus mehreren Systemen zusammenkommen oder eine eigene Anwendung entstehen soll.'},
 ],
 'sources': [
  {'title': 'Digitalisierung des Handwerks: Studienbericht 2026', 'publisher': 'Bitkom e. V.', 'date': '2026', 'url': 'https://www.bitkom.org/sites/main/files/2026-01/bitkom-studienbericht-handwerk.pdf'},
  {'title': 'KI-Boom treibt Rechenzentren in Deutschland – dennoch bauen USA und China Vorsprung aus', 'publisher': 'Bitkom e. V.', 'date': '03.11.2026', 'url': 'https://www.bitkom.org/Presse/Presseinformation/KI-Boom-treibt-Rechenzentren-in-Deutschland'},
  {'title': 'KI im Handwerk – Unternehmensführung im Handwerk', 'publisher': 'Zentralverband des Deutschen Handwerks', 'date': 'abgerufen 31.12.2026', 'url': 'https://uih.zdh.de/modernes-handwerk/ki-im-handwerk/'},
 ],
 'related': ['ki-kleinunternehmen-2027', 'ki-foerderung-2027', 'small-language-models-2027', 'ki-richtlinie-vorlage'],
 'card_kind': 'Branche',
 'card_title': 'KI im Handwerk 2027',
 'card_text': 'Vier Prozent nutzen KI, 84 Prozent sehen kein Thema.',
})

PAGES.append({
 'slug': 'ki-kleinunternehmen-2027',
 'title': 'KI für kleine Betriebe 2027: Was unter 20 Mitarbeitenden geht',
 'kicker': 'Praxis · KI 2027',
 'section': 'Praxis',
 'dek': 'Kleine Betriebe brauchen keine KI-Strategie, sondern eine Aufgabe. Was 2027 mit wenig Budget funktioniert, was nicht und wo Förderung wirklich hilft.',
 'keywords': 'KI für kleine Unternehmen 2027, KI Kleinbetrieb, KI KMU Einstieg, KI Kosten kleine Firma',
 'minutes': 8,
 'hero_alt': 'Symbolbild: ein kleiner Tresen mit Kasse, daneben ein Laptop mit offenem Dokument.',
 'hero_caption': 'Eigene Grafik (Redaktion). Kleine Betriebe gewinnen dort, wo Textarbeit anfällt.',
 'answer': '<p>Für Betriebe unter 20 Mitarbeitenden ist KI 2027 kein Strategieprojekt, sondern eine Aufgabe: Angebote, Antworten, Unterlagen. Ein Standardwerkzeug mit Abo, eine feste Freigabe durch einen Menschen und eine gemessene Zeitersparnis reichen als Einstieg. Was nicht funktioniert, ist ein großes Projekt mit vielen Schnittstellen, bevor die erste Aufgabe belegt ist.</p>',
 'tldr': [
  'Erste Aufgabe wählen, Zeit zwei Wochen mitschreiben, dann erst Werkzeug aussuchen.',
  'Kleine Modelle und Standardwerkzeuge decken die meisten Fälle ab und kosten im Monat weniger als eine Stunde Handwerkerlohn.',
  'Förderung ist 2027 vor allem Beratung: BAFA-Beratung, Forschungszulage, KfW-Kredit ' + c(2) + '.',
  '84 Prozent der Handwerksbetriebe halten KI für kein Thema – der Wettbewerbsvorteil liegt deshalb bei denen, die anfangen ' + c(3) + '.',
 ],
 'sections': [
  {'id': 'drei-faelle', 'h2': 'Drei Fälle, die fast immer passen', 'html':
   '<p>In kleinen Betrieben lohnt sich KI dort, wo regelmäßig Text entsteht und niemand dafür Zeit hat. Drei Beispiele, die ohne eigene Entwicklung funktionieren:</p>'
   '<ul>'
   '<li><b>Angebot und Kostenschätzung:</b> aus Notizen ein Angebot formulieren, Positionen aus einer Preisliste ziehen, der Inhaber prüft.</li>'
   '<li><b>Kundenkommunikation:</b> Standardantworten zu Terminen, Preisen, Öffnungszeiten, mit Übergabe bei Sonderfällen.</li>'
   '<li><b>Belege und Post:</b> Rechnungen und Lieferscheine in Felder überführen, damit die Buchhaltung sie nur noch bestätigt.</li>'
   '</ul>'
   '<p>Alle drei haben gemeinsam: Es gibt ein sichtbares Ergebnis, eine Person, die freigibt, und eine messbare Zeit vorher und nachher.</p>'},
  {'id': 'kosten', 'h2': 'Was das kostet', 'html':
   '<p>Ein Standardwerkzeug kostet je Nutzer meist zwischen 20 und 40 Euro im Monat. Ein kleiner API-Zugang für eigene Automatisierungen liegt bei einigen Euro pro Monat, solange das Aufkommen klein bleibt. Selbst ein Flaggschiff-Modell bleibt bei 20.000 Anfragen im Monat im unteren dreistelligen Eurobereich ' + c(1) + '. Der eigentliche Aufwand ist nicht der Tokenpreis, sondern die Zeit für Einrichtung und Prüfung.</p>'
   '<div class="table-scroll"><table class="data"><caption>Kostenrahmen für einen Betrieb mit fünf Mitarbeitenden (eigene Schätzung, ohne Förderung)</caption>'
   '<thead><tr><th scope="col">Posten</th><th scope="col">monatlich</th></tr></thead><tbody>'
   '<tr><td class="nw">Werkzeug für zwei Nutzer</td><td>40 bis 80 €</td></tr>'
   '<tr><td class="nw">API für eine Automatisierung</td><td>5 bis 60 €</td></tr>'
   '<tr><td class="nw">Zeit für Einrichtung und Prüfung</td><td>4 bis 8 Stunden im ersten Monat</td></tr>'
   '</tbody></table></div>'},
  {'id': 'foerderung', 'h2': 'Wo Förderung wirklich hilft', 'html':
   '<p>Für den Kauf einer Lizenz gibt es 2027 kaum Zuschüsse. Gefördert werden Beratung und Entwicklung: die BAFA-Beratung mit 50 Prozent, höchstens 1.750 Euro, die Forschungszulage für echte Entwicklung und der KfW-Kredit 511/512 mit Zuschussanteil ' + c(2) + '. Wichtig ist die Reihenfolge: erst Antrag, dann Auftrag. Wer vorher unterschreibt, verliert den Zuschuss.</p>'
   '<p>Für einen kleinen Betrieb ist die BAFA-Beratung der praktikabelste Weg, weil sie auch die Frage bezahlt, welche Aufgabe sich lohnt. Details stehen im Schwerpunkt zur Förderung.</p>'},
  {'id': 'fehler', 'h2': 'Vier Fehler, die kleine Betriebe teuer bezahlen', 'html':
   '<ul>'
   '<li><b>Zu groß anfangen.</b> Ein Projekt mit drei Schnittstellen scheitert, bevor der erste Nutzen sichtbar ist.</li>'
   '<li><b>Keine Freigabe.</b> Alles, was das Haus verlässt, muss ein Mensch gesehen haben.</li>'
   '<li><b>Keine Messung.</b> Ohne Vorher-Nachher-Zahlen lässt sich weder der Nutzen noch die nächste Investition begründen.</li>'
   '<li><b>Keine Regeln.</b> Wer Kundendaten in ein privates Konto kopiert, haftet im Zweifel selbst. Eine halbe Seite Richtlinie reicht als Anfang.</li>'
   '</ul>'},
 ],
 'faq': [
  {'q': 'Brauche ich als kleiner Betrieb eine KI-Strategie?', 'a': 'Nein. Eine Aufgabe, ein Werkzeug, eine Freigabe und eine Messung reichen für den Anfang. Eine Strategie ist sinnvoll, wenn mehrere Aufgaben laufen.'},
  {'q': 'Welche Förderung passt zu einem kleinen Betrieb?', 'a': 'Meist die BAFA-Beratung, weil sie die Auswahl der Aufgabe mitfinanziert. Für Entwicklung kommt die Forschungszulage in Frage, für größere Vorhaben der KfW-Kredit 511/512.'},
  {'q': 'Was kostet der Einstieg im Monat?', 'a': 'Für zwei Nutzer und eine kleine Automatisierung realistisch 50 bis 150 Euro monatlich, plus Zeit für Einrichtung und Prüfung im ersten Monat.'},
 ],
 'sources': [
  {'title': 'API-Preise (Pricing)', 'publisher': 'OpenAI', 'date': 'Stand 28.12.2026', 'url': 'https://developers.openai.com/api/docs/pricing'},
  {'title': 'Unternehmensberatung – Förderung von Unternehmensberatungen für KMU', 'publisher': 'BAFA', 'date': 'abgerufen 31.12.2026', 'url': 'https://www.bafa.de/DE/Wirtschaft/Beratung_Finanzierung/Unternehmensberatung/unternehmensberatung_node.html'},
  {'title': 'Digitalisierung des Handwerks: Studienbericht 2026', 'publisher': 'Bitkom e. V.', 'date': '2026', 'url': 'https://www.bitkom.org/sites/main/files/2026-01/bitkom-studienbericht-handwerk.pdf'},
 ],
 'related': ['ki-foerderung-2027', 'ki-im-handwerk-2027', 'ki-richtlinie-vorlage', 'small-language-models-2027'],
 'card_kind': 'Praxis',
 'card_title': 'KI für kleine Betriebe',
 'card_text': 'Was unter 20 Mitarbeitenden wirklich funktioniert.',
})

PAGES.append({
 'slug': 'ki-foerderung-2027',
 'title': 'KI-Förderung 2027: Was offen ist und was beendet wurde',
 'kicker': 'Geld · KI 2027',
 'section': 'Förderung',
 'dek': 'BAFA-Beratung, Forschungszulage, KfW-Kredit: was 2027 für KI noch gefördert wird, welche Programme beendet sind und welche Reihenfolge den Zuschuss rettet.',
 'keywords': 'KI-Förderung 2027, KI Zuschuss Unternehmen, BAFA Beratung, Forschungszulage KI, KfW 511 Digitalisierung',
 'minutes': 9,
 'hero_alt': 'Symbolbild: ein Formular mit Stempel, daneben ein Stapel Anträge.',
 'hero_caption': 'Eigene Grafik (Redaktion). Erst der Antrag, dann der Auftrag.',
 'answer': '<p>Für den normalen Kauf von KI-Software gibt es 2027 in Deutschland kaum noch Zuschüsse. Gefördert werden Beratung, Entwicklung und Digitalisierung: BAFA-Beratung mit 50 Prozent, höchstens 1.750 Euro, die Forschungszulage für echte Entwicklung und der KfW-Kredit 511/512 mit Zuschussanteil ' + c(1, 2, 4) + '. Mehrere bekannte Programme sind beendet oder ausgesetzt. Die wichtigste Regel bleibt: erst der Antrag, dann der Auftrag.</p>',
 'tldr': [
  'BAFA-Beratung: 50 Prozent, höchstens 1.750 Euro; in strukturschwachen Regionen 80 Prozent, höchstens 2.800 Euro ' + c(4) + '.',
  'Die BAFA-Richtlinie gilt mit geänderten Bedingungen bis 31. Dezember 2028, ab 2027 mit ELSTER oder BundID ' + c(1, 4) + '.',
  'Forschungszulage: 25 Prozent, für KMU auf Antrag 35 Prozent – aber nur für Entwicklung, nicht für den Kauf ' + c(4) + '.',
  'Beendet oder ausgesetzt: go-digital, Digital Jetzt, ZIM (seit 7. Juli 2026 ausgesetzt), Digitalisierungsprämie Plus in Baden-Württemberg ' + c(4) + '.',
 ],
 'sections': [
  {'id': 'offen', 'h2': 'Diese Programme sind 2027 offen', 'html':
   '<div class="table-scroll"><table class="data"><caption>KI-nahe Förderung in Deutschland, Stand 13. Dezember 2026</caption>'
   '<thead><tr><th scope="col">Programm</th><th scope="col">Was es gibt</th><th scope="col">Wofür</th></tr></thead><tbody>'
   '<tr><td class="nw">BAFA-Beratung ' + c(1) + '</td><td>50 %, max. 1.750 €; 80 %, max. 2.800 € in strukturschwachen Regionen</td><td>Beratung, keine Umsetzung</td></tr>'
   '<tr><td class="nw">Forschungszulage</td><td>25 %, für KMU auf Antrag 35 %</td><td>echte Entwicklung</td></tr>'
   '<tr><td class="nw">KfW-Kredit 511/512 ' + c(2) + '</td><td>Kredit plus 3 oder 5 % Zuschuss, max. 200.000 €</td><td>Digitalisierung und KI</td></tr>'
   '<tr><td class="nw">INQA-Coaching</td><td>80 % für bis zu 12 Tage</td><td>Begleitung von Veränderung</td></tr>'
   '</tbody></table></div>'
   '<p>Wichtig beim KfW-Kredit: Die höchste Stufe für KI setzt voraus, dass die KI in die Wertschöpfung eingebunden ist und mit eigenen Daten arbeitet. Standardsoftware mit eingebauter KI zählt nicht ' + c(4) + '. Der Antrag läuft über die Hausbank.</p>'},
  {'id': 'beendet', 'h2': 'Diese Programme sind beendet oder ausgesetzt', 'html':
   '<p>Viele Förderseiten im Netz werben noch mit Programmen, die es nicht mehr gibt. Nach einer Übersicht mit Stand 13. Dezember 2026 betrifft das unter anderem: go-digital (Ende 2024 ausgelaufen), Digital Jetzt (Anträge nur bis Ende 2023), ZIM (seit 7. Juli 2026 ausgesetzt, Ausnahme internationale Projekte), die Digitalisierungsprämie Plus in Baden-Württemberg (am 30. November 2026 beendet) und MID-Digitale Prozesse in Nordrhein-Westfalen (Aufruf 2026 geschlossen) ' + c(4) + '. Bei ZIM wird eine Wiederaufnahme Anfang 2027 angestrebt, ein Termin steht nicht fest.</p>'
   '<p>Wer mit einem dieser Programme plant, plant mit Geld, das nicht kommt. Vor jedem Antrag lohnt ein Blick auf die Seite des Programms selbst, nicht auf die Zusammenfassung eines Beraters.</p>'},
  {'id': 'laender', 'h2': 'Länderprogramme, die 2027 noch laufen', 'html':
   '<p>Bayern hat mit dem Digitalbonus einen direkten Zuschuss: bis zu 50 Prozent, im Standard höchstens 7.500 Euro, in der Plus-Variante höchstens 30.000 Euro. Das Programm läuft bis 31. Dezember 2027 und richtet sich an gewerbliche Unternehmen mit weniger als 50 Beschäftigten; freie Berufe sind ausgeschlossen. Anträge sind monatlich nur in einem Kontingent möglich ' + c(3, 4) + '.</p>'
   '<p>Nordrhein-Westfalen fördert über MID-Digitalisierung mit 50 Prozent und höchstens 15.000 Euro, seit 2026 nur noch für neue digitale Produkte, nicht für interne Abläufe ' + c(4) + '. In Baden-Württemberg bleibt nach dem Ende der Digitalisierungsprämie vor allem die Digitalisierungsfinanzierung der L-Bank mit Tilgungszuschuss ' + c(4) + '.</p>'},
  {'id': 'reihenfolge', 'h2': 'Die Reihenfolge, die den Zuschuss rettet', 'html':
   '<ol class="steps">'
   '<li><b>Vorhaben beschreiben.</b> Eine Seite: Ausgangslage, Maßnahme, erwartetes Ergebnis, Kosten.</li>'
   '<li><b>Programm prüfen.</b> Ob es das Programm noch gibt, ob das Vorhaben passt, ob die Frist reicht.</li>'
   '<li><b>Antrag stellen.</b> Vor jedem Vertrag, vor jeder Bestellung, vor jedem Beginn.</li>'
   '<li><b>Bewilligung abwarten.</b> Wer vorher unterschreibt, verliert den Zuschuss in der Regel.</li>'
   '<li><b>Nachweis führen.</b> Rechnungen, Berichte, Stunden. Die Prüfung kommt später.</li>'
   '</ol>'
   '<p>Der vierte Punkt ist der, an dem die meisten Vorhaben scheitern. Gerade bei Beratungsförderung gilt: Der Berater darf erst nach Bewilligung beauftragt werden, und er muss beim BAFA freigeschaltet sein.</p>'},
  {'id': 'oesterreich', 'h2': 'Österreich und Schweiz in Kürze', 'html':
   '<p>In Österreich startet mit aws TRANSFAIR Start ein neuer Aufruf vom 4. Januar bis 26. Februar 2027. Er fördert KI-Projekte mit bis zu 80 Prozent und höchstens 140.000 Euro; für Beratung und Softwareentwicklung durch Dritte dürfen höchstens 49 Prozent der Kosten anfallen. Die Bedingungen waren im Dezember noch Entwürfe ' + c(4) + '. KMU.DIGITAL ist beendet, das Budget ausgeschöpft.</p>'
   '<p>In der Schweiz gibt es für die reine Einführung von KI-Werkzeugen kein Bundesprogramm. Innosuisse bezahlt über den Innovationsscheck bis zu 15.000 Franken für eine Vorstudie, das Geld geht an einen Forschungspartner ' + c(4) + '. Für einen Betrieb ohne Forschungspartner ist das kein direkter Zuschuss.</p>'},
 ],
 'faq': [
  {'q': 'Gibt es 2027 noch Zuschüsse für KI-Software?', 'a': 'Für den normalen Kauf kaum. Gefördert werden Beratung, Entwicklung und Digitalisierungsvorhaben, etwa über BAFA, Forschungszulage und KfW-Kredit 511/512.'},
  {'q': 'Was fördert das BAFA?', 'a': 'Individuelle Unternehmensberatung für kleine und mittlere Unternehmen, 50 Prozent bis 1.750 Euro, in strukturschwachen Regionen 80 Prozent bis 2.800 Euro. Umsetzung und Softwarekauf sind nicht förderfähig.'},
  {'q': 'Wann darf ich den Auftrag vergeben?', 'a': 'Erst nach der Bewilligung. Wer vor dem Antrag oder vor der Bewilligung beauftragt, verliert in der Regel den Zuschuss.'},
  {'q': 'Lohnt sich die Forschungszulage für KI?', 'a': 'Nur bei echter Entwicklung mit offenem Ausgang. Die Einführung eines fertigen Werkzeugs ist nicht förderfähig. Dafür gibt es einen Rechtsanspruch, unabhängig von der Unternehmensgröße.'},
 ],
 'sources': [
  {'title': 'Unternehmensberatung – Förderung von Unternehmensberatungen für KMU', 'publisher': 'BAFA', 'date': 'abgerufen 31.12.2026', 'url': 'https://www.bafa.de/DE/Wirtschaft/Beratung_Finanzierung/Unternehmensberatung/unternehmensberatung_node.html'},
  {'title': 'ERP-Förderkredit für Digitalisierung (511, 512)', 'publisher': 'KfW', 'date': 'abgerufen 31.12.2026', 'url': 'https://www.kfw.de/inlandsfoerderung/Unternehmen/Innovation-und-Digitalisierung/F%C3%B6rderprodukte/ERP-F%C3%B6rderkredit-Digitalisierung-(511-512)/'},
  {'title': 'Digitalbonus Bayern – Förderprogramm', 'publisher': 'Bayerisches Staatsministerium für Wirtschaft', 'date': 'abgerufen 31.12.2026', 'url': 'https://www.digitalbonus.bayern/foerderprogramm/'},
  {'title': 'Welche Förderung gibt es 2027 für KI im Unternehmen? (Übersicht, Stand 13.12.2026)', 'publisher': 'AIWARE', 'date': '13.12.2026', 'url': 'https://www.aiware.de/blog/ki-foerderung.html'},
 ],
 'related': ['ki-kleinunternehmen-2027', 'ki-im-handwerk-2027', 'ki-budget-2027', 'ki-trends-2027'],
 'card_kind': 'Förderung',
 'card_title': 'KI-Förderung 2027',
 'card_text': 'Was offen ist, was beendet wurde, welche Reihenfolge zählt.',
})

PAGES.append({
 'slug': 'ki-datenqualitaet-2027',
 'title': 'Datenqualität für KI 2027: Die Engstelle vor dem Agenten',
 'kicker': 'Grundlagen · KI 2027',
 'section': 'Grundlagen',
 'dek': 'Datenqualität steht bei Data- und KI-Fachleuten auf Platz 1, vor jeder KI-Technologie. Warum Agenten daran scheitern und was 2027 zu tun ist.',
 'keywords': 'Datenqualität KI 2027, KI-Datenqualität, Datenqualitätsmanagement, Agenten Daten, KI-Kontextplattform',
 'minutes': 8,
 'hero_alt': 'Symbolbild: ein Trichter, durch den Datenpunkte fallen, einige bleiben hängen.',
 'hero_caption': 'Eigene Grafik (Redaktion). Vor dem Modell steht die Frage, welche Daten verlässlich sind.',
 'answer': '<p>In der BARC-Befragung von 1.019 Fachleuten aus Data und KI steht Datenqualitätsmanagement 2027 auf Platz 1 der wichtigsten Trends, vor Datensicherheit, Governance und allen KI-Technologien ' + c(1) + '. Gartner beziffert den Hebel: Wer semantische Schichten in KI-fähigen Daten priorisiert, verbessert die Genauigkeit von Agenten um bis zu 80 Prozent und senkt die Kosten um bis zu 60 Prozent ' + c(2) + '. Datenqualität ist damit keine Vorarbeit, sondern der eigentliche Engpass.</p>',
 'tldr': [
  'Platz 1 bei BARC: Datenqualitätsmanagement, dahinter Datensicherheit und Daten- sowie KI-Governance ' + c(1) + '.',
  'Agentic AI springt um neun Plätze nach oben – die Praxis will Agenten, traut den Daten aber noch nicht ' + c(1) + '.',
  'Gartner: Semantik in KI-fähigen Daten verbessert die Agentengenauigkeit um bis zu 80 Prozent und senkt Kosten um bis zu 60 Prozent ' + c(2) + '.',
  'Auf Hugging Face stammen 81 Prozent der Datensätze von Einzelpersonen, Organisationen verantworten die Hälfte aller Downloads ' + c(3) + '.',
 ],
 'sections': [
  {'id': 'befund', 'h2': 'Warum Daten vor Modellen kommen', 'html':
   '<p>Ein Modell kann nur so gut arbeiten wie die Unterlagen, die es bekommt. Bei einem Chatbot fällt ein Fehler auf, weil jemand die Antwort liest. Bei einem Agenten fällt er erst auf, wenn er gebucht, bestellt oder verschickt hat. Deshalb verschiebt sich die Priorität: Wer 2027 Agenten einführen will, muss zuerst wissen, welche Daten verlässlich, aktuell und eindeutig sind.</p>'
   '<p>BARC beschreibt den Sprung von Agentic AI um neun Plätze als Signal für zunehmend autonome Geschäftsprozesse. Gleichzeitig bleibt Datenqualität auf Platz 1 ' + c(1) + '. Die Reihenfolge ist die eigentliche Nachricht.</p>'},
  {'id': 'was-zählt', 'h2': 'Was Datenqualität für KI konkret heißt', 'html':
   '<div class="table-scroll"><table class="data"><caption>Vier Prüfungen, die vor jedem Agenten stehen (eigene Zusammenstellung)</caption>'
   '<thead><tr><th scope="col">Prüfung</th><th scope="col">Frage</th><th scope="col">Typischer Befund</th></tr></thead><tbody>'
   '<tr><td class="nw">Herkunft</td><td>Woher kommt der Wert, wer hat ihn geändert?</td><td>Drei Systeme, drei Stände</td></tr>'
   '<tr><td class="nw">Eindeutigkeit</td><td>Heißt derselbe Begriff überall dasselbe?</td><td>Kunde, Kontakt, Account gemischt</td></tr>'
   '<tr><td class="nw">Aktualität</td><td>Wie alt ist der Datensatz im Schnitt?</td><td>Preislisten von 2024</td></tr>'
   '<tr><td class="nw">Vollständigkeit</td><td>Welche Felder fehlen systematisch?</td><td>Leere Pflichtfelder, Platzhalter</td></tr>'
   '</tbody></table></div>'
   '<p>Wer diese vier Fragen für einen Datenbereich beantworten kann, ist bereit für einen Piloten. Wer sie nicht beantworten kann, baut einen Agenten auf Annahmen.</p>'},
  {'id': 'semantik', 'h2': 'Semantik ist der Hebel', 'html':
   '<p>Gartner nennt KI-Kontextplattformen als eigenen Trend für 2027. Gemeint ist eine Schicht, die Begriffe, Beziehungen und Regeln so beschreibt, dass ein Modell sie zuverlässig nutzen kann. Der erwartete Effekt ist groß: bis zu 80 Prozent bessere Genauigkeit bei Agenten und bis zu 60 Prozent geringere Kosten ' + c(2) + '. Der zweite Teil ist der interessantere, weil er sich direkt rechnet: Weniger Fehlversuche bedeuten weniger Token und weniger Nacharbeit.</p>'
   '<p>Praktisch beginnt das mit einem Glossar der eigenen Begriffe und einer Regel, wer einen Begriff ändern darf. Das klingt nach Verwaltung, ist aber der Unterschied zwischen einem Agenten, der Kunden und Kontakte unterscheidet, und einem, der beides verwechselt.</p>'},
  {'id': 'plan', 'h2': 'Ein Plan für die ersten neunzig Tage', 'html':
   '<ol class="steps">'
   '<li><b>Datenbereich wählen.</b> Ein Bereich, der für die erste Aufgabe gebraucht wird, nicht das ganze Unternehmen.</li>'
   '<li><b>Vier Prüfungen durchführen.</b> Herkunft, Eindeutigkeit, Aktualität, Vollständigkeit – mit Zahlen.</li>'
   '<li><b>Glossar anlegen.</b> Zwanzig Begriffe, die im Alltag wirklich gebraucht werden.</li>'
   '<li><b>Eigentümer benennen.</b> Jede Datenquelle braucht eine Person, die für ihren Zustand geradesteht.</li>'
   '<li><b>Messung einbauen.</b> Anteil fehlender Felder, Alter der Daten, Zahl der Konflikte – monatlich.</li>'
   '</ol>'
   '<p>Nach neunzig Tagen gibt es dann eine belastbare Antwort auf die Frage, ob der Agent auf dieser Grundlage arbeiten kann oder ob zuerst die Quelle saniert werden muss.</p>'},
 ],
 'faq': [
  {'q': 'Warum ist Datenqualität 2027 wichtiger als Modelle?', 'a': 'Weil Agenten handeln. Ein Fehler in den Daten fällt bei einem Chatbot beim Lesen auf, bei einem Agenten erst nach der Buchung. In der BARC-Befragung steht Datenqualitätsmanagement deshalb auf Platz 1.'},
  {'q': 'Was ist eine KI-Kontextplattform?', 'a': 'Eine Schicht, die Begriffe, Beziehungen und Regeln für Modelle eindeutig beschreibt. Gartner erwartet davon bis zu 80 Prozent bessere Agentengenauigkeit und bis zu 60 Prozent geringere Kosten.'},
  {'q': 'Wie fange ich an?', 'a': 'Mit einem Datenbereich, vier Prüfungen zu Herkunft, Eindeutigkeit, Aktualität und Vollständigkeit, einem Glossar der wichtigsten Begriffe und einer benannten verantwortlichen Person je Quelle.'},
 ],
 'sources': [
  {'title': 'KI-Agenten auf dem Vormarsch, aber Datengrundlagen bleiben 2027 oberste Priorität', 'publisher': 'BARC', 'date': '30.11.2026', 'url': 'https://barc.com/de/news/ki-agenten-auf-dem-vormarsch-aber-datengrundlagen-bleiben-2027-oberste-prioritaet-neue-barc-studie/'},
  {'title': 'Top Strategic Technology Trends for 2027', 'publisher': 'Gartner', 'date': '20.10.2026', 'url': 'https://www.gartner.com/en/articles/top-technology-trends-2027'},
  {'title': 'State of Open Source on Hugging Face: Fall 2026', 'publisher': 'Hugging Face', 'date': '30.11.2026', 'url': 'https://huggingface.co/blog/huggingface/state-of-os-hf-fall-2026'},
 ],
 'related': ['ki-agenten-2027', 'ki-governance-2027', 'ki-trends-2027', 'ki-richtlinie-vorlage'],
 'card_kind': 'Grundlagen',
 'card_title': 'Datenqualität 2027',
 'card_text': 'Platz 1 vor jeder KI-Technologie, und warum Agenten daran scheitern.',
})

PAGES.append({
 'slug': 'ki-souveraenitaet-2027',
 'title': 'Souveräne KI 2027: Abhängigkeit, Datenresidenz, Ausstieg',
 'kicker': 'Beschaffung · KI 2027',
 'section': 'Beschaffung',
 'dek': '85 Prozent der Unternehmen halten Deutschland für zu stark abhängig von US-Clouds. Was Souveränität 2027 praktisch bedeutet und welche Fragen im Einkauf zählen.',
 'keywords': 'souveräne KI 2027, digitale Souveränität KI, Datenresidenz, US-Cloud Abhängigkeit, SovereignTech',
 'minutes': 8,
 'hero_alt': 'Symbolbild: ein Serverraum, dessen eine Wand aus Glas ist, dahinter eine zweite Wand.',
 'hero_caption': 'Eigene Grafik (Redaktion). Souveränität ist eine Beschaffungsfrage, keine Gesinnungsfrage.',
 'answer': '<p>85 Prozent der Unternehmen in Deutschland halten das Land für zu stark abhängig von US-Cloud-Anbietern, ein Jahr zuvor waren es 78 Prozent. 71 Prozent nutzen solche Angebote, aber nur acht Prozent bevorzugen sie ' + c(1) + '. In der BARC-Befragung steigt Datensouveränität neu auf Platz 8 der wichtigsten Trends, in Frankreich sogar auf Platz 2 ' + c(2) + '. Gartner führt SovereignTech als eigenen Technologietrend für 2027 ' + c(3) + '. Souveränität wird damit zur Beschaffungsfrage.</p>',
 'tldr': [
  '85 Prozent sehen eine zu große Abhängigkeit von US-Clouds, 71 Prozent nutzen sie, 8 Prozent bevorzugen sie ' + c(1) + '.',
  'Datensouveränität steigt bei BARC neu auf Platz 8, in Frankreich auf Platz 2 ' + c(2) + '.',
  'Gartner listet SovereignTech unter den zehn strategischen Technologietrends 2027 ' + c(3) + '.',
  'Bitkom-Präsident Wintergerst hält eine Abkopplung von den USA für nicht realistisch, fordert aber leistungsfähige europäische Anbieter für kritische Daten ' + c(1) + '.',
 ],
 'sections': [
  {'id': 'lage', 'h2': 'Die Lage: genutzt, nicht gewollt', 'html':
   '<p>Die Zahlen beschreiben einen Widerspruch, der 2027 teuer wird. Fast alle Unternehmen nutzen US-Cloud-Dienste, nur wenige halten das für die beste Wahl, und eine klare Mehrheit sieht darin ein Risiko ' + c(1) + '. Solange nichts passiert, kostet der Widerspruch nichts. Sobald ein Anbieter Preise ändert, einen Dienst einstellt oder ein Gericht eine Datenübermittlung untersagt, wird er zum Projekt.</p>'
   '<p>Bitkom formuliert die Linie so: Eine Abkopplung von den USA sei weder realistisch noch sinnvoll, es brauche aber leistungsfähige europäische Anbieter für kritische Daten, KI und Cloud-Anwendungen ' + c(1) + '. Das ist der pragmatische Kern der Debatte.</p>'},
  {'id': 'stufen', 'h2': 'Souveränität hat Stufen', 'html':
   '<div class="table-scroll"><table class="data"><caption>Vier Stufen der Souveränität und was sie praktisch bedeuten (eigene Zusammenstellung)</caption>'
   '<thead><tr><th scope="col">Stufe</th><th scope="col">Bedeutung</th><th scope="col">Prüffrage</th></tr></thead><tbody>'
   '<tr><td class="nw">Datenresidenz</td><td>Daten liegen in der EU</td><td>Wo genau, in welcher Region, mit welchem Backup?</td></tr>'
   '<tr><td class="nw">Rechtlicher Zugriff</td><td>Wer kann Behörden Zugriff geben?</td><td>Welche Rechtsordnung gilt für den Anbieter?</td></tr>'
   '<tr><td class="nw">Betriebliche Kontrolle</td><td>Wer betreibt, wer patcht, wer kann abschalten?</td><td>Gibt es einen Ausstiegsplan mit Fristen?</td></tr>'
   '<tr><td class="nw">Technologische Kontrolle</td><td>Offene Gewichte, eigene Hardware, eigene Modelle</td><td>Kann ich ohne den Anbieter weiterarbeiten?</td></tr>'
   '</tbody></table></div>'
   '<p>Die meisten Unternehmen brauchen 2027 nicht die vierte Stufe, sondern Klarheit über die erste bis dritte. Wer Datenresidenz, Rechtsordnung und Ausstiegsszenario schriftlich hat, ist handlungsfähig. Wer nur eine europäische Region im Vertrag hat, aber keine Ahnung, wie er wechseln würde, hat ein Etikett.</p>'},
  {'id': 'trend', 'h2': 'Warum das 2027 auf die Technologieagenda kommt', 'html':
   '<p>Gartner führt SovereignTech in den Top-Trends 2027 und beschreibt den Wechsel von der Einführung zur Kontrolle: Unternehmen entscheiden nicht mehr, ob KI funktioniert, sondern wie sie autonome Systeme sicher skalieren ' + c(3) + '. Souveränität ist in dieser Logik kein politisches Thema, sondern Teil der Kontrollebene.</p>'
   '<p>BARC zeigt die Nachfrageseite: Datensouveränität steigt neu auf Platz 8, vor mehreren etablierten KI-Trends. In Frankreich landet sie auf Platz 2, direkt hinter Datenqualität ' + c(2) + '. Die Unterschiede zwischen Ländern sind groß, was für Anbieter bedeutet, dass Souveränität regional unterschiedlich verkauft werden muss.</p>'},
  {'id': 'einkauf', 'h2': 'Fünf Fragen für den Einkauf', 'html':
   '<ul class="check">'
   '<li>Wo liegen die Daten, und gilt das auch für Backups, Logs und Zwischenspeicher?</li>'
   '<li>Welcher Rechtsordnung unterliegt der Anbieter, und wer haftet bei Zugriffsersuchen?</li>'
   '<li>Welche Teile der Verarbeitung laufen auf welchen Modellen, und dürfen eigene Daten zum Training verwendet werden?</li>'
   '<li>Wie sieht der Ausstieg aus: Datenexport in welchem Format, in welcher Frist, zu welchem Preis?</li>'
   '<li>Was kostet der Betrieb, wenn der Anbieter den Dienst ändert oder einstellt?</li>'
   '</ul>'
   '<p>Diese fünf Antworten gehören in die Ausschreibung, nicht in ein Nachgespräch. Wer sie später stellt, verhandelt ohne Alternative.</p>'},
 ],
 'faq': [
  {'q': 'Was bedeutet souveräne KI?', 'a': 'Vier Stufen: Datenresidenz in der EU, geklärter rechtlicher Zugriff, betriebliche Kontrolle über den Dienst und technologische Kontrolle über Modelle und Hardware. Die meisten Unternehmen brauchen 2027 die ersten drei Stufen, nicht die vierte.'},
  {'q': 'Wie abhängig sind deutsche Unternehmen von US-Clouds?', 'a': '71 Prozent nutzen Cloud-Angebote aus den USA, aber nur 8 Prozent bevorzugen sie. 85 Prozent halten die Abhängigkeit für zu groß, ein Jahr zuvor waren es 78 Prozent.'},
  {'q': 'Ist eine Abkopplung realistisch?', 'a': 'Bitkom hält sie weder für realistisch noch für sinnvoll, fordert aber leistungsfähige europäische Anbieter für kritische Daten, KI und Cloud-Anwendungen.'},
 ],
 'sources': [
  {'title': 'Bitkom erwartet 2027 sprunghaften Anstieg der KI-Investitionen in Deutschland', 'publisher': 'Reuters über onvista', 'date': '30.12.2026', 'url': 'https://www.onvista.de/news/2026/12-30-bitkom-erwartet-2027-sprunghaften-anstieg-der-ki-investitionen-in-deutschland-0-20-26598233'},
  {'title': 'KI-Agenten auf dem Vormarsch, aber Datengrundlagen bleiben 2027 oberste Priorität', 'publisher': 'BARC', 'date': '30.11.2026', 'url': 'https://barc.com/de/news/ki-agenten-auf-dem-vormarsch-aber-datengrundlagen-bleiben-2027-oberste-prioritaet-neue-barc-studie/'},
  {'title': 'Top Strategic Technology Trends for 2027', 'publisher': 'Gartner', 'date': '20.10.2026', 'url': 'https://www.gartner.com/en/articles/top-technology-trends-2027'},
  {'title': 'Gaia-X Summit 2026: Europas Übergang zu souveränen Datenräumen und vertrauenswürdiger KI', 'publisher': 'Gaia-X', 'date': '2026', 'url': 'https://gaia-x.eu/gaia-x-summit-2026-accelerates-europes-transition-to-smart-data-ecosystems-and-trusted-ai-on-a-sovereign-basis/'},
 ],
 'related': ['ki-rechenzentren-2027', 'open-weight-modelle-2027', 'ki-governance-2027', 'ki-trends-2027'],
 'card_kind': 'Beschaffung',
 'card_title': 'Souveräne KI 2027',
 'card_text': '85 Prozent sehen zu große Abhängigkeit, 8 Prozent bevorzugen US-Cloud.',
})


# ===== Neuer Ueberblick und Fragenseite (Stand 31.12.2026) =====
# -*- coding: utf-8 -*-
"""Neuer Ueberblick (ersetzt die alte Hub-Seite) und Fragenseite fuer KI 2027.
Wird an tools/trends_2027_content.py angehaengt; nutzt C, c() und PAGES von dort.
Stand: 31.12.2026.
"""

CS = '<sup class="cr"><a href="#q%d">[%d]</a></sup>'


class Cite(object):
    def __init__(self, keys):
        self.idx = {k: i + 1 for i, k in enumerate(keys)}

    def __call__(self, *keys):
        return ''.join(CS % (self.idx[k], self.idx[k]) for k in keys)


SRC = {
    'bitkom_markt': {'title': '28,7 Milliarden Euro für KI: Deutscher Markt wächst um 48 Prozent',
                     'publisher': 'Bitkom e. V.', 'date': '22.09.2026',
                     'url': 'https://www.bitkom.org/Presse/Presseinformation/Deutscher-KI-Markt-waechst-um-48-Prozent'},
    'gartner_spend': {'title': 'Gartner Forecasts AI Infrastructure Spending to Represent 59% of Total Global AI Spending in 2027',
                      'publisher': 'Gartner', 'date': '12.11.2026',
                      'url': 'https://www.gartner.com/en/newsroom/press-releases/2026-11-12-gartner-forecasts-artificial-intelligence-infrastructure-spending-to-represent-59-percent-of-total-global-artificial-intelligence-spending-in-2027'},
    'gartner_trends': {'title': 'Top Strategic Technology Trends for 2027',
                       'publisher': 'Gartner', 'date': '20.10.2026',
                       'url': 'https://www.gartner.com/en/articles/top-technology-trends-2027'},
    'gartner_cancel': {'title': 'Gartner Predicts Over 40% of Agentic AI Projects Will Be Canceled by End of 2027',
                       'publisher': 'Gartner', 'date': '25.06.2025',
                       'url': 'https://www.gartner.com/en/newsroom/press-releases/2025-06-25-gartner-predicts-over-40-percent-of-agentic-ai-projects-will-be-canceled-by-end-of-2027'},
    'forrester_report': {'title': 'Predictions 2027: Artificial Intelligence',
                         'publisher': 'Forrester', 'date': '14.10.2026',
                         'url': 'https://www.forrester.com/report/predictions-2027-artificial-intelligence/RES202186'},
    'forrester_blog': {'title': 'Predictions 2027: Disruption Unleashed',
                       'publisher': 'Forrester', 'date': '21.10.2026',
                       'url': 'https://www.forrester.com/blogs/predictions-2027-disruption-unleashed/'},
    'barc': {'title': 'KI-Agenten auf dem Vormarsch, aber Datengrundlagen bleiben 2027 oberste Priorität',
             'publisher': 'BARC', 'date': '30.11.2026',
             'url': 'https://barc.com/de/news/ki-agenten-auf-dem-vormarsch-aber-datengrundlagen-bleiben-2027-oberste-prioritaet-neue-barc-studie/'},
    'mitr_charts': {'title': 'These 10 charts show what changed in AI in 2026',
                    'publisher': 'MIT Technology Review', 'date': '17.12.2026',
                    'url': 'https://www.technologyreview.com/2026/12/17/1153367/charts-ai-2026/'},
    'mitr_ai2027': {'title': 'A landmark report forecast AI doom by 2030. We checked if it is on track',
                    'publisher': 'MIT Technology Review', 'date': '09.12.2026',
                    'url': 'https://www.technologyreview.com/2026/12/09/1151901/ai-2027-report-checked-if-on-track/'},
    'stanford': {'title': 'What Will Happen in AI in 2027? Eight Predictions from Stanford HAI Experts',
                 'publisher': 'Stanford HAI', 'date': '18.12.2026',
                 'url': 'https://hai.stanford.edu/news/what-will-happen-in-ai-in-2027-eight-predictions-from-stanford-hai-experts'},
    'ibm': {'title': '23 predictions for AI in 2027 and what they mean for you',
            'publisher': 'IBM Think', 'date': '21.12.2026',
            'url': 'https://www.ibm.com/think/news/ai-tech-trends-predictions-2027'},
    'capgemini': {'title': 'Top Tech Trends 2027: Das Zeitalter der Vernetzung',
                  'publisher': 'Capgemini', 'date': '2026',
                  'url': 'https://www.capgemini.com/de-de/insights/research/top-tech-trends-of-2027/'},
    'suleyman': {'title': 'Suleymans 15 Prognosen für KI in 2027 (Bericht über seinen X-Beitrag vom 29.12.2026)',
                 'publisher': 'Business Insider', 'date': '30.12.2026',
                 'url': 'https://www.businessinsider.com/microsoft-ai-chief-mustafa-suleyman-ai-predictions-2027-2026-12'},
    'eu_aiact': {'title': 'Zeitplan für die Umsetzung des EU-KI-Gesetzes',
                 'publisher': 'Europäische Kommission, AI Act Service Desk', 'date': 'abgerufen 31.12.2026',
                 'url': 'https://ai-act-service-desk.ec.europa.eu/de/ai-act/timeline/zeitplan-fuer-die-umsetzung-des-eu-ki-gesetzes'},
    'iab': {'title': 'KI bisher kein Jobkiller, aber Berufseinsteiger zunehmend betroffen',
            'publisher': 'IAB', 'date': '13.10.2026',
            'url': 'https://iab.de/presseinfo/ki-bisher-kein-jobkiller-aber-berufseinsteiger-zunehmend-betroffen/'},
    'iw': {'title': 'KI-Nähe des Berufs bisher kein Nachteil auf dem Arbeitsmarkt (IW-Kurzbericht)',
           'publisher': 'Institut der deutschen Wirtschaft', 'date': '2026',
           'url': 'https://www.iwkoeln.de/fileadmin/user_upload/Studien/Kurzberichte/PDF/2026/IW-Kurzbericht_2026-KI-N%C3%A4he-und-Arbeitslosigkeit.pdf'},
    'bitkom_handwerk': {'title': 'Digitalisierung des Handwerks: Studienbericht 2026',
                        'publisher': 'Bitkom e. V.', 'date': '2026',
                        'url': 'https://www.bitkom.org/sites/main/files/2026-01/bitkom-studienbericht-handwerk.pdf'},
    'hf_open': {'title': 'State of Open Source on Hugging Face: Fall 2026',
                'publisher': 'Hugging Face', 'date': '30.11.2026',
                'url': 'https://huggingface.co/blog/huggingface/state-of-os-hf-fall-2026'},
    'bitkom_rz': {'title': 'KI-Boom treibt Rechenzentren in Deutschland',
                  'publisher': 'Bitkom e. V.', 'date': '03.11.2026',
                  'url': 'https://www.bitkom.org/Presse/Presseinformation/KI-Boom-treibt-Rechenzentren-in-Deutschland'},
    'onvista': {'title': 'Bitkom erwartet 2027 sprunghaften Anstieg der KI-Investitionen in Deutschland',
                'publisher': 'Reuters über onvista', 'date': '30.12.2026',
                'url': 'https://www.onvista.de/news/2026/12-30-bitkom-erwartet-2027-sprunghaften-anstieg-der-ki-investitionen-in-deutschland-0-20-26598233'},
}


def _bars(rows, leg_a, leg_b, vmax, fmt, aria, caption, table_head):
    """rows: (label, wert_a, wert_b). Baut die Chart-Auszeichnung der Redaktion."""
    out = []
    for lab, a, b in rows:
        out.append(
            '<div class="ch-row"><span class="ch-lab">%s</span><span class="ch-trk">'
            '<span class="ch-bar" style="width:%.1f%%;margin-left:0;background:#9a948c" title="%s: %s"></span>'
            '<span class="ch-val">%s</span>'
            '<span class="ch-bar" style="width:%.1f%%;margin-left:0;background:#fabf49" title="%s: %s"></span>'
            '<span class="ch-val">%s</span></span></div>'
            % (lab, 100.0 * a / vmax, leg_a, fmt % a, fmt % a,
               100.0 * b / vmax, leg_b, fmt % b, fmt % b))
    trs = ''.join('<tr><th scope="row">%s</th><td>%s</td><td>%s</td></tr>' % (l, fmt % a, fmt % b) for l, a, b in rows)
    return ('<figure class="chart"><figcaption class="ch-title">%s</figcaption>'
            '<ul class="ch-leg"><li><i style="background:#9a948c"></i>%s</li>'
            '<li><i style="background:#fabf49"></i>%s</li></ul>'
            '<div class="ch-bars" role="img" aria-label="%s">%s</div>'
            '<details class="ch-data"><summary>Daten als Tabelle</summary><div class="table-scroll">'
            '<table class="data"><thead><tr><th scope="col"></th><th scope="col">%s</th>'
            '<th scope="col">%s</th></tr></thead><tbody>%s</tbody></table></div></details>%s</figure>'
            % (table_head[0], leg_a, leg_b, aria, ''.join(out), leg_a, leg_b, trs, caption))

HUB_KEYS = ['bitkom_markt', 'gartner_spend', 'gartner_trends', 'gartner_cancel', 'forrester_report',
            'forrester_blog', 'barc', 'mitr_charts', 'mitr_ai2027', 'stanford', 'ibm', 'capgemini',
            'suleyman', 'eu_aiact', 'iab', 'iw', 'bitkom_handwerk', 'hf_open', 'bitkom_rz', 'onvista']


def build_hub():
    c = Cite(HUB_KEYS)
    chart_global = _bars(
        [('KI-Infrastruktur', 1563, 2397), ('KI-Services', 576, 746), ('KI-Software', 458, 649),
         ('KI-Cybersicherheit', 51, 86), ('KI-Agenten und Assistenten', 30, 67),
         ('Generative KI (Modelle)', 28, 51), ('KI-Plattformen Data/ML', 26, 35),
         ('KI-Anwendungsplattformen', 10, 12), ('KI-Daten', 3, 6)],
        '2026', '2027', 2397.0, '%.0f', 
        'Weltweite KI-Ausgaben 2026 und 2027 in Milliarden Dollar, nach Segment. Infrastruktur 1.563 auf 2.397, Software 458 auf 649, Agenten 30 auf 67.',
        '<p class="ch-cap">Weltweite KI-Ausgaben in Milliarden Dollar, nach Markt. 2027 sind 59 Prozent davon Infrastruktur. Quelle: Gartner, November 2026 ' + c('gartner_spend') + '.</p>',
        ('Weltweite KI-Ausgaben 2026 und 2027 nach Markt (Milliarden Dollar)', '2026', '2027'))
    de_rows = [('2025', 19.4, '#9a948c'), ('2026', 28.7, '#fabf49'), ('2027 (Prognose)', 40.3, '#97c4d0')]
    chart_de = ('<figure class="chart"><figcaption class="ch-title">KI-Ausgaben in Deutschland 2025 bis 2027</figcaption>'
                '<div class="ch-bars" role="img" aria-label="KI-Ausgaben in Deutschland: 19,4 Milliarden Euro 2025, 28,7 Milliarden 2026, 40,3 Milliarden 2027 als Prognose.">'
                + ''.join('<div class="ch-row"><span class="ch-lab">%s</span><span class="ch-trk">'
                          '<span class="ch-bar" style="width:%.1f%%;margin-left:0;background:%s" title="%s: %.1f Mrd. Euro"></span>'
                          '<span class="ch-val">%.1f Mrd. Euro</span></span></div>'
                          % (lab, 100.0 * v / 40.3, col, lab, v, v) for lab, v, col in de_rows)
                + '</div><details class="ch-data"><summary>Daten als Tabelle</summary><div class="table-scroll">'
                  '<table class="data"><thead><tr><th scope="col">Jahr</th><th scope="col">KI-Ausgaben</th></tr></thead><tbody>'
                + ''.join('<tr><th scope="row">%s</th><td>%.1f Mrd. Euro</td></tr>' % (lab, v) for lab, v, _ in de_rows)
                + '</tbody></table></div></details>'
                  '<p class="ch-cap">KI-Ausgaben in Deutschland in Milliarden Euro. 2027 ist eine Prognose von IDC im Auftrag des Bitkom. Quelle: Bitkom, September 2026 ' + c('bitkom_markt') + '.</p></figure>')
    lage = (
        '<p>Zwei Zahlen stehen am Anfang jedes Gesprächs über 2027, und sie passen nicht zusammen. Gartner '
        'beziffert die weltweiten KI-Ausgaben auf 4,05 Billionen Dollar, ein Plus von 47,5 Prozent gegenüber '
        '2,75 Billionen im Jahr 2026 ' + c('gartner_spend') + '. Forrester rechnet damit, dass ein Dollar von fünf '
        'in den Technologiebudgets der Unternehmen an KI geht, bei weltweit gut sechs Billionen Dollar '
        'Technologieausgaben also rund 1,2 Billionen ' + c('forrester_blog') + '. Beide Zahlen sind richtig. '
        'Sie zählen nur nicht dasselbe.</p>'
        '<p>Bei Gartner steckt der größte Posten in der Infrastruktur: 2,4 Billionen Dollar für Server, '
        'Rechenzentren und Netze, 59 Prozent der Gesamtausgaben, ein Plus von 53 Prozent ' + c('gartner_spend') + '. '
        'Diese Rechnung bezahlen überwiegend Cloud-Anbieter, nicht die Betriebe, die KI einsetzen. Forrester '
        'beschreibt den Teil, der in Unternehmensbudgets ankommt, und dort ist die Lage enger: Nur 53 Prozent '
        'der Technologiechefs erwarten 2027 ein Budget, das die Inflation schlägt ' + c('forrester_blog') + '. '
        'Fast die Hälfte verliert also real an Kaufkraft, während die Ansprüche an KI steigen.</p>'
        '<p>In Deutschland sieht die Kurve ähnlich steil aus, nur auf kleinerem Niveau. 19,4 Milliarden Euro '
        'KI-Ausgaben 2025, 28,7 Milliarden 2026 und 40,3 Milliarden als Prognose für 2027, jeweils Software, '
        'Services und Hardware zusammen ' + c('bitkom_markt') + '. Generative KI macht 2026 mit 11,5 Milliarden '
        'Euro bereits 40 Prozent davon aus, nach 5,7 Milliarden im Vorjahr ' + c('bitkom_markt') + '. '
        'Das Wachstum ist also nicht mehr nur ein Infrastrukturthema.</p>'
        + chart_de +
        '<p>Die dritte Zahl, die 2027 prägt, ist keine Ausgabenzahl. Gartner erwartet, dass mehr als 40 Prozent '
        'der Agentic-AI-Projekte bis Ende 2027 abgebrochen werden, wegen steigender Kosten, unklaren '
        'Geschäftswerts oder fehlender Risikokontrolle ' + c('gartner_cancel') + '. Bei den 1.019 befragten '
        'Data- und KI-Fachleuten der BARC-Studie steht Datenqualitätsmanagement weiter auf Platz 1, vor '
        'Datensicherheit und Governance, und Agentic AI springt um neun Plätze nach oben ' + c('barc') + '. '
        'Geld ist da, Geduld nicht mehr.</p>'
        '<p>Wer 2027 Budget verteidigen muss, wird nicht gefragt, welches Modell im Einsatz ist, sondern wie '
        'viele Vorgänge ohne Eingriff durchlaufen und wie viele nachgearbeitet werden müssen. Genau das ist '
        'der Unterschied zwischen dem Jahr der Einführung und dem Jahr der Steuerung.</p>')

    zahlen = (
        '<p>Die Gartner-Tabelle für 2027 ist ungewöhnlich detailliert und deshalb die beste Grundlage für '
        'die Frage, wohin das Geld tatsächlich fließt. Neun Segmente, jeweils mit Wert für 2026 und Prognose '
        'für 2027 ' + c('gartner_spend') + ':</p>'
        + chart_global +
        '<div class="table-scroll"><table class="data"><caption>Weltweite KI-Ausgaben nach Markt und was '
        'dahintersteckt (Gartner, November 2026; eigene Einordnung)</caption><thead><tr>'
        '<th scope="col">Markt</th><th scope="col">2027</th><th scope="col">Wachstum</th>'
        '<th scope="col">Was das ist</th></tr></thead><tbody>'
        '<tr><td class="nw">KI-Infrastruktur</td><td>2.397 Mrd. USD</td><td>+53 %</td><td>Server, '
        'Rechenzentren, Netze, vor allem von Hyperscalern bezahlt</td></tr>'
        '<tr><td class="nw">KI-Services</td><td>746 Mrd. USD</td><td>+29,5 %</td><td>Beratung, '
        'Datenvorbereitung, Integration, Betrieb</td></tr>'
        '<tr><td class="nw">KI-Software</td><td>649 Mrd. USD</td><td>+42 %</td><td>KI in bestehenden '
        'Produkten plus neue Plattformen für Steuerung</td></tr>'
        '<tr><td class="nw">KI-Cybersicherheit</td><td>86 Mrd. USD</td><td>+69 %</td><td>Abwehr, '
        'Erkennung, Absicherung von Agenten</td></tr>'
        '<tr><td class="nw">KI-Agenten und Assistenten</td><td>67 Mrd. USD</td><td>+123 %</td><td>die '
        'kleinste Kategorie und die am schnellsten wachsende</td></tr>'
        '<tr><td class="nw">Generative KI (Modelle)</td><td>51 Mrd. USD</td><td>+82 %</td><td>API-Zugang '
        'und Lizenzen der Modellanbieter</td></tr>'
        '<tr><td class="nw">KI-Plattformen für Data und ML</td><td>35 Mrd. USD</td><td>+35 %</td><td>'
        'Werkzeuge für Daten und Modelle</td></tr>'
        '<tr><td class="nw">KI-Anwendungsplattformen</td><td>12 Mrd. USD</td><td>+20 %</td><td>Baukästen '
        'für eigene KI-Anwendungen</td></tr>'
        '<tr><td class="nw">KI-Daten</td><td>6 Mrd. USD</td><td>+100 %</td><td>Lizenzierte Trainings- und '
        'Bewertungsdaten</td></tr>'
        '<tr><td class="nw"><b>Gesamt</b></td><td><b>4.050 Mrd. USD</b></td><td><b>+47,5 %</b></td>'
        '<td>Summe aller Segmente</td></tr>'
        '</tbody></table></div>'
        '<p>Zwei Verhältnisse daraus sind für die Planung wichtiger als die Gesamtsumme. Erstens: Von jedem '
        'Dollar, der 2027 in KI fließt, gehen 59 Cent in Infrastruktur und 1,7 Cent in Agenten und Assistenten. '
        'Die Agentenwelle ist real, aber sie ist gemessen am Kapital ein kleiner Posten. Zweitens: Die '
        'Modellanbieter bekommen 51 Milliarden Dollar, die Anwender zahlen aber das Vierfache davon für '
        'Software und das Achtfache für Services. Der Aufwand liegt nicht im Tokenpreis, sondern in der Arbeit '
        'drumherum.</p>'
        '<p>Die deutschen Zahlen bestätigen das auf ihre Weise. Vom Marktvolumen 2026 entfallen 16,0 Milliarden '
        'Euro auf Software (plus 65 Prozent), 6,8 Milliarden auf Dienstleistungen (plus 30 Prozent) und 5,8 '
        'Milliarden auf Hardware (plus 32 Prozent) ' + c('bitkom_markt') + '. Software wächst also am '
        'schnellsten, nicht die Hardware. Wer nur Grafikkarten und Rechenzentren im Blick hat, schaut am '
        'deutschen Markt vorbei.</p>'
        '<p>Was die Zahlen nicht sagen: ob die Ausgaben etwas bewirken. Bitkom und IDC zählen Software, '
        'Services und Hardware, nicht Ergebnisse. Die Erhebung, in der 57 Prozent der Unternehmen angeben, KI '
        'zu nutzen, bei nur drei Prozent mit stark ausgeschöpftem Potenzial, stammt aus demselben Haus '
        + c('onvista') + '. Beide Zahlen stehen nebeneinander, ohne sich zu widersprechen.</p>')

    prognosen = (
        '<p>Für 2027 gibt es mehr Prognosen als in jedem Jahr davor, und sie widersprechen sich seltener, als '
        'man erwarten würde. Die folgende Übersicht ordnet die wichtigsten Häuser und nennt zu jeder Aussage, '
        'woran man sie Ende 2027 prüfen kann.</p>'
        '<div class="table-scroll"><table class="data"><caption>Was die großen Häuser für 2027 erwarten '
        '(eigene Zusammenstellung, Stand 31.12.2026)</caption><thead><tr><th scope="col">Haus</th>'
        '<th scope="col">Kernaussage für 2027</th><th scope="col">Woran man sie prüfen kann</th>'
        '</tr></thead><tbody>'
        '<tr><td class="nw">Gartner (Okt. 2026)</td><td>Der Fokus verschiebt sich von der Einführung zur '
        'Steuerung: Agenten-Identität, Kontextplattformen, souveräne Technik ' + c('gartner_trends') + '</td>'
        '<td>Anteil der Agenten mit eigener Identität und Registrierung in Unternehmen</td></tr>'
        '<tr><td class="nw">Gartner (Nov. 2026)</td><td>4,05 Billionen Dollar Ausgaben, 59 Prozent davon '
        'Infrastruktur, Agenten wachsen um 123 Prozent ' + c('gartner_spend') + '</td>'
        '<td>Quartalszahlen der Hyperscaler und der großen Cloud-Anbieter</td></tr>'
        '<tr><td class="nw">Forrester (Okt. 2026)</td><td>Ein Fünftel der Technologiebudgets geht an KI, '
        'Governance-Lücken kippen Leuchtturmprojekte bei drei großen Konzernen ' + c('forrester_blog') + '</td>'
        '<td>Budgetrunden im ersten Quartal, sichtbare Projektrückbauten</td></tr>'
        '<tr><td class="nw">IDC über Bitkom (Sept. 2026)</td><td>40,3 Milliarden Euro KI-Ausgaben in '
        'Deutschland, plus 40 Prozent ' + c('bitkom_markt') + '</td><td>Bitkom-Jahresbilanz im Herbst 2027</td></tr>'
        '<tr><td class="nw">BARC (Nov. 2026)</td><td>Datenqualität bleibt Priorität 1, Agentic AI steigt um '
        'neun Plätze ' + c('barc') + '</td><td>Folgeerhebung mit derselben Skala</td></tr>'
        '<tr><td class="nw">Capgemini (2026)</td><td>Agenten interagieren in großem Maßstab miteinander; '
        'Sicherheit verschiebt sich von Erklärbarkeit zu Eindämmung ' + c('capgemini') + '</td>'
        '<td>Angebote und Vorfälle rund um Agenten-zu-Agenten-Kommunikation</td></tr>'
        '<tr><td class="nw">Stanford HAI (Dez. 2026)</td><td>Die zentrale Frage wird, wer hinter einem Agenten '
        'steht; die Folgen für Berufseinsteiger werden anerkannt ' + c('stanford') + '</td>'
        '<td>Produkte für Agenten-Identität, Arbeitsmarktzahlen für 22- bis 25-Jährige</td></tr>'
        '<tr><td class="nw">IBM (Dez. 2026)</td><td>23 Einzelprognosen, darunter: Agenten bewerben sich um '
        'Stellen, Shops richten sich an KI-Käufer, billigere KI führt zu höheren Rechnungen ' + c('ibm') + '</td>'
        '<td>Einzelbeobachtung im Markt, keine Gesamtzahl</td></tr>'
        '<tr><td class="nw">Suleyman (Dez. 2026)</td><td>KI überholt bis Ende 2027 jeden Menschen, 100.000 '
        'Humanoide werden ausgeliefert, ein Vorfall mit Kontrollverlust ' + c('suleyman') + '</td>'
        '<td>Benchmarks, Auslieferungszahlen, dokumentierte Vorfälle</td></tr>'
        '</tbody></table></div>'
        '<p>Der Konsens ist bemerkenswert eng: 2027 entscheidet nicht die Modellqualität, sondern die '
        'Fähigkeit, Systeme zu steuern. Gartner nennt es Governance, Forrester nennt es Betriebsmodelle, '
        'Capgemini nennt es Eindämmung, Stanford nennt es Identität. Vier Häuser, vier Wörter, ein Thema.</p>'
        '<p>Die Ausreißer sind die großen Einzelprognosen. Suleymans Zeitplan für eine Superintelligenz bis '
        'Ende 2027 steht gegen die Planungsannahmen der anderen Häuser, die für dasselbe Jahr Identitäten, '
        'Nachweise und Aufsicht beschreiben ' + c('suleyman', 'stanford') + '. Beides kann gleichzeitig '
        'richtig sein, verlangt aber unterschiedliche Vorbereitung. Eine Firma, die 2027 mit Superintelligenz '
        'rechnet, plant anders als eine, die Agenten registriert.</p>')
    realitaetscheck = (
        '<p>Die meisten Prognosen für 2027 sind keine Vorhersagen, sondern Fortschreibungen von 2026. Das '
        'erklärt, warum sie sich so ähnlich sind. Wer wissen will, welche 2027-Zahlen tragen, schaut deshalb '
        'am besten auf das Jahr, das gerade zu Ende geht.</p>'
        '<p>Drei Beobachtungen aus 2026 stützen die Prognosen. Erstens die Rechenleistung: Das Training der '
        'besten Modelle hat seit 2020 jedes Jahr etwa fünfmal mehr Rechenleistung gebraucht; um mitzuhalten, '
        'wären bis 2030 zusätzlich 6,7 Billionen Dollar Ausgaben für Rechenzentren nötig ' + c('mitr_charts') +
        '. Genau darauf ruht die 2,4-Billionen-Prognose für KI-Infrastruktur ' + c('gartner_spend') + '. '
        'Zweitens die Daten: Die Modelle sind auf dem größten Teil der guten Textdaten trainiert, neues '
        'Material ist knapp, synthetische Daten füllen die Lücke ' + c('mitr_charts') + ' — der Grund, warum '
        'Datenqualität bei BARC vorn bleibt ' + c('barc') + '. Drittens die Machtverschiebung: China holt bei '
        'den Modellen auf, während die öffentliche Kritik an KI zunimmt ' + c('mitr_charts') + '.</p>'
        '<p>Der härteste Realitätscheck betrifft den Umgang mit Prognosen selbst. Der Bericht "AI 2027" von '
        'Daniel Kokotajlo und dem AI Futures Project hat im April 2025 in extremer Detailtiefe beschrieben, '
        'wie sich KI bis 2027 entwickelt. MIT Technology Review hat im Dezember 2026 nachgerechnet: Bei den '
        'technischen Zahlen — Umsatz der führenden Labore, Stromverbrauch weltweit, Ausgaben für Rechenzentren, '
        'Fähigkeiten bei Coding und Hacking — lag der Bericht weitgehend richtig; bei den gesellschaftlichen '
        'Folgen deutlich daneben ' + c('mitr_ai2027') + '. Kokotajlo selbst sagt, es laufe in etwa nach Plan, '
        'teils schneller, teils langsamer.</p>'
        '<p>Die Lehre ist unbequem und für die Planung nützlich: Die technische Kurve lässt sich besser '
        'vorhersagen als ihre Folgen. Wer 2027 plant, sollte die Fähigkeiten fortschreiben und die eigene '
        'Organisation nicht.</p>')

    hype = (
        '<p>Vier Dinge, die 2027 nach allem, was heute belegbar ist, nicht passieren.</p>'
        '<p><b>Kein Termin für eine Superintelligenz.</b> Microsofts KI-Chef Mustafa Suleyman hält es für '
        'möglich, dass KI bis Ende 2027 jeden Menschen übertrifft, und rechnet mit einem Vorfall, in dem die '
        'Kontrolle über ein System zeitweise verloren geht ' + c('suleyman') + '. Für die eigene Planung ist '
        'das ein Risiko, keine Annahme: Kein anderes der hier versammelten Häuser legt einen solchen Termin '
        'zugrunde, und die Stanford-Experten beschreiben für dasselbe Jahr Identitäten, Nachweise und Aufsicht '
        + c('stanford') + '.</p>'
        '<p><b>Kein Massenabbau von Arbeitsplätzen.</b> Das IAB kommt für 2026 zu dem Ergebnis, dass KI bisher '
        'kein Jobkiller ist, aber Berufseinsteiger zunehmend trifft ' + c('iab') + '. Das IW findet, die '
        'KI-Nähe eines Berufs war bisher kein Nachteil auf dem Arbeitsmarkt ' + c('iw') + '. Was sich '
        'verschiebt, ist die Verteilung: 22- bis 25-Jährige in stark betroffenen Berufen finden schlechter '
        'eine Stelle, erfahrene Kräfte bisher nicht ' + c('stanford') + '.</p>'
        '<p><b>Keine Vollautonomie im Betrieb.</b> Über 40 Prozent der Agenten-Projekte werden bis Ende 2027 '
        'abgebrochen ' + c('gartner_cancel') + ', und Capgemini beschreibt die Sicherheitsdebatte als '
        'Verschiebung von Erklärbarkeit zu Eindämmung ' + c('capgemini') + '. Agenten werden 2027 enger '
        'geführt, nicht freier.</p>'
        '<p><b>Keine sinkenden Rechnungen.</b> Der Preis pro Token fällt weiter: Offene Modelle liegen laut '
        'Hugging Face nur wenige Monate hinter der geschlossenen Spitze und kosten etwa ein Zehntel '
        + c('hf_open') + '. Die Rechnung steigt trotzdem, weil ein Agent ein Vielfaches eines Chats '
        'verbraucht. Gartner erwartet für Agenten und Assistenten ein Plus von 123 Prozent auf 67 Milliarden '
        'Dollar ' + c('gartner_spend') + ', für KI-Software plus 42 Prozent. Wer 2027 nur die Tokenpreise '
        'senkt, senkt die Kosten nicht.</p>'
        '<p>Dazu kommt ein Missverständnis, das 2027 oft zu hören sein wird: Das KI-Gesetz gilt nicht ab 2027. '
        'Die meisten Vorschriften gelten seit dem 2. August 2026, und die Durchsetzung hat begonnen '
        + c('eu_aiact') + '. 2027 kommt die zweite Welle, nicht die erste.</p>')

    termine = (
        '<p>Der Zeitplan der KI-Verordnung ist durch das Digital-Omnibus-Paket in Bewegung. Die Kommission hat '
        'vorgeschlagen, die Anwendung der Hochrisiko-Regeln an die Verfügbarkeit von Unterstützungswerkzeugen '
        'und harmonisierten Normen zu knüpfen ' + c('eu_aiact') + '. Was der AI Act Service Desk derzeit '
        'führt, sind diese Termine:</p>'
        '<div class="table-scroll"><table class="data"><caption>Fristen der KI-Verordnung, die 2027 und 2028 '
        'greifen (AI Act Service Desk, Stand 31.12.2026)</caption><thead><tr><th scope="col">Datum</th>'
        '<th scope="col">Was gilt</th><th scope="col">Wen es trifft</th></tr></thead><tbody>'
        '<tr><td class="nw">2. August 2026</td><td>Die meisten Vorschriften gelten, die Durchsetzung beginnt; '
        'Transparenzpflichten nach Artikel 50 ' + c('eu_aiact') + '</td><td>Anbieter und Betreiber, '
        'insbesondere bei Chatbots und synthetischen Inhalten</td></tr>'
        '<tr><td class="nw">2. Dezember 2026</td><td>Zusätzliche Verbote für nicht-einvernehmliche '
        'sexualisierte Deepfakes und Missbrauchsdarstellungen; Übergangsfrist für ältere Systeme nach '
        'Artikel 50 Absatz 2 ' + c('eu_aiact') + '</td><td>Anbieter generativer Systeme</td></tr>'
        '<tr><td class="nw">2. August 2027</td><td>Pflichten für Hochrisiko-KI, die in regulierte Produkte '
        'eingebettet ist ' + c('eu_aiact') + '</td><td>Hersteller von Produkten mit KI-Anteil, etwa '
        'Medizingeräte, Maschinen, Fahrzeuge</td></tr>'
        '<tr><td class="nw">2. Dezember 2027</td><td>Regeln für Hochrisiko-KI-Systeme nach Anhang III '
        + c('eu_aiact') + '</td><td>Betreiber und Anbieter in Personal, Bildung, Kredit, Justiz, Migration</td>'
        '</tr>'
        '<tr><td class="nw">2. August 2028</td><td>Regeln für die zweite Gruppe eingebetteter Systeme nach '
        'Anhang I ' + c('eu_aiact') + '</td><td>Hersteller regulierter Produkte mit KI in '
        'Sicherheitsfunktionen</td></tr>'
        '</tbody></table></div>'
        '<p>Für die meisten Betriebe ist 2027 kein Hochrisiko-Jahr, sondern ein Nachweisjahr. Die Pflicht zur '
        'KI-Kompetenz gilt seit Februar 2025 ' + c('eu_aiact') + '. Wer sie 2027 nicht belegen kann, hat '
        'nicht zuerst ein Rechtsproblem: 29 Prozent der Handwerksbetriebe sagen, sie hätten überhaupt '
        'Mitarbeitende, die mit KI umgehen können ' + c('bitkom_handwerk') + '.</p>')

    lesen = (
        '<p>Wer Prognosen für 2027 liest, kann sie in fünf Schritten prüfen. Alle Beispiele stammen aus '
        'diesem Text.</p>'
        '<ol class="steps">'
        '<li><b>Prüfe, was gezählt wird.</b> 4,05 Billionen Dollar bei Gartner und rund 1,2 Billionen bei '
        'Forrester beschreiben nicht dasselbe: Das eine ist der gesamte KI-Markt inklusive der Infrastruktur, '
        'die Cloud-Anbieter kaufen, das andere der Anteil an Unternehmensbudgets ' + c('gartner_spend', 'forrester_blog') +
        '. Vergleiche deshalb Wachstumsraten, nicht Summen aus verschiedenen Häusern.</li>'
        '<li><b>Prüfe, wer die Zahl bezahlt.</b> Ein großer Teil der deutschsprachigen Texte zu KI-Trends '
        '2027 stammt von Anbietern, die genau diese Technik verkaufen. Das macht die Zahlen nicht falsch, aber '
        'es bestimmt die Auswahl. Studien von Verbänden wie Bitkom oder BARC haben ein anderes Interesse als '
        'ein Softwarehaus, das Agentenplattformen anbietet.</li>'
        '<li><b>Prüfe die Grundrate.</b> Die Abbruchquote von über 40 Prozent klingt dramatisch, ist aber '
        'eine Prognose aus dem Juni 2025, die 2027 eingelöst werden soll ' + c('gartner_cancel') + '. Sie '
        'beschreibt Erwartungen an Projekte, nicht das Scheitern von Technik.</li>'
        '<li><b>Trenne Fähigkeit von Einführung.</b> Der Bericht "AI 2027" hatte bei Fähigkeiten und Zahlen '
        'weitgehend recht und bei den gesellschaftlichen Folgen nicht ' + c('mitr_ai2027') + '. Diese Lücke '
        'ist die Regel, nicht die Ausnahme.</li>'
        '<li><b>Schreib das Datum dazu.</b> Jede Zahl in diesem Text hat eines. Prognosen verfallen, und '
        'viele Seiten, die 2027 oben stehen, werden ihre Zahlen nicht nachtragen.</li>'
        '</ol>')

    faq = [
        {'q': 'Was ist 2027 der wichtigste KI-Trend?',
         'a': 'Die Steuerung. Gartner, Forrester, Capgemini und Stanford beschreiben für 2027 dasselbe Thema '
              'mit verschiedenen Wörtern: Agenten-Identitäten, Betriebsmodelle, Eindämmung, Nachweise. Der '
              'Unterschied zu 2026 liegt nicht in neuen Fähigkeiten, sondern darin, dass autonome Systeme '
              'kontrollierbar werden müssen.'},
        {'q': 'Wie viel geben deutsche Unternehmen 2027 für KI aus?',
         'a': 'Nach Bitkom und IDC 40,3 Milliarden Euro für Software, Dienstleistungen und Hardware, 40 Prozent '
              'mehr als 2026. Generative KI macht 2026 bereits 11,5 Milliarden Euro oder 40 Prozent der '
              'Ausgaben aus. Die Zahl beschreibt Ausgaben, nicht erzielten Nutzen.'},
        {'q': 'Was passiert 2027 mit KI-Agenten?',
         'a': 'Sie werden teurer und enger geführt. Gartner erwartet 67 Milliarden Dollar Ausgaben für Agenten '
              'und Assistenten, ein Plus von 123 Prozent, und gleichzeitig den Abbruch von über 40 Prozent der '
              'Agenten-Projekte bis Ende 2027. Beides zusammen heißt: mehr Geld, weniger Experimente.'},
        {'q': 'Wird KI 2027 billiger?',
         'a': 'Der Preis pro Token sinkt weiter, die Rechnung steigt. Offene Modelle kosten etwa ein Zehntel '
              'der geschlossenen Spitze. Weil Agenten und längere Kontexte aber ein Vielfaches verbrauchen, '
              'wächst die Ausgabensumme schneller als der Preis fällt.'},
        {'q': 'Was ändert sich 2027 rechtlich?',
         'a': 'Die zweite Welle der KI-Verordnung: Ab 2. August 2027 gelten die Pflichten für Hochrisiko-KI in '
              'regulierten Produkten, ab 2. Dezember 2027 die Regeln für Hochrisiko-Systeme nach Anhang III. '
              'Die meisten Vorschriften gelten aber schon seit dem 2. August 2026.'},
        {'q': 'Kostet KI 2027 Arbeitsplätze?',
         'a': 'Nicht in der Breite. IAB und IW finden für 2026 keinen allgemeinen Abbau, aber eine wachsende '
              'Belastung für Berufseinsteiger in stark betroffenen Berufen. Für 2027 rechnen die '
              'Stanford-Experten damit, dass diese Verschiebung öffentlich anerkannt wird.'},
        {'q': 'Welche KI-Trends sind 2027 Hype?',
         'a': 'Ein Termin für Superintelligenz, ein Massenabbau von Arbeitsplätzen, vollautonome Betriebe und '
              'sinkende Kosten. Jede dieser Erwartungen hat eine Quelle, aber keine trägt als Planungsannahme: '
              'Die eine ist eine Einzelprognose, die anderen widersprechen den vorliegenden Studien.'},
        {'q': 'Was sollten Unternehmen 2027 zuerst tun?',
         'a': 'Drei Dinge, in dieser Reihenfolge: Datenqualität dort reparieren, wo Agenten zugreifen sollen; '
              'Identitäten und Freigaben für Agenten einrichten; und das Budget auf Verbrauch statt auf '
              'Lizenzen umstellen. Datenqualität steht bei den befragten Fachleuten seit Jahren auf Platz 1.'},
        {'q': 'Welche Modelle prägen 2027?',
         'a': 'Nicht ein einzelnes. Gartner nennt große quantitative Modelle, Sprachmodelle mit Reasoning, '
              'Weltmodelle und offene Gewichte als eigene Kategorien. Für die Praxis heißt das: mehrere '
              'Modelltypen nebeneinander, ausgewählt nach Aufgabe statt nach Anbieter.'},
        {'q': 'Wie belastbar sind die Prognosen für 2027?',
         'a': 'Bei technischen Zahlen besser als bei gesellschaftlichen Folgen. Der Vergleich des Berichts '
              '"AI 2027" mit der Realität zeigt genau dieses Muster. Wer plant, sollte die Fähigkeiten '
              'fortschreiben und die Organisation nicht.'},
    ]

    return {
        'slug': 'ki-trends-2027',
        'title': 'KI-Trends 2027: Was wirklich kommt und was Hype bleibt',
        'kicker': 'Überblick · KI 2027',
        'section': 'Überblick',
        'dek': '4,05 Billionen Dollar weltweit, 40,3 Milliarden Euro in Deutschland: Was die Zahlen für 2027 '
               'tragen, worin sich die Prognosen einig sind und was Hype bleibt.',
        'keywords': 'KI-Trends 2027, KI 2027, künstliche Intelligenz 2027, KI Prognose 2027, KI-Ausgaben 2027, '
                    'KI-Trends Unternehmen 2027, was passiert 2027 mit KI, KI-Trends 2027 Unternehmen',
        'minutes': 14,
        'hero_alt': 'Eigene Grafik der Redaktion: Titelbild mit der Überschrift „Was sich 2027 wirklich ändert“ '
                    'und drei Farbbalken.',
        'hero_caption': 'Eigene Grafik (Redaktion). Der Überblick ordnet die Zahlen und die Prognosen für 2027 '
                        'ein, ohne Anspruch auf eine Punktlandung.',
        'answer': '<p>2027 ist kein Jahr der neuen Fähigkeiten, sondern der Abrechnung. Weltweit werden 4,05 '
                  'Billionen Dollar für KI ausgegeben, 59 Prozent davon für Infrastruktur ' + c('gartner_spend') +
                  '. In Deutschland sind es 40,3 Milliarden Euro, 40 Prozent mehr als 2026 ' + c('bitkom_markt') +
                  '. Gleichzeitig erwartet Gartner, dass mehr als 40 Prozent der Agenten-Projekte bis Ende 2027 '
                  'abgebrochen werden ' + c('gartner_cancel') + ', und bei BARC steht Datenqualität weiter vor '
                  'jeder KI-Technologie ' + c('barc') + '. Die Agenda verschiebt sich von der Einführung zur '
                  'Steuerung: Identitäten für Agenten, Kontextplattformen, Nachweise, Souveränität '
                  + c('gartner_trends') + '.</p>',
        'tldr': [
            'Geld ist da: 4,05 Billionen Dollar weltweit, 40,3 Milliarden Euro in Deutschland. Aber 59 Prozent '
            'der Weltausgaben sind Infrastruktur, also Server, Rechenzentren und Netze ' + c('gartner_spend') + '.',
            'Agenten sind die kleinste und schnellste Kategorie: 30 auf 67 Milliarden Dollar, plus 123 Prozent. '
            'Gleichzeitig erwartet Gartner über 40 Prozent Abbruchquote ' + c('gartner_cancel') + '.',
            'Der Konsens der Häuser ist eng: 2027 entscheidet Governance, nicht Modellqualität '
            + c('forrester_report', 'gartner_trends') + '.',
            'Preise pro Token fallen, Rechnungen steigen. Ein Agent verbraucht ein Vielfaches eines Chats '
            + c('hf_open', 'gartner_spend') + '.',
            'Deutschland wächst von 28,7 auf 40,3 Milliarden Euro, Software plus 65 Prozent, generative KI '
            'macht 40 Prozent der Ausgaben aus ' + c('bitkom_markt') + '.',
        ],
        'sections': [
            {'id': 'lage', 'h2': 'Die Lage zum Jahreswechsel: 4,05 Billionen Dollar und 40,3 Milliarden Euro',
             'html': lage},
            {'id': 'zahlen', 'h2': 'Was die Zahlen messen und was nicht', 'html': zahlen},
            {'id': 'prognosen', 'h2': 'Prognosen im Vergleich: Worin sich Gartner, Forrester und Bitkom einig sind',
             'html': prognosen},
            {'id': 'realitaetscheck', 'h2': 'Realitätscheck: Was 2026 schon sichtbar war', 'html': realitaetscheck},
            {'id': 'hype', 'h2': 'Was 2027 nicht passiert', 'html': hype},
            {'id': 'termine', 'h2': 'Fristen 2027: Was wirklich neu gilt', 'html': termine},
            {'id': 'lesen', 'h2': 'Wie man Prognosen für 2027 liest', 'html': lesen},
        ],
        'faq': faq,
        'sources': [SRC[k] for k in HUB_KEYS],
        'related': ['was-passiert-2027-mit-ki', 'ki-investitionen-2027', 'ki-agenten-2027',
                    'ki-governance-2027', 'ki-budget-2027', 'ki-datenqualitaet-2027'],
        'hub_grid': True,
        'card_kind': 'Überblick',
        'card_title': 'KI-Trends 2027',
        'card_text': 'Die fünf Verschiebungen, die Zahlen und was Hype bleibt.',
    }


Q_KEYS = ['bitkom_markt', 'gartner_spend', 'gartner_cancel', 'gartner_trends', 'forrester_blog', 'barc',
          'mitr_charts', 'mitr_ai2027', 'stanford', 'suleyman', 'eu_aiact', 'iab', 'iw', 'bitkom_handwerk',
          'hf_open', 'bitkom_rz', 'capgemini']


def _qa(q, a, link=None):
    return '<h3>%s</h3><p>%s</p>%s' % (q, a, link or '')


def build_fragen():
    c = Cite(Q_KEYS)

    geld = (
        _qa('Wird 2027 mehr Geld in KI gesteckt?',
            'Ja, und zwar deutlich. Gartner rechnet weltweit mit 4,05 Billionen Dollar, 47,5 Prozent mehr als '
            '2026 ' + c('gartner_spend') + '. In Deutschland sind es nach Bitkom und IDC 40,3 Milliarden Euro, '
            '40 Prozent mehr als die 28,7 Milliarden von 2026 ' + c('bitkom_markt') + '. Der größte Posten ist '
            'Rechenzentrums-Infrastruktur, nicht das, was Beschäftigte als KI-Anwendung sehen: 59 Prozent der '
            'Weltausgaben entfallen darauf ' + c('gartner_spend') + '.',
            ' Mehr dazu im Schwerpunkt unter <a href="/ki-trends-2027#schwerpunkt">Markt und Zahlen</a>.') +
        _qa('Platzt die KI-Blase 2027?',
            'Das kann niemand seriös vorhersagen, und wer es tut, verkauft etwas. Belegbar ist etwas anderes: '
            'Ein großer Teil der Ausgaben ist Infrastruktur, die überwiegend von Cloud-Anbietern bezahlt wird, '
            'und ein wachsender Teil davon ist fremdfinanziert, während der Ertrag zusätzlicher Rechenleistung '
            'sinkt ' + c('mitr_charts') + '. Auf der Anwendungsseite ist das Budget enger als die Erwartungen: '
            'Nur 53 Prozent der Technologiechefs rechnen 2027 mit einem Budget über der Inflationsrate '
            + c('forrester_blog') + '. Die Frage ist deshalb weniger, ob die Blase platzt, als wer die Last '
            'trägt, wenn die Bewertungen sich ändern.') +
        _qa('Wird KI 2027 billiger?',
            'Pro Token ja, in der Summe nein. Offene Modelle liegen laut Hugging Face nur wenige Monate hinter '
            'der geschlossenen Spitze und kosten rund ein Zehntel ' + c('hf_open') + '. Gleichzeitig steigen '
            'die Ausgaben für Agenten und Assistenten um 123 Prozent auf 67 Milliarden Dollar und für '
            'KI-Software um 42 Prozent ' + c('gartner_spend') + '. Der Grund ist der Verbrauch: Ein Agent ruft '
            'Werkzeuge auf, prüft seine Arbeit und braucht dafür ein Vielfaches der Token eines Chats.'))
    technik = (
        _qa('Kommen 2027 die Agenten?',
            'Sie kommen, aber nicht als Fläche. Gartner erwartet 67 Milliarden Dollar Ausgaben für Agenten und '
            'Assistenten, plus 123 Prozent, und das ist gemessen an den Gesamtausgaben die kleinste Kategorie '
            + c('gartner_spend') + '. Gleichzeitig sagt dasselbe Haus, dass über 40 Prozent der '
            'Agenten-Projekte bis Ende 2027 abgebrochen werden ' + c('gartner_cancel') + '. In der Praxis '
            'setzen sich Agenten dort durch, wo ein Ablauf klar begrenzt ist und ein Mensch die Freigabe '
            'behält. Bei den befragten Data- und KI-Fachleuten ist Agentic AI um neun Plätze nach oben '
            'gesprungen ' + c('barc') + '.') +
        _qa('Welche Modelle prägen 2027?',
            'Mehrere nebeneinander. Gartner führt für 2027 große quantitative Modelle, Sprachmodelle mit '
            'Reasoning, Weltmodelle und offene Gewichte als eigene Kategorien ' + c('gartner_trends') + '. '
            'Für die Praxis heißt das: Die Modellwahl wird zur Aufgabe pro Anwendungsfall, nicht zur '
            'Grundsatzentscheidung. Offene Gewichte sind dabei kein Notbehelf mehr, sondern eine '
            'Kostenoption ' + c('hf_open') + '.') +
        _qa('Wird KI 2027 schlauer als der Mensch?',
            'Möglicherweise, aber das ist keine Planungsgrundlage. Microsofts KI-Chef Mustafa Suleyman hält '
            'einen solchen Sprung bis Ende 2027 für möglich und erwartet einen Vorfall mit zeitweisem '
            'Kontrollverlust ' + c('suleyman') + '. Die Stanford-Experten beschreiben für dasselbe Jahr '
            'dagegen Identitäten für Agenten, Nachweise und Aufsicht ' + c('stanford') + '. Beide Annahmen '
            'schließen sich nicht aus, verlangen aber unterschiedliche Vorbereitung. Ein Unternehmen sollte '
            'für den langsameren Fall planen und den schnelleren als Risiko führen.') +
        _qa('Was passiert 2027 mit Rechenzentren und Strom?',
            'Sie werden zum Engpass. Die Investitionen in deutsche Rechenzentren steigen 2026 auf 23,5 '
            'Milliarden Euro, ein Plus von 57 Prozent; der Strombedarf liegt 2026 bei rund 23 '
            'Milliarden Kilowattstunden und soll bis 2030 auf 35 bis 38 Milliarden steigen ' + c('bitkom_rz') +
            '. Weltweit sind 2,4 Billionen Dollar der KI-Ausgaben für Infrastruktur veranschlagt '
            + c('gartner_spend') + '. Wer 2027 Kapazität braucht, verhandelt über Jahre, nicht über Monate.'))
    recht = (
        _qa('Was ändert sich 2027 rechtlich?',
            'Die zweite Welle der KI-Verordnung. Ab 2. August 2027 gelten die Pflichten für Hochrisiko-KI, '
            'die in regulierte Produkte eingebettet ist, ab 2. Dezember 2027 die Regeln für '
            'Hochrisiko-Systeme nach Anhang III, ab 2. August 2028 die zweite Gruppe eingebetteter Systeme '
            + c('eu_aiact') + '. Wichtiger als diese drei Daten ist ein anderes: Die meisten Vorschriften '
            'gelten bereits seit dem 2. August 2026, und die Durchsetzung hat begonnen ' + c('eu_aiact') + '.') +
        _qa('Braucht mein Betrieb 2027 eine KI-Richtlinie?',
            'Wenn Agenten auf eigene Systeme zugreifen, ja. Der Kern ist nicht das Papier, sondern die Frage, '
            'wer handeln darf: Gartner setzt Agenten-Identität 2027 auf die Liste der strategischen Trends, '
            'also eigene Konten, Rechte und Protokolle für Agenten ' + c('gartner_trends') + '. Capgemini '
            'beschreibt die Sicherheitsdebatte als Verschiebung von Erklärbarkeit zu Eindämmung: Es geht '
            'weniger darum, warum ein Modell etwas sagt, als darum, was ein System überhaupt tun darf '
            + c('capgemini') + '. Eine Richtlinie ohne Freigabestufen und Protokolle ist 2027 ein Dokument '
            'ohne Wirkung.') +
        _qa('Gilt das KI-Gesetz 2027 für mein Unternehmen?',
            'Es gilt schon, jedenfalls in Teilen. Seit dem 2. August 2026 gelten die allgemeinen Pflichten, '
            'die Transparenzregeln und die Verbote, und die Aufsicht kann durchsetzen ' + c('eu_aiact') + '. '
            'Was 2027 dazukommt, sind die Hochrisiko-Pflichten, und die treffen nur bestimmte Branchen: '
            'Personal, Bildung, Kreditvergabe, Justiz, Migration sowie Hersteller regulierter Produkte mit '
            'KI-Anteil ' + c('eu_aiact') + '. Für die meisten Betriebe ist 2027 deshalb kein '
            'Hochrisiko-Jahr, sondern ein Nachweisjahr.'))
    arbeit = (
        _qa('Kostet KI 2027 Arbeitsplätze?',
            'Nicht in der Breite. Das IAB kommt für 2026 zu dem Ergebnis, dass KI bisher kein Jobkiller ist, '
            'aber Berufseinsteiger zunehmend trifft ' + c('iab') + '. Das IW findet, die KI-Nähe eines Berufs '
            'war bisher kein Nachteil auf dem Arbeitsmarkt ' + c('iw') + '. Die Stanford-Experten erwarten, '
            'dass 2027 öffentlich anerkannt wird, was die Daten zeigen: 22- bis 25-Jährige in stark '
            'betroffenen Berufen werden seltener eingestellt, erfahrene Kräfte bisher nicht ' + c('stanford') +
            '. Die Belastung ist also ungleich verteilt, nicht allgemein.') +
        _qa('Was heißt das für Handwerk und kleine Betriebe?',
            'Weniger Werkzeugmangel als Wissenslücke. 29 Prozent der Handwerksbetriebe sagen, sie hätten '
            'überhaupt Mitarbeitende, die mit KI umgehen können ' + c('bitkom_handwerk') + '. Gleichzeitig '
            'sind die Einstiegskosten gesunken: Offene Modelle und lokale Installationen brauchen keine '
            'Cloud-Rechnung ' + c('hf_open') + '. Der sinnvolle Einstieg 2027 ist ein einzelner Ablauf mit '
            'klarem Ergebnis, etwa Angebote, Aufmaße oder Telefonannahme, nicht eine Plattform.'))
    praxis = (
        _qa('Was sollte ich 2027 als Erstes tun?',
            'Drei Dinge, in dieser Reihenfolge. Erstens Datenqualität dort reparieren, wo Agenten zugreifen '
            'sollen: Sie steht bei den befragten Fachleuten seit Jahren auf Platz 1, vor jeder '
            'KI-Technologie ' + c('barc') + '. Zweitens Identitäten und Freigaben für Agenten einrichten, '
            'bevor der erste Agent produktiv läuft ' + c('gartner_trends') + '. Drittens das Budget auf '
            'Verbrauch statt auf Lizenzen umstellen, weil Agenten die Rechnung über die Nutzung treiben '
            + c('gartner_spend') + '.') +
        _qa('Woran erkennt man echte KI-Fähigkeiten statt Demo?',
            'An drei Fragen, die jede Demo überlebt oder nicht. Erstens: Welche Aufgabe läuft ohne Eingriff '
            'durch, und wie viele davon werden nachgearbeitet? Zweitens: Was kostet eine einzelne Aktion, '
            'nicht ein Token? Drittens: Wer haftet, wenn der Agent etwas Falsches tut, und wie wird es '
            'protokolliert? Gartner schätzt, dass von den vielen Anbietern, die Agenten versprechen, nur rund '
            '130 als echt anzusehen sind ' + c('gartner_cancel') + '. Wer diese drei Fragen nicht beantworten '
            'kann, hat eine Präsentation gesehen, kein Produkt.'))

    intro = ('<p>Die folgenden vierzehn Fragen sind die, die 2027 am häufigsten gestellt werden: nach Geld, '
             'nach Agenten, nach Recht, nach Arbeitsplätzen und nach dem, was jetzt zu tun ist. Jede Antwort '
             'steht in zwei bis drei Absätzen und nennt ihre Quelle. Wer die Zahlen in voller Länge und mit '
             'allen Tabellen will, liest den <a href="/ki-trends-2027">Überblick zu den KI-Trends 2027</a>. '
             'Die vertiefenden Analysen stehen im Schwerpunkt unter <a href="/ki-trends-2027#schwerpunkt">'
             'allen Seiten dieses Schwerpunkts</a>.</p>')
    schluss = ('<p>Eine Gemeinsamkeit fällt auf, wenn man die vierzehn Antworten nebeneinanderlegt: Fast alle '
               'Fragen laufen auf dieselbe Knappheit hinaus. Nicht Rechenleistung, nicht Modelle, sondern '
               'Kontrolle: Wer darf was tun, wer merkt es, wer haftet. Deshalb steht in fast jeder Antwort '
               'dieses Textes dieselbe Reihenfolge: erst Daten, dann Rechte, dann Geld.</p>')

    return {
        'slug': 'was-passiert-2027-mit-ki',
        'title': 'Was passiert 2027 mit KI? 14 Fragen, klare Antworten',
        'kicker': 'Fragen · KI 2027',
        'section': 'Einordnung',
        'dek': 'Geld, Agenten, Recht, Arbeitsplätze, Preise: die vierzehn Fragen, die 2027 am häufigsten '
               'gestellt werden, jede mit Quelle und kurzer Antwort.',
        'keywords': 'was passiert 2027 mit KI, KI 2027 Fragen, KI Prognose 2027, KI 2027 Unternehmen, '
                    'KI Agenten 2027, KI Gesetz 2027, KI Arbeitsplätze 2027',
        'minutes': 11,
        'hero_alt': 'Eigene Grafik der Redaktion: Titelbild mit der Überschrift „14 Fragen zu KI 2027“ und '
                    'drei Farbbalken.',
        'hero_caption': 'Eigene Grafik (Redaktion). Vierzehn Fragen, die 2027 regelmäßig gestellt werden, '
                        'jede mit Quelle und kurzer Antwort.',
        'answer': '<p>Kurz gesagt: 2027 kommen keine neuen Fähigkeiten, sondern Rechnungen, Regeln und '
                  'Nachweise. Weltweit fließen 4,05 Billionen Dollar in KI ' + c('gartner_spend') + ', in '
                  'Deutschland 40,3 Milliarden Euro ' + c('bitkom_markt') + '. Über 40 Prozent der '
                  'Agenten-Projekte werden bis Ende 2027 abgebrochen ' + c('gartner_cancel') + '. Die '
                  'rechtlich zweite Welle kommt im August und Dezember 2027 ' + c('eu_aiact') + '. Und der '
                  'Preis pro Token sinkt, während die Rechnungen steigen ' + c('hf_open', 'gartner_spend') + '.</p>',
        'tldr': [
            'Mehr Geld, engere Budgets: 4,05 Billionen Dollar weltweit, aber nur 53 Prozent der '
            'Technologiechefs erwarten ein Budget über der Inflation ' + c('forrester_blog') + '.',
            'Agenten wachsen am schnellsten (plus 123 Prozent) und fallen am häufigsten aus (über 40 Prozent '
            'Abbruchquote) ' + c('gartner_cancel', 'gartner_spend') + '.',
            'Rechtlich ist 2027 die zweite Welle, nicht die erste: Die meisten Pflichten gelten seit August '
            '2026 ' + c('eu_aiact') + '.',
            'Kein Massenabbau von Arbeitsplätzen, aber wachsender Druck auf Berufseinsteiger '
            + c('iab', 'stanford') + '.',
        ],
        'sections': [
            {'id': 'geld', 'h2': 'Geld und Markt', 'html': intro + geld},
            {'id': 'technik', 'h2': 'Technik und Modelle', 'html': technik},
            {'id': 'recht', 'h2': 'Recht und Regeln', 'html': recht},
            {'id': 'arbeit', 'h2': 'Arbeit und Betriebe', 'html': arbeit},
            {'id': 'praxis', 'h2': 'Was jetzt zu tun ist', 'html': praxis + schluss},
        ],
        'faq': [
            {'q': 'Welche KI-Trends gelten 2027 als gesichert?',
             'a': 'Gesichert ist die Ausgabenentwicklung, weil sie sich aus laufenden Verträgen und '
                  'Infrastrukturprojekten ergibt. Unsicher ist, wie viel davon in Ergebnisse umschlägt. '
                  'Deshalb sind Ausgabenzahlen die belastbarste und Nutzenzahlen die schwächste Kategorie.'},
            {'q': 'Was ist 2027 in Deutschland anders als im Rest der Welt?',
             'a': 'Der Anteil generativer KI an den Ausgaben ist mit 40 Prozent höher als in der '
                  'Weltbetrachtung, und Software wächst mit 65 Prozent deutlich schneller als Hardware mit '
                  '32 Prozent. Deutschland kauft also eher Anwendungen als Rechenzentren.'},
            {'q': 'Wo finde ich die Zahlen zu KI 2027 mit Quelle?',
             'a': 'In dieser Antwort steht jede Zahl mit Quelle und Abrufdatum, und im Überblick zu den '
                  'KI-Trends 2027 stehen zusätzlich Tabellen mit den Werten für 2026 und 2027 je Segment.'},
        ],
        'sources': [SRC[k] for k in Q_KEYS],
        'related': ['ki-trends-2027', 'ki-agenten-2027', 'ki-governance-2027', 'ki-arbeitsmarkt-2027',
                    'ki-budget-2027'],
        'card_kind': 'Fragen',
        'card_title': 'Was passiert 2027 mit KI?',
        'card_text': 'Die vierzehn häufigsten Fragen, jede in zwei Absätzen beantwortet.',
    }


PAGES.insert(0, build_hub())
PAGES.append(build_fragen())
