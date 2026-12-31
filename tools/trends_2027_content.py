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
 'slug': 'ki-trends-2027',
 'title': 'KI-Trends 2027: Was sich für Unternehmen wirklich ändert',
 'kicker': 'Überblick · KI 2027',
 'section': 'Überblick',
 'dek': 'Was 2027 tatsächlich anders wird: 40,3 Milliarden Euro KI-Ausgaben, Agenten unter Aufsicht, neue Hochrisiko-Fristen und Datenqualität als Engstelle.',
 'keywords': 'KI-Trends 2027, KI 2027, künstliche Intelligenz 2027, KI-Prognose 2027, KI-Ausgaben 2027, KI Unternehmen 2027',
 'minutes': 9,
 'hero_alt': 'Symbolbild: fünf Pfeile laufen auf ein Jahresziel zu, einer davon ist unterbrochen.',
 'hero_caption': 'Eigene Grafik (Redaktion). Fünf Verschiebungen tragen die KI-Agenda 2027, eine davon bricht ab.',
 'answer': '<p>2027 soll das Jahr werden, in dem aus Pilotprojekten Betrieb wird. Bitkom und IDC erwarten 40,3 Milliarden Euro KI-Ausgaben in Deutschland, 40 Prozent mehr als 2026 ' + c(1) + '. Gleichzeitig sagen 57 Prozent der Unternehmen, sie setzten KI ein, aber nur drei Prozent schöpfen das Potenzial nach eigener Einschätzung stark aus ' + c(2) + '. Die technische Agenda bestimmen 2027 deshalb weniger neue Modelle als Kontrolle: Agenten-Identitäten, Kontextplattformen, Datenqualität und Souveränität ' + c(3, 4) + '.</p>',
 'tldr': [
  'Geld ist vorhanden: 40,3 Milliarden Euro KI-Ausgaben 2027 nach 28,7 Milliarden 2026. Generative KI macht 2026 bereits 40 Prozent der Ausgaben aus ' + c(1) + '.',
  'Die Agenda verschiebt sich von der Einführung zur Kontrolle. Gartner setzt für 2027 Agenten-Identität, Kontextplattformen und SovereignTech auf die Liste ' + c(3) + '.',
  'Agenten bleiben das riskanteste Feld: Über 40 Prozent der Projekte werden laut Gartner bis Ende 2027 abgebrochen ' + c(5) + '.',
  'Datenqualität steht bei 1.019 befragten Data- und KI-Fachleuten auf Platz 1, vor jeder KI-Technologie ' + c(4) + '.',
 ],
 'sections': [
  {'id': 'lage', 'h2': 'Die Lage zum Jahreswechsel: viel Geld, wenig Wirkung', 'html':
   '<p>Die deutschen KI-Ausgaben wachsen schneller als der Markt für Bürosoftware je gewachsen ist. 2026 erreichten sie nach Bitkom-Berechnung 28,7 Milliarden Euro, ein Plus von 48 Prozent gegenüber 19,4 Milliarden im Vorjahr. Für 2027 nennt der Verband 40,3 Milliarden Euro, wieder rund 40 Prozent mehr ' + c(1, 2) + '. Das ist die eine Hälfte der Wahrheit.</p>'
   '<p>Die andere Hälfte steht in derselben Erhebung: 57 Prozent der Unternehmen nutzen inzwischen KI, aber nur drei Prozent sagen, sie schöpfen das Potenzial eher stark aus. Kein einziges Unternehmen gibt an, es vollständig zu tun ' + c(2) + '. Ausgaben sind kein Nutzen. Wer 2027 Budget verteidigen muss, wird genau an dieser Stelle gefragt.</p>'
   '<p>Für die Planung heißt das: Die Investitionsbereitschaft ist da, die Geduld nicht mehr unbegrenzt. Wo 2025 noch ein Pilotprojekt als Erfolg galt, zählt 2027 die Zahl der Vorgänge, die ohne Eingriff eines Menschen durchlaufen, und der Anteil, der nachgearbeitet werden muss.</p>'},
  {'id': 'fuenf', 'h2': 'Fünf Verschiebungen, die 2027 tragen', 'html':
   '<div class="table-scroll"><table class="data"><caption>Was sich 2027 verschiebt und woran man es erkennt (eigene Zusammenstellung nach Gartner und BARC)</caption>'
   '<thead><tr><th scope="col">Verschiebung</th><th scope="col">Woran du sie erkennst</th><th scope="col">Was sie für dich bedeutet</th></tr></thead><tbody>'
   '<tr><td class="nw">Von Modellen zu Kontext</td><td>Kontextplattformen, semantische Schichten, Data Contracts</td><td>Der Hebel liegt in deinen Daten, nicht im nächsten Modell ' + c(3) + '</td></tr>'
   '<tr><td class="nw">Von Agenten zu Agenten-Identität</td><td>Eigene Konten, Rechte und Protokolle für Agenten</td><td>Ohne Identität kein Zugriff auf produktive Systeme ' + c(3) + '</td></tr>'
   '<tr><td class="nw">Von Werkzeugen zu Souveränität</td><td>Datenresidenz, europäische Anbieter, Ausstiegsszenarien</td><td>Beschaffung wird politischer, nicht nur technischer ' + c(3, 4) + '</td></tr>'
   '<tr><td class="nw">Von Text zu Zahlen und Sprache</td><td>Quantitative Modelle, Sprachmodelle mit Reasoning</td><td>Prognose und Telefonie werden die nächsten Felder ' + c(3) + '</td></tr>'
   '<tr><td class="nw">Von Grundlagen zu Grundlagen</td><td>Datenqualität bleibt Priorität Nummer eins</td><td>Wer 2026 Daten aufgeräumt hat, ist 2027 schneller ' + c(4) + '</td></tr>'
   '</tbody></table></div>'
   '<p>Gartner sortiert seine zehn strategischen Technologietrends für 2027 in drei Themen: die nicht-textuelle KI-Front, die Kontrollebene für autonome Agenten und dauerhafte Anpassungsfähigkeit. Aus der Einführungsphase wird eine Steuerungsphase: Chief Information Officers entscheiden nicht mehr, ob KI funktioniert, sondern wie sie autonome Systeme sicher skalieren ' + c(3) + '.</p>'
   '<p>Die BARC-Befragung von 1.019 Fachleuten aus Data und KI stützt das aus der Praxisseite. Datenqualitätsmanagement bleibt auf Platz 1, dahinter Datensicherheit und Daten- sowie KI-Governance. Agentic AI und Workflow-Automatisierung springen um neun Plätze nach oben, Datensouveränität steigt neu auf Platz 8 ein ' + c(4) + '.</p>'},
  {'id': 'agenten', 'h2': 'Agenten: von der Demo zur Aufsicht', 'html':
   '<p>Agenten sind 2027 kein Zukunftsthema mehr, sondern ein Kontrollthema. Gartner erwartet, dass mehr als 40 Prozent der Agentic-AI-Projekte bis Ende 2027 abgebrochen werden, wegen steigender Kosten, unklaren Geschäftswerts oder unzureichender Risikokontrolle ' + c(5) + '. Ein großer Teil der Anbieter trägt dazu bei: Von den Tausenden Firmen, die Agenten versprechen, schätzt Gartner nur rund 130 als echt ein. Der Rest betreibt nach Einschätzung der Analysten "Agent Washing", also das Umbenennen von Assistenten, Chatbots und Regelautomatisierung ' + c(5) + '.</p>'
   '<p>Gleichzeitig hält Gartner an der Richtung fest: Bis 2028 sollen 15 Prozent der alltäglichen Arbeitsentscheidungen autonom fallen, 2024 waren es null. Ein Drittel der Unternehmenssoftware soll Agenten enthalten, 2024 war es weniger als ein Prozent ' + c(5) + '. Beides zusammen beschreibt den Widerspruch, in dem viele Häuser 2027 stecken: Die Technik trägt weiter, aber der Ausschuss ist teuer.</p>'
   '<p>Die praktische Konsequenz ist unspektakulär. Agenten gehören dorthin, wo eine Entscheidung ansteht, Automatisierung dorthin, wo ein Ablauf immer gleich ist, und Assistenten dorthin, wo nur nachgeschlagen wird. Wer diese drei Fälle in einem Projekt vermischt, bekommt einen Agenten, der im Zweifel alles ein bisschen macht ' + c(5) + '.</p>'},
  {'id': 'kosten', 'h2': 'Billiger wird das Modell, teurer der Betrieb', 'html':
   '<p>Die Modellpreise fallen weiter, die Infrastruktur zieht an. Offene Modelle liegen laut Hugging Face inzwischen nur noch wenige Monate hinter der geschlossenen Spitze und kosten etwa ein Zehntel. Das Beispiel GLM-5.2 gegen Claude Fable 5: 4,40 Dollar Ausgabepreis je Million Token gegen 50 Dollar, bei einem Sieg auf einer Design-Benchmark ' + c(8) + '. Wer 2027 ein Modell einkauft, zahlt für dieselbe Qualität deutlich weniger als 2026.</p>'
   '<p>Auf der anderen Seite steht der Betrieb. Die Investitionen in deutsche Rechenzentren steigen 2026 auf 23,5 Milliarden Euro, ein Plus von 57 Prozent. Der Strombedarf liegt 2026 bei rund 23 Milliarden Kilowattstunden und soll bis 2030 auf 35 bis 38 Milliarden steigen ' + c(7) + '. Für Anwender heißt das: Rechenzeit in Europa wird knapper und teurer, während die Tokenpreise sinken. Budgets, die nur die API-Zeile enthalten, gehen deshalb regelmäßig schief.</p>'},
  {'id': 'recht', 'h2': 'Was 2027 rechtlich fällig wird', 'html':
   '<p>Der Zeitplan der KI-Verordnung ist seit dem Digital-Omnibus-Paket in Bewegung, aber die Eckpunkte stehen: Die Pflichten für Hochrisiko-KI, die in regulierte Produkte eingebettet ist, gelten ab 2. August 2027. Die Regeln für Hochrisiko-Systeme nach Anhang III folgen am 2. Dezember 2027, die Systeme nach Anhang I am 2. August 2028 ' + c(6) + '. Die Kommission hat vorgeschlagen, die Anwendung an die Verfügbarkeit von Unterstützungswerkzeugen und harmonisierten Normen zu koppeln ' + c(6) + '. Das verschiebt Details, nicht die Richtung.</p>'
   '<p>Für die meisten Betriebe ist 2027 ohnehin kein Hochrisiko-Jahr, sondern ein Nachweisjahr. Die Pflicht zur KI-Kompetenz gilt seit Februar 2025. Wer sie 2027 nicht belegen kann, hat nicht primär ein Rechtsproblem, sondern ein Personalproblem: 29 Prozent der Handwerksbetriebe sagen, sie hätten überhaupt Mitarbeitende, die mit KI umgehen können ' + c(9) + '.</p>'},
 ],
 'faq': [
  {'q': 'Was ist 2027 der wichtigste KI-Trend?', 'a': 'Aus Sicht der Praxis die Kontrolle: Agenten-Identitäten, Freigaben, Protokolle und Datenqualität. Gartner setzt Agenten-Identität und Kontextplattformen auf die Liste der strategischen Technologien für 2027, BARC sieht Datenqualität weiter auf Platz 1 der Prioritäten.'},
  {'q': 'Wie viel geben deutsche Unternehmen 2027 für KI aus?', 'a': 'Bitkom und IDC erwarten 40,3 Milliarden Euro für Software, Dienstleistungen und Hardware, 40 Prozent mehr als 2026. Die Zahl beschreibt Ausgaben, nicht den erzielten Nutzen.'},
  {'q': 'Werden 2027 wirklich so viele Agenten-Projekte scheitern?', 'a': 'Gartner erwartet, dass über 40 Prozent der Agentic-AI-Projekte bis Ende 2027 abgebrochen werden. Die genannten Gründe sind Kosten, unklarer Geschäftswert und fehlende Risikokontrolle. Das ist eine Prognose, keine Messung.'},
  {'q': 'Muss ich 2027 wegen der KI-Verordnung etwas tun?', 'a': 'Das hängt von Rolle und System ab. Hochrisiko-Pflichten für eingebettete Systeme gelten ab 2. August 2027, für Anhang III ab 2. Dezember 2027. Die Pflicht zur KI-Kompetenz gilt bereits seit Februar 2025.'},
 ],
 'sources': [
  {'title': '28,7 Milliarden Euro für KI: Deutscher Markt wächst um 48 Prozent', 'publisher': 'Bitkom e. V.', 'date': '22.09.2026', 'url': 'https://www.bitkom.org/Presse/Presseinformation/Deutscher-KI-Markt-waechst-um-48-Prozent'},
  {'title': 'Bitkom erwartet 2027 sprunghaften Anstieg der KI-Investitionen in Deutschland', 'publisher': 'Reuters über onvista', 'date': '30.12.2026', 'url': 'https://www.onvista.de/news/2026/12-30-bitkom-erwartet-2027-sprunghaften-anstieg-der-ki-investitionen-in-deutschland-0-20-26598233'},
  {'title': 'Top Strategic Technology Trends for 2027', 'publisher': 'Gartner', 'date': '20.10.2026', 'url': 'https://www.gartner.com/en/articles/top-technology-trends-2027'},
  {'title': 'KI-Agenten auf dem Vormarsch, aber Datengrundlagen bleiben 2027 oberste Priorität (Data & AI Trend Monitor 2027)', 'publisher': 'BARC', 'date': '30.11.2026', 'url': 'https://barc.com/de/news/ki-agenten-auf-dem-vormarsch-aber-datengrundlagen-bleiben-2027-oberste-prioritaet-neue-barc-studie/'},
  {'title': 'Gartner Predicts Over 40% of Agentic AI Projects Will Be Canceled by End of 2027', 'publisher': 'Gartner', 'date': '25.06.2025', 'url': 'https://www.gartner.com/en/newsroom/press-releases/2025-06-25-gartner-predicts-over-40-percent-of-agentic-ai-projects-will-be-canceled-by-end-of-2027'},
  {'title': 'Zeitplan für die Umsetzung des EU-KI-Gesetzes', 'publisher': 'Europäische Kommission, AI Act Service Desk', 'date': 'abgerufen 31.12.2026', 'url': 'https://ai-act-service-desk.ec.europa.eu/de/ai-act/timeline/zeitplan-fuer-die-umsetzung-des-eu-ki-gesetzes'},
  {'title': 'KI-Boom treibt Rechenzentren in Deutschland – dennoch bauen USA und China Vorsprung aus', 'publisher': 'Bitkom e. V.', 'date': '03.11.2026', 'url': 'https://www.bitkom.org/Presse/Presseinformation/KI-Boom-treibt-Rechenzentren-in-Deutschland'},
  {'title': 'State of Open Source on Hugging Face: Fall 2026', 'publisher': 'Hugging Face', 'date': '30.11.2026', 'url': 'https://huggingface.co/blog/huggingface/state-of-os-hf-fall-2026'},
  {'title': 'Digitalisierung des Handwerks: Studienbericht 2026', 'publisher': 'Bitkom e. V.', 'date': '2026', 'url': 'https://www.bitkom.org/sites/main/files/2026-01/bitkom-studienbericht-handwerk.pdf'},
 ],
 'related': ['ki-investitionen-2027', 'ki-agenten-2027', 'ki-governance-2027', 'ki-budget-2027', 'ki-datenqualitaet-2027'],
 'hub_grid': True,
 'card_kind': 'Überblick',
 'card_title': 'KI-Trends 2027',
 'card_text': 'Die fünf Verschiebungen des Jahres, mit Zahlen statt Bauchgefühl.',
})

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
