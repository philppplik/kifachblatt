# -*- coding: utf-8 -*-
"""Inhalte fuer den Schwerpunkt KI 2027, Strang Wirtschaft und Analystendaten.

Sechs Seiten: Zahlenuebersicht, Marktprognosen, Verbreitung, Rendite, Branchen, Standort.
Gerendert von tools/kfb_trends_2027_wirtschaft.py.

Zitate im Text als {{quellen-key}} oder {{key1,key2}}; die Aufloesung passiert am Ende
der Datei gegen die sources-Liste der jeweiligen Seite. So bleiben die Nummern stabil,
auch wenn Quellen umsortiert werden.
"""
import re

C = '<sup class="cr"><a href="#q%d">[%d]</a></sup>'
TOKEN = re.compile(r'\{\{([a-z0-9,\-]+)\}\}')


def T(html, keys):
    def rep(m):
        out = []
        for k in m.group(1).split(','):
            k = k.strip()
            if k not in keys:
                raise KeyError('unbekannte Quelle: %s' % k)
            out.append(C % (keys[k], keys[k]))
        return ''.join(out)
    return TOKEN.sub(rep, html)


def bars(title, rows, src, color='#7040cd', cap=None):
    """Horizontales Balkendiagramm im .chart-Muster der Redaktion.
    rows: Liste aus (Label, Wert, Anzeigetext)."""
    mx = max(v for _, v, _ in rows) or 1
    aria = ', '.join('%s: %s' % (l, d) for l, _, d in rows)
    out = ['<figure class="chart"><figcaption class="ch-title">%s</figcaption>' % title]
    out.append('<div class="ch-bars" role="img" aria-label="%s">' % aria.replace('"', ''))
    for label, val, disp in rows:
        w = max(1.0, round(val / mx * 100.0, 1))
        out.append('<div class="ch-row"><span class="ch-lab">%s</span><span class="ch-trk">'
                   '<span class="ch-bar" style="width:%.1f%%;background:%s"></span>'
                   '<span class="ch-val">%s</span></span></div>' % (label, w, color, disp))
    out.append('</div>')
    if cap:
        out.append('<p class="ch-cap">%s</p>' % cap)
    out.append('<p class="ch-src">Quelle: %s · eigene Darstellung</p></figure>' % src)
    return ''.join(out)


def table(caption, head, rows, note=None):
    out = ['<div class="table-scroll"><table class="data"><caption>%s</caption><thead><tr>' % caption]
    out += ['<th scope="col">%s</th>' % h for h in head]
    out.append('</tr></thead><tbody>')
    for r in rows:
        out.append('<tr>' + ''.join('<td%s>%s</td>' % (' class="nw" style="width:auto"' if i == 0 else '', cell)
                                    for i, cell in enumerate(r)) + '</tr>')
    out.append('</tbody></table></div>')
    if note:
        out.append('<p class="method-note">%s</p>' % note)
    return ''.join(out)


PAGES = []

# ---------------------------------------------------------------- 1) Markt
PAGES.append({
 'slug': 'ki-markt-2027',
 'title': 'KI-Markt 2027: 4 Billionen Dollar, drei Prognosen, ein Problem',
 'kicker': 'Markt · KI 2027',
 'section': 'Markt',
 'dek': 'Gartner rechnet 2027 mit 4,05 Billionen Dollar KI-Ausgaben, Forrester mit einem Fünftel aller Technologiebudgets. Beide haben recht, nur nicht über dasselbe. Die Zahlen im Vergleich.',
 'keywords': 'KI-Markt 2027, KI Ausgaben 2027, Gartner KI Prognose, IDC KI Spending, Forrester Predictions 2027, KI Marktvolumen, KI Infrastruktur Ausgaben',
 'minutes': 13,
 'hero_alt': 'Symbolbild: drei unterschiedlich hohe Säulen stehen nebeneinander, die mittlere ist gestrichelt.',
 'hero_caption': 'Eigene Grafik (Redaktion). Drei Institute, drei Zuschnitte: Die Säulen beschreiben dieselbe Welt, aber nicht dieselbe Rechnung.',
 'answer': '<p>Gartner erwartet für 2027 weltweite KI-Ausgaben von 4,05 Billionen Dollar, 47,5 Prozent mehr als 2026. Auf Infrastruktur entfallen davon 2,4 Billionen, also 59 Prozent {{gartner-ai}}. Forrester rechnet damit, dass KI 20 Prozent aller Technologieausgaben der Unternehmen ausmacht, bei einem Gesamtmarkt von 6,1 Billionen Dollar {{forrester}}. Beide Zahlen sind seriös und passen nicht zusammen: Ein Fünftel von 6,1 Billionen sind 1,22 Billionen. Die Differenz ist keine Meinungsverschiedenheit über die Zukunft, sondern über den Zuschnitt der Gegenwart.</p>',
 'tldr': [
  'Gartner: KI-Ausgaben steigen 2026 von 2,746 auf 4,050 Billionen Dollar, ein Plus von 47,5 Prozent. Infrastruktur macht 2,397 Billionen aus, Software 649 Milliarden, Services 746 Milliarden {{gartner-ai}}.',
  'Forrester: KI erreicht 2027 ein Fünftel der Business-Technologieausgaben, der Gesamtmarkt liegt bei 6,1 Billionen Dollar {{forrester}}.',
  'Gartners KI-Infrastruktur (2,4 Billionen) ist größer als seine eigenen Rechenzentrumsausgaben (1,37 Billionen) und IaaS (0,37 Billionen) zusammen. Die beiden Gartner-Prognosen lassen sich deshalb nicht ineinander umrechnen {{gartner-it,gartner-ai}}.',
  'Der deutsche KI-Markt liegt 2027 bei 40,3 Milliarden Euro, rund 1,2 Prozent des Weltmarkts nach Gartners Zuschnitt (eigene Rechnung, Wechselkurs 1,17) {{bitkom-markt,gartner-ai}}.',
 ],
 'sections': [
  {'id': 'drei-zahlen', 'h2': 'Drei Häuser, drei Zahlen, kein Widerspruch', 'html': '''
<p>Wer im Dezember 2026 nach dem KI-Markt 2027 sucht, findet je nach Quelle drei verschiedene Welten. Gartner nennt 4,05 Billionen Dollar KI-Ausgaben {{gartner-ai}}. Forrester nennt 6,1 Billionen Dollar Technologieausgaben insgesamt und einen KI-Anteil von 20 Prozent {{forrester}}. IDC hatte 2025 einen Pfad von 1,3 Billionen Dollar bis 2029 gezeichnet {{idc}}. Die Bitkom-Zahl für Deutschland, 40,3 Milliarden Euro, stammt aus demselben IDC-Spending-Guide, nur für einen nationalen Markt {{bitkom-markt}}.</p>
<p>Die drei Institute stellen unterschiedliche Fragen. Gartner fragt, was Unternehmen, Cloud-Anbieter und Hyperscaler für KI im engeren Sinn ausgeben: Rechenleistung, Modelle, Software, Services. Forrester fragt, welchen Anteil KI an den Technologiebudgets der Unternehmen hat, also an dem Geld, das IT- und Fachabteilungen verantworten. IDC fragt, wie sich der weltweite KI-Markt bis 2029 entwickelt, und zählt dabei Agenten als eigene Kategorie. Dass die Antworten auseinanderliegen, ist erwartbar. Erklärungsbedürftig ist, wie weit sie auseinanderliegen.</p>
''' + table('Drei Prognosen für 2027 im Vergleich (eigene Zusammenstellung)',
            ['Haus', 'Was gemessen wird', 'Wert 2026', 'Wert 2027'],
            [['Gartner (KI)', 'KI-Ausgaben: Infrastruktur, Software, Services, Modelle', '2.746 Mrd. $', '4.050 Mrd. $'],
             ['Gartner (IT)', 'Gesamte IT-Ausgaben', '6.391 Mrd. $', '7.352 Mrd. $'],
             ['Forrester', 'KI-Anteil an Business-Technologieausgaben', '—', '20 % von 6.100 Mrd. $'],
             ['IDC', 'KI- und GenKI-Ausgaben, enger Zuschnitt', '940,5 Mrd. $', '1.300 Mrd. $ (2029)'],
             ['IDC/Bitkom', 'KI-Markt Deutschland', '28,7 Mrd. €', '40,3 Mrd. €']],
            'Die Werte sind nicht ineinander umrechenbar. Methoden: Gartner modelliert Verkaufsdaten von über 1.000 Anbietern, Forrester die Technologiebudgets von Unternehmen, IDC über einen Spending Guide mit 31,9 Prozent jährlichem Wachstum bis 2029.') + '''
<p>Für die Planung ist weniger die Zahl entscheidend als die Frage, die hinter ihr steht. Wer ein Budget verteidigen muss, braucht Forresters Blick: Wie viel von unserem Technologiebudget geht schon in KI, und was davon ist zusätzlich? Wer einen Markt erschließen will, braucht Gartners Blick: Wo wächst die Ausgabe am schnellsten? Und wer wissen will, ob sein eigener Anteil angemessen ist, braucht keine der beiden Zahlen, sondern die eigene Kostenrechnung.</p>'''},
  {'id': 'gartner-ki', 'h2': 'Was Gartner unter KI-Ausgaben versteht', 'html': '''
<p>Gartners KI-Zahlen sind im November 2026 erschienen und deutlich detaillierter als die übliche Schlagzeile. Die Tabelle zeigt, wo die 4,05 Billionen herkommen.</p>
''' + table('Weltweite KI-Ausgaben nach Segment (Gartner, November 2026; eigene Wachstumsrechnung)',
            ['Segment', '2026 (Mrd. $)', '2027 (Mrd. $)', 'Wachstum', 'Anteil 2027'],
            [['KI-Infrastruktur', '1.563', '2.397', '+53,4 %', '59,2 %'],
             ['KI-Services', '576', '746', '+29,5 %', '18,4 %'],
             ['KI-Software', '458', '649', '+41,7 %', '16,0 %'],
             ['KI-Cybersecurity', '51', '86', '+68,6 %', '2,1 %'],
             ['KI-Agenten und Assistenten', '30', '67', '+123,3 %', '1,7 %'],
             ['Generative-KI-Modelle', '28', '51', '+82,1 %', '1,3 %'],
             ['Plattformen für Data Science und ML', '26', '35', '+34,6 %', '0,9 %'],
             ['Plattformen für KI-Anwendungsentwicklung', '10', '12', '+20,0 %', '0,3 %'],
             ['KI-Daten', '3', '6', '+100,0 %', '0,1 %'],
             ['Gesamt', '2.746', '4.050', '+47,5 %', '100 %']],
            'Quelle: Gartner, Pressemitteilung vom 12.11.2026. Wachstum und Anteile sind eigene Rechnungen aus den genannten Werten.') + '''
''' + bars('KI-Ausgaben 2027 nach Segment in Milliarden Dollar',
         [('Infrastruktur', 2397, '2.397'), ('Services', 746, '746'), ('Software', 649, '649'),
          ('Cybersecurity', 86, '86'), ('Agenten', 67, '67'), ('GenKI-Modelle', 51, '51'),
          ('DS/ML-Plattformen', 35, '35')],
         'Gartner, November 2026', color='#7040cd') + '''
<p>Die Verteilung ist die eigentliche Nachricht. Fast sechzig Prozent der KI-Ausgaben sind Infrastruktur: beschleunigte Server, Rechenkapazität, Speicher. Der Markt für Modelle selbst, also das, worüber die Öffentlichkeit spricht, ist mit 51 Milliarden Dollar ein Bruchteil. Selbst wenn man Agenten, Software und Services zusammenzählt, bleibt die Anwendungsebene bei gut einem Drittel der Ausgaben.</p>
<p>Innerhalb der Modelle verschiebt sich etwas. Gartner erwartet, dass domänenspezifische Modelle 2027 um 99 Prozent zulegen, während Foundation-Modelle weiter 81 Prozent der Modellausgaben tragen {{gartner-ai}}. Das passt zu dem, was Unternehmen berichten: Der generische Assistent ist eingeführt, das auf den eigenen Fall trainierte Modell ist der nächste Schritt.</p>
<p>Auffällig ist die Dynamik bei Agenten. 30 auf 67 Milliarden Dollar ist eine Verdopplung in einem Jahr, und das bei einer Technologie, von der Gartner selbst erwartet, dass über 40 Prozent der Projekte bis Ende 2027 abgebrochen werden. Beides ist vereinbar: Ausgaben wachsen, weil viele starten; die Abbruchquote bleibt hoch, weil viele falsch starten.</p>'''},
  {'id': 'gartner-it', 'h2': 'Der Rahmen: 7,35 Billionen IT-Ausgaben', 'html': '''
<p>Gartner veröffentlicht zwei Prognosen, die zusammengehören müssten. Die IT-Prognose vom Oktober 2026 nennt 7,35 Billionen Dollar für 2027, ein Plus von 15 Prozent {{gartner-it}}. Die KI-Prognose vom November nennt 4,05 Billionen. Rechnet man beide zusammen, wären 55 Prozent aller IT-Ausgaben KI-Ausgaben.</p>
''' + table('Weltweite IT-Ausgaben nach Segment (Gartner, Oktober 2026; eigene Wachstumsrechnung)',
            ['Segment', '2026 (Mrd. $)', 'Wachstum 2026', '2027 (Mrd. $)', 'Wachstum 2027'],
            [['Rechenzentren', '879', '+73,8 %', '1.366', '+55,5 %'],
             ['Endgeräte', '847', '+7,2 %', '916', '+8,1 %'],
             ['Software', '1.464', '+15,2 %', '1.679', '+14,6 %'],
             ['Services', '1.557', '+4,4 %', '1.633', '+4,9 %'],
             ['Infrastructure as a Service', '292', '+31,3 %', '367', '+25,7 %'],
             ['Kommunikationsdienste', '1.352', '+4,1 %', '1.391', '+2,9 %'],
             ['Gesamt', '6.391', '+14,5 %', '7.352', '+15,0 %']],
            'Quelle: Gartner, Pressemitteilung vom 21.10.2026. Die Wachstumsraten 2027 sind eigene Rechnungen.') + '''
<p>Der Widerspruch löst sich nicht auf, wenn man die Tabellen nebeneinanderlegt. Gartners KI-Infrastruktur mit 2,397 Billionen Dollar ist größer als Gartners gesamte Rechenzentrumsausgaben (1,366 Billionen) plus IaaS (0,367 Billionen), zusammen 1,733 Billionen. Ein Teil der KI-Infrastruktur wird also in der IT-Prognose anders verbucht, ein Teil ist Investitionskapital von Hyperscalern und Neoclouds, das nicht als klassische IT-Ausgabe erscheint. Gartner beschreibt diesen Effekt selbst: KI-Infrastruktur werde zunehmend als Anlageklasse behandelt, finanziert durch Hyperscaler-Capex, Private Capital und Lieferantenfinanzierung {{gartner-it}}.</p>
<p>Für Leser heißt das: Die 55 Prozent sind keine Messung, sondern das Ergebnis zweier Definitionen. Wer die Zahl zitiert, sollte sie nicht als „mehr als die Hälfte der IT-Ausgaben ist KI“ weitergeben. Sie ist ein Hinweis darauf, dass die Grenze zwischen IT-Ausgaben und Infrastrukturinvestitionen verschwimmt.</p>
<p>Ein zweiter Treiber ist der Preis. Gartner nennt es „Memflation“: Speicherpreise haben sich binnen zwölf Monaten mehr als verdoppelt, die Kosten laufen durch Speicher-, Server-, Netzwerk- und Geräteketten {{gartner-it}}. Ein Teil des Ausgabenwachstums ist also keine zusätzliche Rechenleistung, sondern ein höherer Preis für dieselbe. Wer aus der Ausgabenzahl auf den Ausbau schließt, überschätzt ihn.</p>'''},
  {'id': 'forrester', 'h2': 'Forresters Gegenrechnung: ein Fünftel', 'html': '''
<p>Forrester kommt für dasselbe Jahr auf einen ganz anderen Anteil. Die Prognose für Technologie und Sicherheit 2027 nennt einen Gesamtmarkt von 6,1 Billionen Dollar und erwartet, dass KI 20 Prozent aller Business-Technologieausgaben ausmacht {{forrester}}. Die Chefanalystin Sharyn Leaver formuliert die Folge so: KI werde 2027 einen beispiellosen Anteil der Technologiebudgets beanspruchen und den Druck erhöhen, ihren Wert zu belegen und Kosten, Infrastruktur und Risiko unter Kontrolle zu halten.</p>
<p>Forresters Perspektive ist die des CIO, nicht die des Marktforschers. Gezählt wird, was Unternehmen aus ihren eigenen Budgets für Technologie ausgeben, nicht der Umsatz der Anbieter und nicht die Investitionen der Hyperscaler. Deshalb ist die Zahl kleiner. Sie ist für die Budgetplanung die nützlichere, weil sie die Frage beantwortet, die im Vorstand gestellt wird: Wie viel geben wir aus, und wie viel davon ist neu?</p>
<p>Forrester liefert drei weitere Punkte, die 2027 operativ werden. Ein Viertel der Ausschreibungen für KI-Infrastruktur soll Alternativen zu NVIDIA verlangen, aus Kosten-, Lieferketten- und Souveränitätsgründen. Ein durch KI erzeugter Fehler oder eine Regression soll einen globalen Ausfall über mehrere Branchen auslösen, weil die Geschwindigkeit der KI-gestützten Softwareentwicklung die Testkapazität überholt. Und ein unerwarteter Quantensprung soll die Chefetagen beschäftigen {{forrester}}. Die ersten beiden Punkte sind für Einkauf und Betrieb unmittelbar relevant, der dritte ist eine Wette.</p>'''},
  {'id': 'idc', 'h2': 'IDC: der lange Bogen bis 2029', 'html': '''
<p>IDC ist der Dritte im Bund und der einzige, der eine längere Reihe vorlegt. Der Spending Guide von 2025 erwartet 1,3 Billionen Dollar weltweite KI-Ausgaben bis 2029, mit einem jährlichen Wachstum von 31,9 Prozent. Agentische KI soll bis dahin mehr als 26 Prozent aller IT-Ausgaben ausmachen {{idc}}.</p>
<p>Für 2026 nennt IDC 940,5 Milliarden Dollar KI- und GenKI-Ausgaben {{idc-quanta}}. Das ist weniger als die Hälfte von Gartners 2,746 Billionen im selben Jahr. Der Abstand ist der beste Beleg dafür, wie stark die Zahl von der Abgrenzung abhängt: IDC zählt engere Kategorien und rechnet große Teile der Infrastruktur nicht als KI-Ausgabe. Wer beide Zahlen nebeneinanderlegt, muss das dazusagen. Nach IDC wächst generative KI zudem 2,2-mal so schnell wie der Rest des KI-Stacks, und 83 Prozent der Unternehmen nutzen oder testen agentische KI binnen zwölf Monaten {{idc-quanta}}.</p>
<p>Für Deutschland liefert IDC die Zahlen, die Bitkom veröffentlicht. 2026 sind es 28,7 Milliarden Euro, 48 Prozent mehr als 2025. Software macht mit 16,0 Milliarden den größten Teil aus, Services 6,8 Milliarden, Hardware 5,8 Milliarden. Generative KI verdoppelt sich auf 11,5 Milliarden und erreicht 40 Prozent aller KI-Ausgaben {{bitkom-markt}}.</p>
<p>Hier lohnt ein genauer Blick auf die Definitionen. Bitkoms generative KI umfasst Anwendungen wie ChatGPT, Copilot oder Gemini, also Produkte, während Gartner unter generativen KI-Modellen nur die Modellausgaben von 51 Milliarden Dollar führt {{gartner-ai,bitkom-markt}}. Dieselbe Vokabel, zwei Größenordnungen Unterschied. Wer die 11,5 Milliarden für Deutschland neben die 51 Milliarden für die Welt legt, rechnet Anwendungen gegen Modelle.</p>'''},
  {'id': 'revisionen', 'h2': 'Wie sich Prognosen in drei Monaten verschieben', 'html': '''
<p>Gartner veröffentlicht vierteljährlich. Der Vergleich zweier Ausgaben desselben Jahres ist lehrreicher als jeder Vergleich zwischen Instituten.</p>
''' + table('Gartner-Revisionen 2026 im Quartalsvergleich (Mrd. Dollar)',
            ['Segment', 'Prognose Juli 2026', 'Prognose Oktober 2026', 'Veränderung'],
            [['Rechenzentren', '822', '879', '+6,9 %'],
             ['Endgeräte', '868', '847', '−2,4 %'],
             ['Software', '1.468', '1.464', '−0,3 %'],
             ['Services', '1.570', '1.557', '−0,8 %'],
             ['IaaS', '287', '292', '+1,7 %'],
             ['Kommunikation', '1.354', '1.352', '−0,1 %'],
             ['Gesamt', '6.369', '6.391', '+0,3 %']],
            'Quellen: Gartner Juli 2026 und Oktober 2026. Veränderungen eigene Rechnung.') + '''
<p>In drei Monaten hat Gartner die Rechenzentrumsausgaben um 57 Milliarden Dollar nach oben korrigiert, fast sieben Prozent, während es alle anderen Segmente leicht nach unten nahm. Die Gesamtsumme blieb praktisch gleich. Das ist der Normalfall: Prognosen sind keine Punktschätzungen, sondern Momentaufnahmen einer Modellierung, die sich mit jeder Datenlieferung verschiebt.</p>
<p>Für die Lektüre folgt daraus eine einfache Regel: Wer eine Prognose zitiert, zitiert auch ihr Datum. Die Zahl 7,35 Billionen aus dem Oktober ist nicht wahrer als die 6,37 Billionen aus dem Juli, sie ist nur neuer. Und der Vergleich der beiden zeigt, dass die Unsicherheit über die Verteilung größer ist als die über die Summe.</p>'''},
  {'id': 'deutschland', 'h2': 'Was 40,3 Milliarden im Weltmarkt bedeuten', 'html': '''
<p>Deutschland ist kein KI-Markt, der die Welt bewegt, aber einer mit klarer Struktur. 40,3 Milliarden Euro im Jahr 2027 entsprechen bei einem Wechselkurs von 1,17 rund 47 Milliarden Dollar. Das sind 1,2 Prozent der weltweiten KI-Ausgaben nach Gartners Zuschnitt. 2026 lag das Verhältnis mit 28,7 Milliarden Euro, also rund 34 Milliarden Dollar, bei 1,2 Prozent von 2,746 Billionen. Der Anteil ist bemerkenswert stabil (eigene Rechnung auf Basis {{bitkom-markt,gartner-ai}}).</p>
<p>Interessanter als die Größe ist die Zusammensetzung. In Deutschland entfallen 22,8 der 28,7 Milliarden Euro auf Software und Services, also 79 Prozent. Weltweit sind es nach Gartner 1.034 von 2.746 Milliarden Dollar, also 38 Prozent. Deutschland gibt relativ viel für Anwendungen und relativ wenig für Infrastruktur aus {{bitkom-markt,gartner-ai}}.</p>
''' + bars('Wo das Geld landet: Anwendungen gegen Infrastruktur (Anteil an den KI-Ausgaben)',
         [('Deutschland: Software + Services', 79, '79 %'), ('Welt: Software + Services', 38, '38 %'),
          ('Deutschland: Hardware', 20, '20 %'), ('Welt: Infrastruktur', 57, '57 %')],
         'Bitkom/IDC für Deutschland 2026, Gartner für die Welt 2026; eigene Rechnung', color='#3067ff') + '''
<p>Das ist keine Schwäche, sondern eine Arbeitsteilung. Der Ausbau der Rechenzentren findet dort statt, wo Kapital und Energie billiger sind. Deutschland kauft die Anwendungen. Die Konsequenz ist eine Abhängigkeit, die nicht in der Handelsbilanz steht: Wer die Infrastruktur nicht baut, verhandelt 2027 über Preise und Zugang, statt sie zu setzen. Forrester erwartet genau deshalb, dass ein Viertel der Infrastruktur-Ausschreibungen Alternativen zu NVIDIA verlangt {{forrester}}.</p>
<p>Zweite Konsequenz: Die deutsche Zahl wächst mit einer anderen Mechanik als die Weltzahl. Solange der Weltmarkt über Infrastruktur wächst, wird der Abstand größer, selbst wenn deutsche Unternehmen überdurchschnittlich viel Software kaufen. 40 Prozent Wachstum klingt viel, ist aber langsamer als die 53 Prozent, mit denen die globale Infrastruktur zulegt {{gartner-ai,bitkom-markt}}.</p>'''},
  {'id': 'lesen', 'h2': 'Wie man die Zahl im Einkauf benutzt', 'html': '''
<p>Fünf Regeln, die aus einer Prognose ein brauchbares Argument machen.</p>
<p><b>Erstens: nach dem Zuschnitt fragen.</b> Infrastruktur, Modelle, Anwendungen und Services sind vier verschiedene Märkte mit vier verschiedenen Wachstumsraten. Eine Zahl ohne Segment ist für die Budgetplanung wertlos.</p>
<p><b>Zweitens: die eigene Quote bilden.</b> McKinsey zufolge geben 28 Prozent der Unternehmen mehr als zehn Prozent ihres ICT-Budgets für KI aus {{mckinsey}}. Das ist der einzige Vergleichswert, der wirklich etwas über die eigene Position sagt, weil er dieselbe Einheit benutzt wie das eigene Budget.</p>
<p><b>Drittens: Prognosen als Korridor behandeln.</b> Zwischen Gartners 4,05 Billionen und Forresters 1,22 Billionen liegt der Bereich, in dem sich 2027 wahrscheinlich abspielt. Wer eine Punktzahl in den Antrag schreibt, wird sie im nächsten Quartal verteidigen müssen.</p>
<p><b>Viertens: Preiseffekte herausrechnen.</b> Wenn Speicherpreise sich verdoppeln, wächst die Ausgabe ohne mehr Leistung. Für Kostenvergleiche über die Zeit braucht man Mengen, nicht Beträge {{gartner-it}}.</p>
<p><b>Fünftens: Ausgabe und Nutzen trennen.</b> Keine der zitierten Prognosen sagt etwas über den Nutzen. McKinsey findet 37 Prozent der Unternehmen mit messbarem EBIT-Beitrag, 6 Prozent mit signifikantem {{mckinsey}}. BCG findet 3,6 Prozent Wertbeitrag bei denen, die am P&L messen, gegenüber 1,2 Prozent bei denen, die es nicht tun {{bcg}}. Die Ausgabenzahl ist der Nenner, nicht das Ergebnis.</p>'''},
  {'id': 'grenzen', 'h2': 'Was keine dieser Zahlen sagt', 'html': '''
<p>Alle drei Institute prognostizieren Ausgaben. Keine sagt, ob das Geld richtig eingesetzt wird. Die Lücke zwischen Ausgabe und Wirkung ist 2027 das eigentliche Thema, und sie lässt sich mit Marktzahlen nicht schließen.</p>
<p>Ein Beispiel für die Verzerrung: Wenn ein Unternehmen von einer Lizenz auf tokenbasierte Abrechnung umstellt, steigt die KI-Ausgabe, ohne dass ein einziger zusätzlicher Vorgang bearbeitet wird. Wenn ein Hyperscaler eine Halle baut, die vier Jahre später Miete abwirft, erscheint das 2027 als Ausgabe und 2031 als Umsatz. Beides ist in den Billionen enthalten.</p>
<p>Wer die Marktzahlen für eine Investitionsentscheidung nutzt, sollte sie deshalb als Wetterbericht lesen, nicht als Rechnung. Sie sagen, in welche Richtung sich Budgets verschieben. Ob es in Ihrem Fall regnet, entscheidet Ihre eigene Kostenstelle.</p>'''},
 ],
 'faq': [
  {'q': 'Wie groß ist der KI-Markt 2027?', 'a': 'Nach Gartner 4,05 Billionen Dollar weltweite KI-Ausgaben, ein Plus von 47,5 Prozent gegenüber 2026 {{gartner-ai}}. Forrester erwartet, dass KI 20 Prozent der Business-Technologieausgaben erreicht, was bei 6,1 Billionen Gesamtmarkt etwa 1,22 Billionen Dollar entspricht {{forrester}}. Die Zahlen sind nicht ineinander umrechenbar.'},
  {'q': 'Warum liegen Gartner und Forrester so weit auseinander?', 'a': 'Weil sie unterschiedliche Dinge zählen. Gartner zählt KI-Infrastruktur mit, auch Investitionen von Hyperscalern und Neoclouds; Forrester zählt die Technologiebudgets von Unternehmen. Die Infrastruktur macht bei Gartner 59 Prozent der KI-Ausgaben aus, bei Forrester fällt sie weitgehend aus dem Unternehmensbudget.'},
  {'q': 'Ist KI 2027 mehr als die Hälfte aller IT-Ausgaben?', 'a': 'Nach Gartners eigenen Zahlen wären es 55 Prozent (4,05 von 7,35 Billionen Dollar), nach Forrester 20 Prozent. Der Unterschied ist ein Definitionsproblem: Gartners KI-Infrastruktur ist größer als seine Rechenzentrumsausgaben und IaaS zusammen, die beiden Prognosen sind also nicht deckungsgleich {{gartner-it,gartner-ai}}.'},
  {'q': 'Wie viel gibt Deutschland 2027 für KI aus?', 'a': '40,3 Milliarden Euro, 40 Prozent mehr als 2026. Software macht 16,0 Milliarden aus, Services 6,8, Hardware 5,8 {{bitkom-markt}}. Das sind rund 1,2 Prozent des Weltmarkts nach Gartners Zuschnitt, bei einem Wechselkurs von 1,17 (eigene Rechnung).'},
  {'q': 'Wie verlässlich sind solche Prognosen?', 'a': 'Sie werden quartalsweise revidiert. Zwischen Juli und Oktober 2026 hat Gartner die Rechenzentrumsausgaben für 2026 um 6,9 Prozent nach oben korrigiert, die Gesamtsumme um 0,3 Prozent {{gartner-it,gartner-it-jul}}. Für Planung sind Korridore sinnvoller als Punktzahlen.'},
 ],
 'sources': [
  {'key': 'gartner-ai', 'title': 'Gartner Forecasts AI Infrastructure Spending to Represent 59% of Total Global AI Spending in 2027', 'publisher': 'Gartner', 'date': '12.11.2026', 'url': 'https://www.gartner.com/en/newsroom/press-releases/2026-11-12-gartner-forecasts-artificial-intelligence-infrastructure-spending-to-represent-59-percent-of-total-global-artificial-intelligence-spending-in-2027'},
  {'key': 'gartner-it', 'title': 'Gartner Forecasts Worldwide IT Spending to Grow 15% in 2027, Totaling $7.35 Trillion', 'publisher': 'Gartner', 'date': '21.10.2026', 'url': 'https://www.gartner.com/en/newsroom/press-releases/2026-10-21-gartner-forecasts-worldwide-it-spending-to-grow-15-percent-in-2027-totaling-7-point-35-trillion'},
  {'key': 'gartner-it-jul', 'title': 'Gartner Forecasts Worldwide IT Spending to Grow 14.2% in 2026, Totaling $6.37 Trillion', 'publisher': 'Gartner', 'date': '27.07.2026', 'url': 'https://www.gartner.com/en/newsroom/press-releases/2026-07-27-gartner-forecasts-worldwide-it-spending-to-grow-14-point-2-percent-in-2026-totaling-6-point-37-trillion'},
  {'key': 'forrester', 'title': 'Forrester’s 2027 Technology And Security Predictions: AI Will Account For 20% Of All Business Technology Spend', 'publisher': 'Forrester', 'date': '21.10.2026', 'url': 'https://www.forrester.com/press-newsroom/forresters-2027-technology-and-security-predictions-ai-will-account-for-20-of-all-business-technology-spend/'},
  {'key': 'bitkom-markt', 'title': '28,7 Milliarden Euro für KI: Deutscher Markt wächst um 48 Prozent', 'publisher': 'Bitkom e. V.', 'date': '22.09.2026', 'url': 'https://www.bitkom.org/Presse/Presseinformation/Deutscher-KI-Markt-waechst-um-48-Prozent'},
  {'key': 'idc', 'title': 'IDC: Agentic AI to Dominate IT Budget Expansion, Exceeding 26% of Worldwide IT Spending and $1.3T in 2029', 'publisher': 'IDC über HPCwire', 'date': '26.08.2025', 'url': 'https://www.hpcwire.com/aiwire/2025/08/26/idc-agentic-ai-to-dominate-it-budget-expansion-over-next-5-years-exceeding-26-of-worldwide-it-spending-and-1-3t-in-2029/'},
  {'key': 'idc-quanta', 'title': 'The 2027 AI Investment Case (IDC Quanta Insights Report)', 'publisher': 'IDC', 'date': 'Oktober 2026', 'url': 'https://www.idc.com/wp-content/uploads/2026/10/IDC-Quanta-Insights-Report-AI-Investment-Case-Report.pdf'},
  {'key': 'mckinsey', 'title': 'The State of AI: Global Survey 2026', 'publisher': 'McKinsey & Company', 'date': '25.08.2026', 'url': 'https://www.mckinsey.com/capabilities/quantumblack/our-insights/the-state-of-ai'},
  {'key': 'bcg', 'title': 'The Formula for Agentic AI Value (2026 Applied AI Index)', 'publisher': 'Boston Consulting Group', 'date': '30.09.2026', 'url': 'https://www.bcg.com/publications/2026/the-formula-for-agentic-ai-value'},
 ],
 'related': ['ki-zahlen-2027', 'ki-adoption-2027', 'ki-roi-2027', 'ki-investitionen-2027', 'ki-rechenzentren-2027'],
 'card_kind': 'Markt',
 'card_title': 'KI-Markt 2027',
 'card_text': '4 Billionen Dollar, drei Institute, zwei unvereinbare Definitionen.',
})

# ---------------------------------------------------------------- 2) Verbreitung
PAGES.append({
 'slug': 'ki-adoption-2027',
 'title': 'KI-Nutzung 2027: Warum 37 und 57 Prozent beide stimmen',
 'kicker': 'Verbreitung · KI 2027',
 'section': 'Verbreitung',
 'dek': 'Destatis zählt 37 Prozent der Unternehmen mit KI, Bitkom 57, das IW 61, McKinsey 88. Sechs Erhebungen, sechs Wahrheiten, ein Muster: Es kommt auf die Frage an.',
 'keywords': 'KI-Nutzung 2027, KI Verbreitung Unternehmen, Destatis KI 37 Prozent, Bitkom 57 Prozent, Eurostat KI Unternehmen, KI Adoption Deutschland, KI-Einsatz Statistik',
 'minutes': 14,
 'hero_alt': 'Symbolbild: sechs verschieden hohe Balken stehen auf einer Linie, drei davon mit gestrichelter Oberkante.',
 'hero_caption': 'Eigene Grafik (Redaktion). Sechs Erhebungen, sechs Werte: Die Balken messen nicht dasselbe, auch wenn sie dasselbe Wort benutzen.',
 'answer': '<p>In Deutschland nutzen 37 Prozent der Unternehmen mit mindestens zehn Beschäftigten KI-Technologien, elf Prozentpunkte mehr als 2025 {{destatis}}. Bei Bitkom sind es 57 Prozent der Unternehmen ab 20 Beschäftigten {{bitkom-adoption}}, im IW-Panel 61 Prozent der Industrie und industrienahen Dienstleister {{iw}}. McKinsey kommt weltweit auf 88 Prozent der Organisationen, die KI in mindestens einer Funktion einsetzen {{mckinsey}}. Die Zahlen widersprechen sich nicht. Sie zählen Verschiedenes: unterschiedliche Grundgesamtheiten, unterschiedliche Definitionslisten, unterschiedliche Fragen.</p>',
 'tldr': [
  'Vier deutsche Erhebungen, vier Werte: 37 Prozent (Destatis, ab 10 Beschäftigten), 57 Prozent (Bitkom, ab 20), 61 Prozent (IW, Industrie und industrienahe Dienstleistungen), 73 Prozent (Destatis, nur Großunternehmen ab 250) {{destatis,bitkom-adoption,iw}}.',
  'Die EU liegt 2026 bei 32,5 Prozent, nach 20,0 Prozent 2025 und 13,5 Prozent 2024. Deutschland liegt mit 37 Prozent über dem Schnitt {{eurostat-news,destatis}}.',
  'Größe schlägt Branche: 73 Prozent der Großunternehmen nutzen KI, 49 Prozent der mittleren, 33 Prozent der kleinen {{destatis}}.',
  'Jedes zweite KI-nutzende Unternehmen in Industrie und industrienahen Diensten setzt ausschließlich kostenfreie Tools ein, gemessen an allen Unternehmen sind es 30,4 Prozent {{iw}}.',
 ],
 'sections': [
  {'id': 'sechs-zahlen', 'h2': 'Sechs Zahlen, ein Jahr, sechs Fragen', 'html': '''
<p>Wer im Dezember 2026 eine Präsentation über KI-Verbreitung in Deutschland halten will, kann je nach Quelle fast jeden Wert zwischen 37 und 88 Prozent belegen. Das ist kein Skandal, sondern eine Frage der Erhebung. Die Tabelle ordnet die wichtigsten Werte nach Grundgesamtheit und Definition.</p>
''' + table('Wie verbreitet KI ist: sechs Erhebungen im Vergleich (eigene Zusammenstellung)',
            ['Erhebung (Jahr)', 'Grundgesamtheit', 'Frage und Definition', 'Wert'],
            [['Destatis (2026)', 'Deutschland, ab 10 Beschäftigten', 'Nutzung einer von acht KI-Technologien', '37 %'],
             ['Bitkom (2026)', 'Deutschland, ab 20 Beschäftigten, 603 Befragte', 'Setzt Ihr Unternehmen KI ein?', '57 %'],
             ['IW Köln (2026)', 'Industrie und industrienahe Dienste', 'KI-Einsatz nach Bezugsweg', '61 %'],
             ['Eurostat (2026)', 'EU-27, ab 10 Beschäftigten', 'Nutzung mindestens einer KI-Technologie', '32,5 %'],
             ['McKinsey (2026)', 'Weltweit, 1.719 Organisationen', 'KI in mindestens einer Funktion', '88 %'],
             ['Stanford (2025)', 'Weltweit, Sekundärauswertung', 'KI in mindestens einer Funktion', '88 %']],
            'Die Werte sind nicht direkt vergleichbar. Destatis und Eurostat erheben mit derselben Methode, Bitkom und IW mit eigenen Panels.') + '''
''' + bars('KI-Nutzung: dieselbe Frage, sechs Antworten',
         [('Stanford (Welt, 2025)', 88, '88 %'), ('McKinsey (Welt, 2026)', 88, '88 %'),
          ('IW (Industrie, 2026)', 61, '61 %'), ('Bitkom (DE, 2026)', 57, '57 %'),
          ('Destatis (DE, 2026)', 37, '37 %'), ('Eurostat (EU, 2026)', 32.5, '32,5 %')],
         'Stanford AI Index, McKinsey, IW Köln, Bitkom, Destatis, Eurostat; eigene Darstellung', color='#fa4d4d') + '''
<p>Der Abstand zwischen 37 und 88 Prozent ist der wichtigste Befund dieser Seite. Er entsteht nicht durch Rechenfehler, sondern durch drei Entscheidungen: Wen fragt man, was zählt als Nutzung, und wie fragt man.</p>'''},
  {'id': 'warum', 'h2': 'Warum 37 und 57 beide stimmen können', 'html': '''
<p>Destatis und Bitkom erheben beide in Deutschland, beide 2026, beide mit repräsentativem Anspruch. Trotzdem liegen 20 Prozentpunkte zwischen ihnen. Drei Unterschiede erklären den größten Teil.</p>
<p><b>Die Grundgesamtheit.</b> Destatis beginnt bei zehn Beschäftigten, Bitkom bei zwanzig. Das klingt nach einem kleinen Unterschied, ist aber entscheidend, weil die Nutzung mit der Größe stark steigt. Destatis weist für 2026 aus: 33 Prozent der Unternehmen mit 10 bis 49 Beschäftigten nutzen KI, 49 Prozent der mittleren mit 50 bis 249, 73 Prozent der großen ab 250 {{destatis}}. Die vielen kleinen Betriebe drücken den Schnitt.</p>
<p><b>Die Frage.</b> Destatis legt eine Liste mit acht Technologien vor und fragt, ob eine davon genutzt wird: Textanalyse, Spracherkennung, Text- und Codegenerierung, Bild- und Audiogenerierung, Bilderkennung, maschinelles Lernen, Workflow-Automatisierung, autonome Robotik {{destatis}}. Bitkom fragt offener, ob das Unternehmen KI einsetzt. Wer einen Copilot im Marketing nutzt, aber keine der acht Kategorien wiedererkennt, antwortet bei Destatis womöglich nein und bei Bitkom ja.</p>
<p><b>Das Panel.</b> Bitkoms 603 Unternehmen sind repräsentativ für Unternehmen ab 20 Beschäftigten, aber ein Verbandspanel erreicht andere Betriebe als eine amtliche Stichprobe. Hinzu kommt die Selbstauskunft: Wer gerade zwei Workshops zu KI hatte, ordnet sich eher als Nutzer ein.</p>
<p>Rechnerisch lässt sich der Abstand nicht sauber auflösen. Aus Destatis' 37 Prozent für alle ab zehn Beschäftigten folgt keine belastbare Zahl für die Gruppe ab zwanzig, weil die Verteilung innerhalb der Klasse 10 bis 49 unbekannt ist. Für die Praxis ist der Korridor die ehrliche Antwort: In Deutschland nutzt irgendwo zwischen gut einem Drittel und gut der Hälfte der Unternehmen KI, je nachdem wie streng man zählt. Die 57 Prozent sind die obere Kante, die 37 die untere.</p>
<p>Beide Erhebungen zeigen aber dieselbe Richtung. Destatis: 26 auf 37 Prozent, ein Plus von elf Punkten. Bitkom: 36 auf 57 Prozent, ein Plus von 21 Punkten {{destatis,bitkom-adoption}}. Die Geschwindigkeit unterscheidet sich, der Trend nicht.</p>'''},
  {'id': 'europa', 'h2': 'Europa: ein Drittel, mit großen Unterschieden', 'html': '''
<p>Eurostat erhebt in allen 27 Mitgliedstaaten mit derselben Methode. 2026 nutzten 32,5 Prozent der Unternehmen ab zehn Beschäftigten KI, nach 20,0 Prozent 2025 und 13,5 Prozent 2024 {{eurostat-news}}. Das ist die steilste Kurve, die diese Statistik je hatte: eine Verdopplung in zwei Jahren.</p>
''' + table('KI-Nutzung in Europa 2026 (Unternehmen ab 10 Beschäftigten)',
            ['Land', 'Anteil 2026', 'Veränderung zu 2025'],
            [['Dänemark', '58,8 %', '—'], ['Niederlande', '58,8 %', '+25,5 Pp.'], ['Finnland', '55,1 %', '—'],
             ['Belgien', '50,3 %', '—'], ['Deutschland (Destatis)', '37,0 %', '+11,0 Pp.'], ['EU-27', '32,5 %', '+12,5 Pp.'],
             ['Polen', '17,5 %', '—'], ['Ungarn', '17,5 %', '—'], ['Bulgarien', '17,2 %', '—'], ['Rumänien', '12,0 %', '—']],
            'Quelle: Eurostat 15.12.2026; Deutschland aus der nationalen Destatis-Meldung derselben Erhebung. Nicht für alle Länder sind Veränderungswerte veröffentlicht.') + '''
<p>Vier Länder liegen über 50 Prozent, vier unter 18. Die Spanne ist größer als die zwischen den deutschen Erhebungen. Die Niederlande haben binnen eines Jahres um 25,5 Prozentpunkte zugelegt, Österreich um 18,2, Tschechien um 17,8 {{eurostat-news}}. Deutschland wächst mit elf Punkten im Mittelfeld, liegt aber mit 37 Prozent vier Punkte über dem EU-Schnitt.</p>
<p>Welche Technologien genutzt werden, verschiebt sich. 2026 nutzten 20,8 Prozent der EU-Unternehmen KI zur Analyse geschriebener Sprache, 18,6 Prozent zur Erzeugung von Bildern, Videos und Audio, 15,2 Prozent zur Erzeugung von Text und Code, 12,1 Prozent zur Spracherkennung. Die stärksten Zuwächse hatten Bild- und Audiogenerierung (+9,1 Punkte) und Textanalyse (+9,0) {{eurostat-news}}. Die Bildgenerierung ist damit die Technologie, die den Sprung von 2025 auf 2026 am stärksten getragen hat.</p>'''},
  {'id': 'groesse', 'h2': 'Größe schlägt fast alles', 'html': '''
<p>Der stärkste einzelne Faktor für KI-Nutzung ist nicht die Branche, sondern die Beschäftigtenzahl. Drei Erhebungen mit drei Grundgesamtheiten zeigen denselben Verlauf.</p>
''' + table('KI-Nutzung nach Unternehmensgröße (Anteile in Prozent)',
            ['Erhebung', 'Klein (10–49)', 'Mittel (50–249)', 'Groß (250+)'],
            [['Eurostat, EU 2025', '17,0', '30,4', '55,0'],
             ['Destatis, Deutschland 2026', '33', '49', '73'],
             ['IW Köln, Industrie 2026', '59,8', '74,0', '92,0'],
             ['IW Köln, Industrie 2024', '35,6', '56,1', '66,3']],
            'Quellen: Eurostat-Bericht 2026 (Daten 2025), Destatis 24.11.2026, IW-Kurzbericht 86/2026. Die Erhebungen haben unterschiedliche Grundgesamtheiten.') + '''
''' + bars('KI-Nutzung 2026 nach Größenklasse in Deutschland (Prozent)',
         [('Groß (250+), Destatis', 73, '73'), ('Mittel (50–249), Destatis', 49, '49'),
          ('Klein (10–49), Destatis', 33, '33'), ('Groß, IW (Industrie)', 92, '92'),
          ('Mittel, IW (Industrie)', 74, '74'), ('Klein, IW (Industrie)', 60, '60')],
         'Destatis und IW Köln 2026; eigene Darstellung', color='#f0b429') + '''
<p>Zwischen kleinen und großen Unternehmen liegen bei Destatis 40 Prozentpunkte, bei Eurostat 38, im IW-Panel 32. In allen drei Fällen ist der Abstand größer als der zwischen den meisten Branchen. Wer über KI-Verbreitung spricht, ohne die Größenklasse zu nennen, sagt wenig.</p>
<p>Bemerkenswert ist die Dynamik bei den Großen: Destatis verzeichnet plus 16 Punkte bei Unternehmen ab 250 Beschäftigten, das IW plus 25,7 Punkte bei denselben {{destatis,iw}}. Bei den kleinen sind es plus 10 beziehungsweise plus 24,2 Punkte. Die Großen laufen davon, aber die Kleinen holen schneller auf, als es die absoluten Zahlen vermuten lassen.</p>'''},
  {'id': 'gratis', 'h2': 'Die Gratis-Falle: Nutzung ist nicht Einsatz', 'html': '''
<p>Das IW hat 2026 nicht nur gefragt, ob Unternehmen KI nutzen, sondern wie sie sie beziehen. Das Ergebnis ist der unbequemste Befund der ganzen Debatte: Die Hälfte der KI-nutzenden Unternehmen in Industrie und industrienahen Dienstleistungen setzt ausschließlich kostenfreie Tools ein {{iw}}.</p>
''' + bars('Nur kostenfreie KI-Tools: Anteil der KI-nutzenden Unternehmen (Prozent)',
         [('Kleine Unternehmen (unter 50)', 52, '52'), ('Alle KI-nutzenden Unternehmen', 50, '50'),
          ('Mittlere Unternehmen (50–249)', 29, '29'), ('Große Unternehmen (250+)', 17.5, '17,5')],
         'IW-Kurzbericht 86/2026, Stand 01.12.2026', color='#7040cd') + '''
<p>Gemessen an allen Unternehmen sind 30,4 Prozent reine Gratis-Nutzer, nach 20,4 Prozent im Jahr 2024. Der Anteil unter den Nutzern ist leicht gesunken, von 55,3 auf 50,0 Prozent, aber weil deutlich mehr Unternehmen überhaupt KI nutzen, ist die Gruppe absolut gewachsen {{iw}}.</p>
<p>Das ist aus zwei Gründen relevant. Erstens datenschutzrechtlich: Wer Kundendaten in ein kostenloses Verbrauchertool tippt, hat in der Regel keinen Auftragsverarbeitungsvertrag und keine klare Datenresidenz. Zweitens betriebswirtschaftlich: Ein Gratis-Tool lässt sich nicht in Prozesse einbinden, nicht mit Unternehmensdaten füttern und nicht messen. Die Nutzung wächst also an einer Stelle, an der kein Nutzen entstehen kann.</p>
<p>Die mittleren Unternehmen lösen sich am schnellsten von den Gratis-Tools, ihr Anteil fiel von 43,3 auf 29,0 Prozent. Bei den kleinen bleibt es bei gut der Hälfte {{iw}}. Das ist die Zielgruppe, für die 2027 die Frage nicht lautet, welches Modell, sondern welcher Anbieter mit Vertrag.</p>'''},
  {'id': 'bremsen', 'h2': 'Was bremst, ändert sich mit der Erfahrung', 'html': '''
<p>Die Hindernisse vor dem Einstieg sind andere als die danach. Destatis fragt Unternehmen, die kein KI nutzen, nach den Gründen. Bitkom fragt zusätzlich die Nutzer.</p>
''' + table('Hürden für KI-Einsatz: vor und nach dem Einstieg (Anteile in Prozent)',
            ['Grund', 'Destatis: Nichtnutzer', 'Bitkom: Nichtnutzer', 'Bitkom: Nutzer'],
            [['Fehlendes Wissen / Know-how', '65', '85', '—'],
             ['Datenschutz und Privatsphäre', '61', '—', '66'],
             ['Unklare Rechtslage', '60', '66', '56'],
             ['Schwer kalkulierbare Kosten', '36', '63', '54'],
             ['Inkompatible Systeme', '47', '—', '—'],
             ['Datenverfügbarkeit oder -qualität', '41', '40', '—'],
             ['Fehlende personelle Ressourcen', '—', '51', '—'],
             ['Sorge um Datenabfluss', '—', '—', '45'],
             ['Fehlende Akzeptanz der Beschäftigten', '—', '—', '42']],
            'Quellen: Destatis 24.11.2026 (Unternehmen, die KI in Betracht gezogen haben), Bitkom 14.09.2026. Mehrfachnennungen möglich; Werte nicht für alle Gruppen erhoben.') + '''
<p>Das Muster ist klar und für 2027 wichtig. Vor dem Einstieg dominiert fehlendes Wissen: 85 Prozent der Unternehmen ohne KI nennen es bei Bitkom, 65 Prozent bei Destatis. Nach dem Einstieg verschiebt sich das Problem zu Recht und Datenschutz: 66 Prozent der Nutzer nennen Datenschutzanforderungen, 56 Prozent rechtliche Verunsicherung {{bitkom-adoption,destatis}}.</p>
<p>Für Anbieter und Berater heißt das: Der erste Verkauf ist ein Bildungsthema, der zweite ein Compliance-Thema. Wer beides mit demselben Material bedient, verliert eine der beiden Gruppen.</p>'''},
  {'id': 'hochrechnung', 'h2': 'Was das für 2027 bedeutet', 'html': '''
<p>Eine Prognose wagt diese Seite nicht, aber eine Fortschreibung. Eurostat: 13,5 Prozent 2024, 20,0 Prozent 2025, 32,5 Prozent 2026. Die Zuwächse waren plus 6,5 und plus 12,5 Punkte. Setzt man den letzten Zuwachs linear fort, landet die EU 2027 bei 45 Prozent. Destatis: 26 auf 37 Prozent, plus elf Punkte, was für Deutschland 48 Prozent ergäbe {{eurostat-news,destatis}}. Das ist eine Rechnung, keine Erwartung: Sättigungskurven verlaufen nicht linear, und je näher der Wert an die Gruppe der grundsätzlich interessierten Unternehmen rückt, desto langsamer wird es.</p>
<p>Bitkom liefert die Obergrenze. 57 Prozent nutzen KI, 38 Prozent planen oder diskutieren den Einsatz, vier Prozent sagen, es sei kein Thema {{bitkom-adoption}}. Wenn ein Drittel der Planer 2027 umsetzt, wären es rund 70 Prozent. Wenn die Hälfte umsetzt, 76 Prozent. Die Wahrheit liegt wahrscheinlich zwischen 48 und 65 Prozent, je nach Messmethode.</p>
<p>Wichtiger als die Zahl ist die Zusammensetzung des Zuwachses. 2026 kam er überwiegend von Unternehmen, die ein erstes Tool eingeführt haben. 2027 muss er von Unternehmen kommen, die es in Prozesse einbetten. Dafür gibt es einen Frühindikator: den Anteil der Unternehmen, die mehr als ein Werkzeug nutzen. Bei Bitkom sind die Funktionen mit dem stärksten Zuwachs interne Wissensverwaltung (22 Prozent, Vorjahr 11), eigene Produkte (20, Vorjahr 12) und Vertrieb (14, Vorjahr 5) {{bitkom-adoption}}. Das sind die Stellen, an denen KI aus dem Marketing in die Wertschöpfung wandert.</p>'''},
  {'id': 'messen', 'h2': 'Fünf Regeln für den Umgang mit Adoptionszahlen', 'html': '''
<p><b>Erstens: Grundgesamtheit prüfen.</b> Ab zehn oder ab zwanzig Beschäftigten, Industrie oder alle Branchen, Deutschland oder EU: Ohne diese Angabe ist jede Prozentzahl beliebig.</p>
<p><b>Zweitens: Definition prüfen.</b> Eine Technologieliste (Destatis, Eurostat) misst strenger als eine offene Selbsteinschätzung (Bitkom). Beides ist legitim, aber nicht vergleichbar.</p>
<p><b>Drittens: nach der Tiefe fragen.</b> „Nutzt KI“ kann ein Gratis-Chatbot im Marketing sein oder ein Agent im ERP. Das IW zeigt, dass die Hälfte der Nutzer bei Ersterem steht {{iw}}.</p>
<p><b>Viertens: die Größenklasse mitlesen.</b> Der Unterschied zwischen kleinen und großen Unternehmen ist größer als der zwischen den meisten Branchen {{destatis,eurostat-report}}.</p>
<p><b>Fünftens: Zeitreihen statt Querschnitte.</b> Ein einzelner Wert sagt wenig; die Veränderung sagt viel. Destatis plus elf Punkte, Eurostat plus 12,5, Bitkom plus 21 {{destatis,eurostat-news,bitkom-adoption}}.</p>'''},
 ],
 'faq': [
  {'q': 'Wie viele Unternehmen in Deutschland nutzen 2026 KI?', 'a': 'Nach Destatis 37 Prozent der Unternehmen ab zehn Beschäftigten, nach Bitkom 57 Prozent der Unternehmen ab 20 Beschäftigten. Beide Zahlen sind korrekt, messen aber unterschiedliche Grundgesamtheiten und Definitionslisten {{destatis,bitkom-adoption}}.'},
  {'q': 'Welche Zahl sollte ich in einer Präsentation nennen?', 'a': 'Für eine amtlich belastbare Aussage die 37 Prozent von Destatis mit dem Hinweis „ab zehn Beschäftigten“. Für eine Aussage über den Mittelstand die Bitkom-Zahl mit dem Hinweis „ab 20 Beschäftigten, Verbandspanel“. Wer beides nennt, wird nicht widerlegt.'},
  {'q': 'Wie schnell wächst die KI-Nutzung?', 'a': 'In der EU von 13,5 Prozent (2024) über 20,0 (2025) auf 32,5 Prozent (2026). In Deutschland von 26 auf 37 Prozent. Bitkom verzeichnet einen Anstieg von 36 auf 57 Prozent binnen eines Jahres {{eurostat-news,destatis,bitkom-adoption}}.'},
  {'q': 'Warum nutzen so viele Unternehmen nur kostenfreie Tools?', 'a': 'Weil der Einstieg ohne Beschaffung und ohne Vertrag funktioniert. 50 Prozent der KI-nutzenden Unternehmen in Industrie und industrienahen Diensten setzen ausschließlich auf Gratis-Tools, bei kleinen Unternehmen sind es 52 Prozent {{iw}}. Das begrenzt Nutzen und schafft Datenschutzrisiken.'},
  {'q': 'Was hindert Unternehmen am meisten?', 'a': 'Vor dem Einstieg fehlendes Wissen (85 Prozent bei Bitkom, 65 bei Destatis). Nach dem Einstieg Datenschutz (66 Prozent) und unklare Rechtslage (56 Prozent) {{bitkom-adoption,destatis}}.'},
 ],
 'sources': [
  {'key': 'destatis', 'title': 'Mehr als jedes dritte Unternehmen nutzt 2026 künstliche Intelligenz (Pressemitteilung Nr. 408)', 'publisher': 'Statistisches Bundesamt', 'date': '24.11.2026', 'url': 'https://www.destatis.de/DE/Presse/Pressemitteilungen/2026/11/PD26_408_52911.html'},
  {'key': 'bitkom-adoption', 'title': 'Erstmals nutzt die Mehrheit der Unternehmen KI', 'publisher': 'Bitkom e. V.', 'date': '14.09.2026', 'url': 'https://www.bitkom.org/Presse/Presseinformation/Erstmals-nutzt-Mehrheit-Unternehmen-KI'},
  {'key': 'iw', 'title': 'KI in Unternehmen: Breit genutzt, aber oft nur mit Gratis-Tools (IW-Kurzbericht 86/2026)', 'publisher': 'Institut der deutschen Wirtschaft', 'date': '01.12.2026', 'url': 'https://www.iwkoeln.de/fileadmin/user_upload/Studien/Kurzberichte/PDF/2026/IW-Kurzbericht_2026-KI-Einsatz-in-Unternehmen.pdf'},
  {'key': 'eurostat-news', 'title': '1 in 3 EU businesses used AI in 2026', 'publisher': 'Eurostat', 'date': '15.12.2026', 'url': 'https://ec.europa.eu/eurostat/web/products-eurostat-news/w/ddn-20261215-2'},
  {'key': 'eurostat-report', 'title': 'The use of artificial intelligence technologies in the European Union – Key results, 2026 edition', 'publisher': 'Eurostat', 'date': '26.03.2026', 'url': 'https://ec.europa.eu/eurostat/documents/7870049/23260410/KS-01-26-009-EN-N.pdf'},
  {'key': 'mckinsey', 'title': 'The State of AI: Global Survey 2026', 'publisher': 'McKinsey & Company', 'date': '25.08.2026', 'url': 'https://www.mckinsey.com/capabilities/quantumblack/our-insights/the-state-of-ai'},
  {'key': 'stanford-economy', 'title': 'Economy – The 2026 AI Index Report', 'publisher': 'Stanford HAI', 'date': '2026', 'url': 'https://hai.stanford.edu/ai-index/2026-ai-index-report/economy'},
 ],
 'related': ['ki-markt-2027', 'ki-roi-2027', 'ki-branchen-2027', 'ki-zahlen-2027', 'ki-kleinunternehmen-2027'],
 'card_kind': 'Verbreitung',
 'card_title': 'KI-Nutzung 2027',
 'card_text': '37 oder 57 Prozent? Sechs Erhebungen und was sie wirklich zählen.',
})

# ---------------------------------------------------------------- 3) Rendite
PAGES.append({
 'slug': 'ki-roi-2027',
 'title': 'KI-Rendite 2027: 37 Prozent EBIT, 6 Prozent Spitze, 3,3 Prozent vom Umsatz',
 'kicker': 'Rendite · KI 2027',
 'section': 'Rendite',
 'dek': 'McKinsey findet 37 Prozent mit EBIT-Beitrag, BCG 3,3 Prozent des Umsatzes für KI, Deloitte 28 Prozent mit Umsatzgewinnen. Was die Studien messen, wo sie sich widersprechen und wie eine ehrliche Payback-Rechnung aussieht.',
 'keywords': 'KI ROI 2027, KI Rendite, KI EBIT McKinsey, BCG Applied AI Index, Deloitte State of AI 2026, KI Produktivität, KI Amortisation, KI Investition Nutzen',
 'minutes': 16,
 'hero_alt': 'Symbolbild: eine Treppe aus fünf Stufen, auf der dritten steht ein einzelner Punkt, die oberen zwei sind leer.',
 'hero_caption': 'Eigene Grafik (Redaktion). Viele steigen ein, wenige kommen oben an: Die Verteilung der KI-Rendite ist schiefer als jede Adoptionskurve.',
 'answer': '<p>Der Anteil der Unternehmen, die KI einen messbaren EBIT-Beitrag zuschreiben, liegt bei 37 Prozent und ist seit einem Jahr unverändert; nur 6 Prozent erreichen die Schwelle von mindestens fünf Prozent EBIT-Anteil {{mckinsey}}. BCG zählt 7,5 Prozent „future-built“ und 41 Prozent in der Skalierung, und Unternehmen, die KI am P&L messen, kommen auf 3,6 statt 1,2 Prozent Wertbeitrag {{bcg}}. Deloitte sieht 28 Prozent mit Umsatzgewinnen, nach 20 Prozent im Januar {{deloitte}}. Der Befund ist nicht „KI funktioniert nicht“, sondern „KI funktioniert bei wenigen, und die meisten messen es nicht“.</p>',
 'tldr': [
  'McKinsey: 37 Prozent sehen einen EBIT-Beitrag, 6 Prozent sind Spitzenreiter mit mindestens fünf Prozent EBIT-Anteil. Beide Werte sind seit 2025 unverändert {{mckinsey}}.',
  'BCG: KI-Ausgaben sind von rund einem Prozent auf 3,3 Prozent des Umsatzes gestiegen, 80 Prozent davon außerhalb des IT-Budgets. Wer am P&L misst, kommt auf 3,6 Prozent Wertbeitrag statt 1,2 {{bcg}}.',
  'Deloitte: 81 Prozent berichten schnellere Entscheidungen, 28 Prozent Umsatzgewinne, aber nur 25 Prozent transformieren wirklich, und 44 Prozent kennen ihre Stückkosten nicht {{deloitte}}.',
  'Die berühmte 95-Prozent-Statistik aus dem MIT-Umfeld hält der Prüfung nicht stand: 80 Prozent der Befragten hatten nie einen eigenen Piloten, von den übrigen war rund ein Viertel erfolgreich {{fortune,eightyk}}.',
 ],
 'sections': [
  {'id': 'drei-zahlen', 'h2': 'Die drei Zahlen, um die sich der Streit dreht', 'html': '''
<p>2026 war das Jahr, in dem die KI-Debatte von der Frage „Wie viele nutzen es?“ zur Frage „Was bringt es?“ überging. Drei Erhebungen bestimmen die Antwort, und sie messen unterschiedlich genug, dass man sie nebeneinanderlegen muss.</p>
''' + table('Die drei großen Rendite-Erhebungen 2026 im Vergleich',
            ['Institut', 'Stichprobe', 'Kernmaß', 'Wert (Veränderung)'],
            [['McKinsey', '1.719 Befragte, 97 Länder', 'Anteil mit EBIT-Beitrag durch KI', '37 % (unverändert)'],
             ['McKinsey', 'gleiche Erhebung', '„High Performer“, mind. 5 % EBIT aus KI', '6 % (unverändert)'],
             ['BCG', 'über 1.300 CxOs, 20+ Sektoren', 'KI-Ausgaben als Anteil vom Umsatz', '3,3 % (von rund 1 %)'],
             ['BCG', 'gleiche Erhebung', 'Anteil „future-built“ und „scaling“', '7,5 % und 41 %'],
             ['Deloitte', '3.500 Führungskräfte, 25 Länder', 'Anteil mit Umsatzgewinnen durch KI', '28 % (von 20 %)'],
             ['Deloitte', 'gleiche Erhebung', 'Anteil mit tiefgreifender Transformation', '25 %']],
            'Quellen: McKinsey 25.08.2026, BCG 30.09.2026, Deloitte 29.10.2026. Die Erhebungen sind nicht deckungsgleich; „Wertbeitrag“ ist jeweils unterschiedlich definiert.') + '''
<p>Die drei Zahlen erzählen zusammen eine Geschichte, die keine für sich erzählt. Ausgaben steigen schnell (BCG: 3,3 Prozent vom Umsatz), individueller Nutzen ist breit (McKinsey: 80 Prozent berichten höhere eigene Produktivität), aber der finanzielle Effekt auf Unternehmensebene bewegt sich kaum (McKinsey: 37 Prozent, unverändert). Deloitte zeigt, warum: Der Nutzen kommt zuerst als Geschwindigkeit, nicht als Gewinn.</p>'''},
  {'id': 'mckinsey', 'h2': 'McKinsey: der Nutzen kommt an, aber nicht unten', 'html': '''
<p>McKinsey befragt seit fast einem Jahrzehnt dieselbe Art von Unternehmen und kann deshalb Veränderungen zeigen, nicht nur Zustände. 2026 sind die Zahlen bemerkenswert stabil: 88 Prozent nutzen KI regelmäßig in mindestens einer Funktion, 44 Prozent skalieren sie unternehmensweit, nach 38 Prozent im Vorjahr. 56 Prozent nutzen sie in drei oder mehr Funktionen, nach 51 Prozent {{mckinsey}}.</p>
<p>Auf der Ebene der Beschäftigten sieht es gut aus. 80 Prozent sagen, KI habe ihre individuelle Produktivität verbessert; etwa die Hälfte sagt, sie helfe bei Entscheidungen und beim Erlernen neuer Fähigkeiten. Diese Werte sind über alle Hierarchieebenen hinweg bemerkenswert gleich {{mckinsey}}.</p>
<p>Auf der Ebene des Unternehmens sieht es anders aus. 37 Prozent schreiben KI einen positiven EBIT-Beitrag zu, praktisch unverändert zum Vorjahr. Nur 6 Prozent erfüllen McKinseys Definition eines Spitzenreiters: mindestens fünf Prozent des EBIT aus KI und ein als signifikant beschriebener Effekt {{mckinsey}}.</p>
''' + bars('Wo der KI-Nutzen ankommt (Anteile der Befragten, McKinsey 2026)',
         [('Eigene Produktivität verbessert', 80, '80 %'), ('Bessere Entscheidungen', 50, '50 %'),
          ('EBIT-Beitrag auf Unternehmensebene', 37, '37 %'), ('Signifikanter EBIT-Beitrag (mind. 5 %)', 6, '6 %')],
         'McKinsey State of AI 2026, 1.719 Befragte', color='#3067ff') + '''
<p>Die Lücke zwischen 80 und 6 Prozent ist der eigentliche Befund. Sie bedeutet nicht, dass die individuellen Produktivitätsgewinne erfunden sind, sondern dass sie nicht in der Gewinn- und Verlustrechnung ankommen. McKinsey nennt drei Gründe: fehlende Workflow-Umgestaltung, Kosten, die den Nutzen auffressen, und die Schwierigkeit, Nutzen überhaupt zuzuordnen.</p>
<p>Der Kostendruck ist messbar geworden. Jedes fünfte Unternehmen gibt an, die KI-Nutzung wegen laufender Betriebskosten einzuschränken, Tokenkosten eingeschlossen. Bei den Spitzenreitern betrifft das vor allem Coding-Agenten, wo sie dreimal häufiger von Kostenbremsen berichten als andere {{mckinsey}}. Gleichzeitig planen 60 Prozent, ihre KI-Investitionen im kommenden Jahr zu erhöhen; 28 Prozent geben schon heute mehr als zehn Prozent ihres ICT-Budgets für KI aus.</p>'''},
  {'id': 'bcg', 'h2': 'BCG: die Messmethode erklärt den Unterschied', 'html': '''
<p>BCG stellt die Frage anders. Statt nach dem gefühlten Beitrag fragt der Applied AI Index nach dem Wertbeitrag, der sich am P&L oder an klaren KPIs ablesen lässt, und ordnet Unternehmen in vier Reifegrade.</p>
''' + bars('KI-Reifegrade nach BCG 2026 (Anteile der Unternehmen)',
         [('Skalierung', 41, '41 %'), ('Aufsteigend', 47, '47 %'), ('Future-built', 7.5, '7,5 %'), ('Stagnierend', 4.5, '4,5 %')],
         'BCG Applied AI Index 2026, über 1.300 CxOs', color='#7040cd') + '''
<p>Fast die Hälfte der Unternehmen erzielt heute Wert aus KI, wenn man BCG folgt: 7,5 Prozent gelten als future-built, 41 Prozent als skalierend. Weitere 47 Prozent sind aufsteigend, 4,5 Prozent stagnieren {{bcg}}. Das ist ein optimistischeres Bild als bei McKinsey, und der Unterschied liegt in der Messung: BCG fragt nach realisiertem Wert in konkreten Workflows, McKinsey nach dem Beitrag zum Gesamt-EBIT.</p>
<p>Die interessanteste Zahl ist eine Differenz. Unternehmen, die KI direkt am P&L messen, realisieren 3,6 Prozent Wertbeitrag vom Umsatz; Unternehmen ohne formale Messung kommen auf 1,2 Prozent. Das ist der Faktor drei, und BCG interpretiert ihn nicht als Ursache, sondern als Ausdruck einer Haltung: Wer misst, steuert, und wer steuert, bekommt mehr {{bcg}}. 95 Prozent der future-built-Unternehmen messen über P&L oder klare KPIs.</p>
<p>Auch die Ausgabenstruktur ist aufschlussreich. KI-Ausgaben sind binnen zwei Jahren von rund einem Prozent auf 3,3 Prozent des Umsatzes gestiegen. 80 Prozent davon liegen außerhalb des klassischen IT-Budgets, also in Fachbereichen, Geschäftsmodellen und Schattenbudgets {{bcg}}. Wer 2027 ein KI-Budget plant, plant es deshalb nicht allein.</p>
<p>Bei Agenten ist BCG vorsichtig. 42 Prozent der Unternehmen erwarten, dass Agenten bis 2030 autonom entscheiden, aber nur 5 Prozent haben die nötigen Kontrollen. Unternehmen mit allen sechs Kontrollen erzielen dreimal so viel Agentenwert wie Unternehmen mit einer {{bcg}}. Autonomie ohne Kontrolle ist kein Geschäftsmodell, sondern ein Risiko mit Erwartungswert.</p>'''},
  {'id': 'deloitte', 'h2': 'Deloitte: schnell ja, anders nein', 'html': '''
<p>Deloitte befragt 3.500 Führungskräfte in 25 Ländern und sechs Branchen. Das Ergebnis der Oktober-Erhebung lässt sich in einem Satz zusammenfassen: Die Arbeit wird schneller, aber sie wird nicht anders.</p>
<p>81 Prozent berichten schnellere Entscheidungen und Ausführung. Aber nur 25 Prozent nutzen KI, um das Geschäft tiefgreifend zu verändern, also neue Produkte zu bauen, Kernprozesse neu zu erfinden oder Geschäftsmodelle umzustellen {{deloitte}}. Der Rest beschleunigt bestehende Abläufe. Das ist nicht nichts, aber es erklärt, warum der EBIT-Effekt ausbleibt: Wer einen Prozess beschleunigt, dessen Ergebnis niemand braucht, spart Zeit an der falschen Stelle.</p>
<p>Deloitte zeigt auch, warum die Kostenfrage 2027 eskaliert. 71 Prozent der Unternehmen verfolgen ihre gesamten KI-Ausgaben für Inferenz und API. Aber nur 51 Prozent kennen ihr Tokenvolumen, und nur 44 Prozent kennen die Kosten pro Einheit {{deloitte}}. Wer die Stückkosten nicht kennt, kann nicht entscheiden, welcher Anwendungsfall sich lohnt.</p>
<p>Beim Thema Autonomie ist Deloitte deutlicher als die anderen. 40 Prozent erlauben KI-Systemen, Entscheidungen zu treffen oder Aktionen auszuführen, zumindest in moderatem Umfang. Gleichzeitig sagen 23 Prozent, die Verantwortlichkeit sei unklar, wenn ein System einen negativen Effekt hat {{deloitte}}. Das ist die Lücke, die 2027 Ärger macht: Autonomie ohne Zurechnung.</p>'''},
  {'id': 'evidenz', 'h2': 'Wo der Nutzen wirklich messbar ist', 'html': '''
<p>Jenseits der Unternehmensbefragungen gibt es Aufgabenmessungen, und die sind präziser. Der Stanford AI Index fasst sie zusammen: Produktivitätsgewinne sind dort am größten, wo die Arbeit strukturiert und das Ergebnis leicht überprüfbar ist.</p>
''' + table('Gemessene Produktivitätseffekte nach Tätigkeit',
            ['Tätigkeit', 'Effekt', 'Quelle'],
            [['Kundensupport', '+14 bis +15 %', 'Stanford AI Index 2026'],
             ['Softwareentwicklung', '+26 %', 'Stanford AI Index 2026'],
             ['Marketingtexte', '+50 %', 'Stanford AI Index 2026'],
             ['Produktivität KI-exponierter Unternehmen (Top 20 %)', '+163 % gegenüber 2018', 'PwC AI Jobs Barometer 2026'],
             ['Produktivität KI-exponierter Sektoren', '+34 % gegenüber 2018', 'PwC AI Jobs Barometer 2026'],
             ['Produktivität wenig exponierter Sektoren', '+24 % gegenüber 2018', 'PwC AI Jobs Barometer 2026']],
            'Quellen: Stanford HAI, AI Index 2026 (Economy); PwC, Global AI Jobs Barometer 2026. Die Werte beruhen auf unterschiedlichen Studien und sind nicht addierbar.') + '''
<p>Die Stanford-Zahlen sind der belastbarste Teil der Debatte, weil sie aus kontrollierten Aufgabenvergleichen stammen. Sie zeigen auch die Grenze: Bei Aufgaben, die tieferes Schlussfolgern verlangen, fallen die Gewinne kleiner aus, und es gibt Hinweise darauf, dass starke KI-Nutzung langfristig das Lernen verlangsamt {{stanford-economy}}.</p>
<p>PwC liefert die Unternehmensebene dazu. Unternehmen in den am stärksten KI-exponierten Sektoren erzielten 2025 eine um 34 Prozent höhere Produktivität als 2018, die am wenigsten exponierten 24 Prozent. Die Spitzengruppe der exponierten Unternehmen, die obersten 20 Prozent, kommt auf 163 Prozent {{pwc}}. Gleichzeitig wuchs die Beschäftigung bei den exponierten Unternehmen um 52 Prozent, bei den nicht exponierten um 36 Prozent. KI ersetzt dort also nicht, sie verschiebt.</p>
<p>Für Deutschland gibt es eine weichere, aber nützliche Quelle. Bitkom fragt Unternehmen, die KI einsetzen, nach dem Effekt: 66 Prozent sagen, ihre Wettbewerbsposition habe sich verbessert; 48 Prozent konnten interne Prozesse deutlich beschleunigen; 45 Prozent sehen einen messbaren Beitrag zum Unternehmenserfolg; 36 Prozent haben neue Produkte entwickelt {{bitkom-adoption}}. Das sind Selbsteinschätzungen, aber sie zeigen, dass der Nutzen im Mittelstand ankommt, auch wenn er nicht im EBIT auftaucht.</p>'''},
  {'id': 'mit', 'h2': 'Der MIT-Mythos und was er über die Debatte sagt', 'html': '''
<p>Im August 2025 ging eine Zahl um die Welt: 95 Prozent der generativen KI-Piloten in Unternehmen würden scheitern. Sie wurde von Forbes, Axios, Harvard Business Review und Dutzenden anderen aufgegriffen, trug zu einem Nasdaq-Absturz bei und wurde zur Grundlage der Skepsis-Debatte. Ein Jahr später hat das 80.000-Hours-Podcast-Team die Studie nachgeprüft, und das Ergebnis ist ernüchternd für die Berichterstattung {{eightyk}}.</p>
<p>Was die Studie tatsächlich fand: 80 Prozent der befragten Unternehmen hatten nie einen eigenen, aufgabenspezifischen KI-Piloten gestartet. Von den 20 Prozent, die es taten, war etwa ein Viertel erfolgreich, gemessen an einem hohen Maßstab: ein deutlicher und anhaltender Produktivitäts- oder Gewinneffekt binnen sechs Monaten. Die Grundlage waren 52 Interviews und 153 schriftliche Antworten, nicht die 150 plus 350, von denen die Berichterstattung ausging. Zwei der Autoren arbeiteten an einem Agenten-Framework, das die Studie als Lösung empfahl {{eightyk,fortune}}.</p>
<p>Der Fall ist lehrreich, weil er zeigt, wie eine Zahl ohne ihre Definition Karriere macht. „95 Prozent scheitern“ war eine Fehlinterpretation eines Ergebnisses, das bei richtiger Lesart lautet: Ein Viertel der Unternehmen, die überhaupt einen Piloten wagten, hatte binnen sechs Monaten messbaren Erfolg. Das ist keine Krise, das ist eine normale Trefferquote für ein neues Werkzeug.</p>
<p>Für 2027 heißt das: Wer Renditezahlen zitiert, sollte drei Dinge prüfen. Wie groß war die Stichprobe? Was genau wurde als Erfolg definiert? Und wer hat die Studie bezahlt? Die drei Fragen hätten die 95-Prozent-Debatte verhindert.</p>'''},
  {'id': 'rechnung', 'h2': 'Die Rechnung, die selten jemand macht', 'html': '''
<p>Alle zitierten Studien arbeiten mit Durchschnitten. Die Entscheidung fällt aber im Einzelfall. Deshalb hier ein Modell für einen Prozess, den viele Unternehmen kennen: die Prüfung von Verträgen vor der Unterschrift.</p>
<p>Die Annahmen sind bewusst konservativ und offen gelegt. 300 Verträge pro Monat, 45 Minuten Prüfzeit pro Vertrag, 65 Euro vollkostenbelastete Stunde. Ein KI-Assistent prüft vor und markiert Abweichungen; die Zeitersparnis liegt bei 35 Prozent, 15 Prozent der Fälle müssen nachgearbeitet werden. Die KI kostet 1,80 Euro pro Vertrag, die Plattform 900 Euro im Monat, die Integration einmalig 35.000 Euro.</p>
''' + table('Payback-Modell Vertragsprüfung (eigene Rechnung, Annahmen im Text)',
            ['Position', 'Rechnung', 'Wert pro Monat'],
            [['Ausgangskosten', '300 × 0,75 h × 65 €', '14.625 €'],
             ['Ersparnis bei 35 % Zeitgewinn', '14.625 € × 0,35', '5.119 €'],
             ['KI-Kosten variabel', '300 × 1,80 €', '−540 €'],
             ['Plattform', 'Fixkosten', '−900 €'],
             ['Nacharbeit', '45 Fälle × 10 Min. × 65 €', '−488 €'],
             ['Netto-Effekt', 'Summe', '3.191 €'],
             ['Payback der Integration', '35.000 € ÷ 3.191 €', '11,0 Monate']],
            'Eigene Modellrechnung, keine Messung. Die Annahmen sind der Hebel: Sie stammen aus einer typischen Vertragsprüfung im Mittelstand und müssen für jeden Fall ersetzt werden.') + '''
<p>Entscheidend ist, wie empfindlich das Ergebnis auf die Zeitersparnis reagiert. Die folgende Tabelle zeigt dieselbe Rechnung mit drei Annahmen.</p>
''' + table('Sensitivität: Was eine andere Zeitersparnis aus dem Business Case macht',
            ['Zeitersparnis', 'Nacharbeit', 'Netto pro Monat', 'Payback'],
            [['20 %', '25 % der Fälle', '673 €', '52 Monate'],
             ['35 %', '15 % der Fälle', '3.191 €', '11 Monate'],
             ['55 %', '10 % der Fälle', '6.279 €', '5,6 Monate']],
            'Eigene Rechnung auf Basis derselben Annahmen. Nacharbeit mit 10 Minuten pro Fall und 65 €/h bewertet.') + '''
<p>Die Botschaft ist unbequem: Zwischen einem Geschäft, das sich in fünf Monaten rechnet, und einem, das sich nie rechnet, liegen 35 Prozentpunkte Zeitersparnis. Deshalb ist die einzige Zahl, die vor der Investition zählt, die gemessene Zeitersparnis im eigenen Prozess, nicht die aus der Fallstudie des Anbieters.</p>
<p>Und die Rechnung ist noch zu optimistisch. Sie enthält keine Schulung, keine Governance, keinen Audit, keine Änderung der Freigabeprozesse. BCG beschreibt das Verhältnis mit 10-20-70: zehn Prozent Aufwand für die Algorithmen, zwanzig für Technik und Daten, siebzig für Menschen, Organisation und Prozesse {{bcg}}. Wer die siebzig Prozent nicht budgetiert, bekommt keinen ROI, sondern eine Pilotenleiche.</p>'''},
  {'id': 'fragen', 'h2': 'Fünf Fragen für das nächste Investitionsgespräch', 'html': '''
<p><b>Welche Zahl wird gemessen?</b> Zeit pro Vorgang, Durchlaufzeit, Fehlerquote, Kosten pro Fall oder EBIT? Jede hat eine andere Antwort, und nur eine davon interessiert den Vorstand.</p>
<p><b>Wie hoch ist die Zeitersparnis im eigenen Prozess?</b> Nicht im Referenzkunden des Anbieters. Ein Vorher-Nachher-Test mit 50 Fällen kostet wenig und verhindert die 52-Monats-Überraschung.</p>
<p><b>Was kostet die Nacharbeit?</b> Jede KI-Ausgabe, die geprüft werden muss, verbraucht einen Teil der Ersparnis. 15 Prozent Nacharbeit sind normal, 40 Prozent töten den Case.</p>
<p><b>Wer misst am P&L?</b> BCG zeigt den Faktor drei zwischen Unternehmen mit und ohne formale Messung {{bcg}}. Wer nicht misst, kann 2027 nicht verteidigen, was er 2026 ausgegeben hat.</p>
<p><b>Was passiert bei Erfolg?</b> Der teuerste Fall ist ein Pilot, der funktioniert und nicht skaliert wird. McKinsey findet 20 Prozent, deren Nutzung durch Betriebskosten gebremst wird {{mckinsey}}. Skalierung ist eine Budgetfrage, nicht eine Technikfrage.</p>'''},
 ],
 'faq': [
  {'q': 'Wie viele Unternehmen verdienen mit KI Geld?', 'a': 'Nach McKinsey schreiben 37 Prozent der Unternehmen KI einen EBIT-Beitrag zu, 6 Prozent erreichen einen signifikanten Anteil von mindestens fünf Prozent {{mckinsey}}. BCG zählt fast die Hälfte als wertschöpfend, davon 7,5 Prozent als future-built {{bcg}}. Deloitte sieht 28 Prozent mit Umsatzgewinnen {{deloitte}}. Die Unterschiede liegen in der Definition von Wert.'},
  {'q': 'Was sagt die 95-Prozent-Statistik aus?', 'a': 'Sie ist eine Fehlinterpretation. Die zugrunde liegende Erhebung fand, dass 80 Prozent der befragten Unternehmen nie einen eigenen KI-Piloten gestartet hatten und von den übrigen etwa ein Viertel binnen sechs Monaten erfolgreich war. Die Stichprobe umfasste 52 Interviews und 153 Fragebögen {{eightyk,fortune}}.'},
  {'q': 'Wie schnell amortisiert sich ein KI-Projekt?', 'a': 'Das hängt fast vollständig von der Zeitersparnis im eigenen Prozess ab. Im durchgerechneten Beispiel liegt der Payback bei 35 Prozent Ersparnis bei elf Monaten, bei 20 Prozent bei 52 Monaten und bei 55 Prozent bei 5,6 Monaten (eigene Rechnung, Annahmen im Beitrag).'},
  {'q': 'Warum steigt der EBIT-Anteil nicht, obwohl alle KI nutzen?', 'a': 'Weil individueller Nutzen und Unternehmensergebnis zwei verschiedene Ebenen sind. McKinsey findet 80 Prozent mit höherer persönlicher Produktivität, aber nur 37 Prozent mit EBIT-Beitrag. Deloitte zeigt denselben Effekt: 81 Prozent werden schneller, nur 25 Prozent verändern die Arbeit selbst {{mckinsey,deloitte}}.'},
  {'q': 'Was kostet KI im Verhältnis zum Umsatz?', 'a': 'Nach BCG 3,3 Prozent des Umsatzes, nach rund einem Prozent im Jahr 2025. 80 Prozent dieser Ausgaben liegen außerhalb des IT-Budgets {{bcg}}.'},
 ],
 'sources': [
  {'key': 'mckinsey', 'title': 'The State of AI: Global Survey 2026', 'publisher': 'McKinsey & Company', 'date': '25.08.2026', 'url': 'https://www.mckinsey.com/capabilities/quantumblack/our-insights/the-state-of-ai'},
  {'key': 'bcg', 'title': 'The Formula for Agentic AI Value (2026 Applied AI Index)', 'publisher': 'Boston Consulting Group', 'date': '30.09.2026', 'url': 'https://www.bcg.com/publications/2026/the-formula-for-agentic-ai-value'},
  {'key': 'deloitte', 'title': 'Enterprise AI Enters an ROI Reckoning: More Use, Uneven Value, Reveals Deloitte Survey', 'publisher': 'Deloitte', 'date': '29.10.2026', 'url': 'https://www.deloitte.com/us/en/about/press-room/enterprise-ai-enters-an-roi-reckoning.html'},
  {'key': 'pwc', 'title': 'AI reshapes global labour market into two distinct paths, rewarding human skills: PwC 2026 Global AI Jobs Barometer', 'publisher': 'PwC', 'date': '15.06.2026', 'url': 'https://www.pwc.com/gx/en/news-room/press-releases/2026/pwc-2026-ai-jobs-barometer.html'},
  {'key': 'stanford-economy', 'title': 'Economy – The 2026 AI Index Report', 'publisher': 'Stanford HAI', 'date': '2026', 'url': 'https://hai.stanford.edu/ai-index/2026-ai-index-report/economy'},
  {'key': 'bitkom-adoption', 'title': 'Erstmals nutzt die Mehrheit der Unternehmen KI', 'publisher': 'Bitkom e. V.', 'date': '14.09.2026', 'url': 'https://www.bitkom.org/Presse/Presseinformation/Erstmals-nutzt-Mehrheit-Unternehmen-KI'},
  {'key': 'fortune', 'title': 'MIT report: 95% of generative AI pilots at companies are failing', 'publisher': 'Fortune', 'date': '18.08.2025', 'url': 'https://fortune.com/2025/08/18/mit-report-95-percent-generative-ai-pilots-at-companies-failing-cfo/'},
  {'key': 'eightyk', 'title': 'The story behind the bad AI stat that moved markets and misled millions', 'publisher': '80,000 Hours', 'date': '28.04.2026', 'url': 'https://80000hours.org/podcast/episodes/ai-workplace-mit-study/'},
 ],
 'related': ['ki-markt-2027', 'ki-adoption-2027', 'ki-branchen-2027', 'ki-budget-2027', 'ki-zahlen-2027'],
 'card_kind': 'Rendite',
 'card_title': 'KI-Rendite 2027',
 'card_text': '37 Prozent EBIT, 6 Prozent Spitze: was die Studien messen und was nicht.',
})

# ---------------------------------------------------------------- 4) Branchen
PAGES.append({
 'slug': 'ki-branchen-2027',
 'title': 'KI nach Branchen 2027: Informationstechnik vorn, Bau hinten, Gesundheit dazwischen',
 'kicker': 'Branchen · KI 2027',
 'section': 'Branchen',
 'dek': 'Zwischen 62,5 Prozent in der IT-Branche und 10,8 Prozent am Bau liegt der ganze Spielraum. Was die Branchenzahlen zeigen, wo sie täuschen und welche vier Sektoren 2027 den Ton angeben.',
 'keywords': 'KI nach Branchen 2027, KI Branchen Deutschland, KI Gesundheitswesen, KI Banken, KI Industrie, KI Handel, KI Bau, KI Verbreitung Sektoren',
 'minutes': 15,
 'hero_alt': 'Symbolbild: acht Gebäude unterschiedlicher Höhe stehen in einer Reihe, das erste ragt heraus, die letzten drei sind niedrig.',
 'hero_caption': 'Eigene Grafik (Redaktion). Acht Wirtschaftsabschnitte, ein Gefälle: KI-Verbreitung folgt der Wissensdichte, nicht der Branchengröße.',
 'answer': '<p>Die EU-Statistik zeigt eine Spanne von 62,5 Prozent KI-Nutzung in der Informationstechnik bis 10,8 Prozent im Baugewerbe, jeweils Unternehmen ab zehn Beschäftigten im Jahr 2025 {{eurostat-report}}. In Deutschland nutzen 73 Prozent der Großunternehmen KI, aber nur 33 Prozent der kleinen {{destatis}}. Branchenstudien bestätigen das Bild: Krankenhäuser haben zu 68 Prozent mindestens einen Anwendungsfall, aber nur 12 Prozent im Regelbetrieb {{rolandberger}}; Banken nutzen KI zu über 90 Prozent in Kernbereichen {{visa}}; im Maschinenbau halten 72 Prozent KI für die disruptive Technologie der Branche {{pwc-industrie}}.</p>',
 'tldr': [
  'EU 2025: Information und Kommunikation 62,5 Prozent, freiberufliche und technische Dienstleistungen 40,4, Bau 10,8, Gastgewerbe 12,0, Verkehr 11,2 {{eurostat-report}}.',
  'Gesundheit ist der Sektor mit der größten Lücke zwischen Erwartung und Betrieb: 60 Prozent erwarten starken KI-Einfluss, 12 Prozent haben KI im Regelbetrieb, 93 Prozent keine integrierte Strategie {{rolandberger}}.',
  'Industrie und industrienahe Dienste liegen in Deutschland bei 61 Prozent, bei großen Unternehmen bei 92 Prozent. Jedes zweite nutzende Unternehmen arbeitet nur mit Gratis-Tools {{iw}}.',
  'Die Branche erklärt weniger als die Größe: Der Abstand zwischen kleinen und großen Unternehmen (40 Punkte) ist größer als der zwischen den meisten Branchen {{destatis}}.',
 ],
 'sections': [
  {'id': 'rangliste', 'h2': 'Die Rangliste: ein Gefälle von 5,8 zu 1', 'html': '''
<p>Eurostat erhebt KI-Nutzung nach Wirtschaftsabschnitten. Die Tabelle zeigt die acht größten Kategorien für 2025; für 2026 liegt die EU-Gesamtzahl von 32,5 Prozent vor, die Branchentabelle wird im Dezember noch nicht neu ausgewiesen {{eurostat-report,eurostat-news}}.</p>
''' + table('KI-Nutzung nach Wirtschaftsabschnitt in der EU (Unternehmen ab 10 Beschäftigten, Prozent)',
            ['Wirtschaftsabschnitt', '2023', '2024', '2025'],
            [['Information und Kommunikation', '29,5', '48,7', '62,5'],
             ['Freiberufliche, wissenschaftliche und technische Dienstleistungen', '18,7', '30,5', '40,4'],
             ['Grundstücks- und Wohnungswesen', '8,5', '15,5', '24,8'],
             ['Verwaltungs- und Unterstützungsdienstleistungen', '8,3', '14,3', '19,9'],
             ['Handel; Instandhaltung und Reparatur von Kfz', '6,7', '12,1', '18,6'],
             ['Verarbeitendes Gewerbe', '6,8', '10,6', '17,3'],
             ['Gastgewerbe', '3,8', '6,1', '12,0'],
             ['Baugewerbe', '3,2', '6,1', '10,8']],
            'Quelle: Eurostat, The use of AI technologies in the EU, Ausgabe 2026 (Daten 2025). Energieversorgung lag 2025 bei 33,6 Prozent, Verkehr und Lagerhaltung bei 11,2 Prozent.') + '''
''' + bars('KI-Nutzung nach Branche in der EU 2025 (Prozent der Unternehmen)',
         [('Information und Kommunikation', 62.5, '62,5'), ('Freiberufliche Dienste', 40.4, '40,4'),
          ('Energieversorgung', 33.6, '33,6'), ('Grundstückswesen', 24.8, '24,8'),
          ('Verwaltungsdienste', 19.9, '19,9'), ('Handel', 18.6, '18,6'),
          ('Verarbeitendes Gewerbe', 17.3, '17,3'), ('Gastgewerbe', 12.0, '12,0'),
          ('Verkehr und Lager', 11.2, '11,2'), ('Bau', 10.8, '10,8')],
         'Eurostat, Ausgabe 2026 (Daten 2025)', color='#fa4d4d') + '''
<p>Die Spanne beträgt 5,8 zu 1. Das ist mehr, als die meisten Branchenberichte vermuten lassen, und es ist ein stabiles Muster: Schon 2023 lag die Informationstechnik fast neunmal so hoch wie das Baugewerbe. Die Reihenfolge hat sich nicht verschoben, nur das Niveau.</p>
<p>Die drei Gewinner der Jahre 2024 und 2025 sind aufschlussreich. Information und Kommunikation legte um 33 Punkte zu, die freiberuflichen Dienste um 21,7, das Grundstückswesen um 16,3 {{eurostat-report}}. Es sind die Branchen, in denen das Produkt selbst digital ist oder in denen Text das Rohmaterial ist. Wo das Ergebnis ein Dokument, ein Code oder eine Bewertung ist, lässt sich KI unmittelbar anschließen.</p>
''' + table('Branchenstudien 2026 im Vergleich (eigene Zusammenstellung)',
            ['Sektor', 'Studie und Stichprobe', 'Kernzahl', 'Quelle'],
            [['Krankenhäuser', 'Roland Berger, knapp 600 Häuser', '68 % irgendwo, 12 % im Regelbetrieb', '{{rolandberger}}'],
             ['Banken', 'Visa, 325 Entscheider, 17 Märkte', 'über 90 % in Kernbereichen', '{{visa}}'],
             ['Maschinenbau', 'PwC, Barometer Q1/2026', '72 % sehen KI als disruptiv', '{{pwc-industrie}}'],
             ['Industrie', 'IW, Kurzbericht 86/2026', '61 % Nutzung, 50 % nur Gratis-Tools', '{{iw}}'],
             ['Handwerk', 'Bitkom, Studie 2025', '4 % Nutzung, 84 % kein Thema', '{{bitkom-handwerk}}'],
             ['Onlinehandel', 'Bitkom, Umfrage 2026', '61 % sehen Wettbewerbsvorteil', '{{bitkom-commerce}}']],
            'Die Studien haben unterschiedliche Stichproben und Definitionen. Die Werte sind nicht mit der Eurostat-Statistik vergleichbar.')},
  {'id': 'wissen', 'h2': 'Warum Wissensbranchen vorn liegen', 'html': '''
<p>Die Informationstechnik ist kein normaler Sektor in dieser Statistik. Sie ist zugleich Nutzer und Lieferant. Wer KI-Systeme baut, setzt sie zuerst im eigenen Haus ein, und die Schwelle ist niedrig, weil Kompetenz, Datenzugang und Experimentierfreiraum zusammenkommen. Dass 62,5 Prozent der IT-Unternehmen KI nutzen, sagt deshalb mehr über die Branche als über den Markt.</p>
<p>Die freiberuflichen und technischen Dienste sind der interessantere Fall. Steuerberater, Architekten, Ingenieure, Unternehmensberater: Ihre Arbeit besteht zu großen Teilen aus Text, Recherche und Standarddokumenten, also aus genau den Aufgaben, an denen Sprachmodelle 2026 gut sind. Der Sprung von 30,5 auf 40,4 Prozent in einem Jahr ist der zweitgrößte in der Statistik {{eurostat-report}}.</p>
<p>Für 2027 ist die relevante Frage nicht, ob diese Branchen weiter wachsen, sondern ob sie die Grenze erreichen, an der KI nicht mehr einzelne Aufgaben, sondern die Leistungserbringung verändert. Ein Steuerberater, der 40 Prozent seiner Routinearbeit automatisiert, verkauft weiter Stunden. Ein Steuerberater, der die Beratung pauschal abrechnet, verkauft ein Ergebnis. Nur im zweiten Fall wird die Produktivität zum Preisvorteil.</p>'''},
  {'id': 'industrie', 'h2': 'Industrie: hohe Erwartung, mittlere Umsetzung', 'html': '''
<p>Deutschlands Industrie ist der Sektor, in dem die Zahlen am weitesten auseinanderliegen. Das IW findet 61 Prozent KI-Nutzung bei Industrie und industrienahen Dienstleistungen, mit 92 Prozent bei großen und 59,8 Prozent bei kleinen Unternehmen {{iw}}. Gleichzeitig zeigt das PwC-Maschinenbau-Barometer für das erste Quartal 2026 eine durchschnittliche Kapazitätsauslastung von 81 Prozent, den dritten Jahreswert in Folge unter 90 Prozent. 81 Prozent der Befragten nennen Kostendruck als größtes Wachstumshindernis {{pwc-industrie}}.</p>
<p>In dieser Lage ist KI kein Zukunftsthema, sondern ein Kostenthema. 72 Prozent der deutschen Maschinenbauer halten KI für die disruptive Technologie der Branche, deutlich vor Robotik (39 Prozent) und 3D-Druck (37 Prozent) {{pwc-industrie}}. Die VDMA-Studie mit Strategy& beziffert das Potenzial von 45 konkreten GenKI-Anwendungsfällen auf 10,7 Prozentpunkte Marge, hochgerechnet rund 28 Milliarden Euro zusätzlichen Gewinn pro Jahr. Der Haken steht in derselben Studie: Die meisten Unternehmen setzen KI bisher in unterstützenden Funktionen ein, in Personal, IT und Verwaltung, nicht in der Wertschöpfung {{pwc-industrie}}.</p>
<p>Das deckt sich mit McKinseys Funktionsdaten. Kostenreduktion durch KI wird am häufigsten aus Supply Chain, Service Operations und Fertigung berichtet, Umsatzgewinne aus Marketing und Vertrieb sowie Produktentwicklung {{mckinsey}}. Die Industrie hat also beides: die größten Kostenhebel und die größte Lücke zwischen Anspruch und Anwendung.</p>'''},
  {'id': 'gesundheit', 'h2': 'Gesundheit: 68 Prozent irgendwo, 12 Prozent im Betrieb', 'html': '''
<p>Der Krankenhaus IT-Monitor 2026 von Roland Berger befragte knapp 600 Geschäftsführungen und IT-Leitungen im deutschen Krankenhausmarkt. Das Ergebnis ist die klarste Beschreibung eines Sektors, der KI will und nicht liefert.</p>
<p>68 Prozent der Häuser setzen KI an mindestens einer Stelle des Patientenpfads ein. Aber nur 12 Prozent haben Anwendungen fest in die Abläufe mehrerer klinischer oder administrativer Bereiche integriert. 51 Prozent testen in einzelnen Bereichen, 28 Prozent nutzen regelmäßig in ausgewählten Bereichen. 93 Prozent der Häuser fehlt eine integrierte KI-Strategie {{rolandberger}}.</p>
<p>Die Hindernisse sind nicht die Ärzte. 77 Prozent nennen begrenzte personelle Ressourcen oder fehlende KI-Kompetenz, 73 Prozent IT-Systeme, die Daten nicht austauschen können, 62 Prozent Bedenken zur Datensicherheit, 50 Prozent unzureichende Datenqualität. Mangelnde Akzeptanz im klinischen Alltag nennen nur 8 Prozent {{rolandberger}}. Die Bremse sitzt in der IT-Ausstattung: Im Durchschnitt entfallen 1,5 Prozent der Vollzeitstellen auf die IT, und in nur 8 Prozent der Häuser sitzt die IT-Leitung im Vorstand.</p>
<p>Der Nutzen ist trotzdem belegt. Der Stanford AI Index berichtet, dass Ärzte in mehreren Kliniksystemen bis zu 83 Prozent weniger Zeit für Dokumentation aufwenden, wenn KI die Notizen schreibt. Gleichzeitig zeigt eine Auswertung von über 500 klinischen KI-Studien, dass fast die Hälfte mit Prüfungsfragen statt echten Patientendaten arbeitet und nur 5 Prozent echte klinische Daten verwenden {{stanford-economy}}. Die Evidenz ist also dort stark, wo sie den Alltag betrifft, und schwach, wo sie die Zulassung betrifft.</p>'''},
  {'id': 'finanzen', 'h2': 'Finanzen: hohe Nutzung, schmaler Fokus', 'html': '''
<p>Banken sind der Sektor, in dem KI am breitesten angekommen ist. Die Visa-Erhebung unter 325 Bankentscheidern aus 17 europäischen Märkten findet über 90 Prozent, die KI in zentralen Geschäftsbereichen einsetzen. 86 Prozent erwarten tiefgreifende Veränderungen im Privatkundengeschäft bis 2030, 61 Prozent erwarten Marktanteilsverschiebungen zugunsten früher Investoren {{visa}}.</p>
<p>Innerhalb Europas gibt es jedoch große Unterschiede, und Deutschland fällt durch eine Engführung auf. 77 Prozent der deutschen Bankmanager nennen Kostensenkung als Hauptziel, gegenüber 63 Prozent im europäischen Schnitt. Kundenerlebnis (60 Prozent) und neue Geschäftsmodelle (57 Prozent) liegen darunter, Betrugsprävention bei 29 Prozent, während es in Großbritannien 63 Prozent sind {{visa}}. KI im Kundenservice nutzen 80 Prozent der deutschen Banken, in Italien 94 Prozent. Bei Krediten und Finanzierungen sind es 66 Prozent in Deutschland und 81 Prozent in den nordischen Ländern.</p>
<p>Das Hindernis ist auch hier die Altlast. 54 Prozent der deutschen und britischen Bankmanager nennen veraltete IT-Infrastruktur als zentrale Bremse für datenintensive KI-Anwendungen {{visa}}. McKinsey ergänzt, dass Versicherungen, Pharma und Banken am häufigsten zusätzliche Investitionen planen {{mckinsey}}. Der Sektor hat also Budget und Willen, aber ein Integrationsproblem.</p>'''},
  {'id': 'handel', 'h2': 'Handel: Wettbewerbsvorteil ja, Umbau nein', 'html': '''
<p>Im Handel ist KI zuerst im Marketing angekommen. 61 Prozent der Onlinehändler sagen in einer Bitkom-Umfrage, der Einsatz von KI bringe einen Wettbewerbsvorteil. Der Schwerpunkt liegt auf Produktbeschreibungen, personalisierter Ansprache, Dialogkampagnen und Sortimentsentscheidungen {{bitkom-commerce}}.</p>
<p>Die EU-Statistik zeigt für Handel 18,6 Prozent Nutzung im Jahr 2025, knapp über dem verarbeitenden Gewerbe und deutlich unter den Wissensbranchen {{eurostat-report}}. McKinsey bestätigt das Muster: Umsatzgewinne durch KI werden am häufigsten in Marketing und Vertrieb berichtet, Kostenreduktion dagegen in Supply Chain und Service {{mckinsey}}.</p>
<p>Der nächste Schritt heißt Agentic Commerce: KI-Agenten, die im Auftrag von Kunden Preise vergleichen, Verfügbarkeiten prüfen und Bestellungen auslösen. Für Händler verschiebt das die Machtbalance, weil der Einkauf nicht mehr über die eigene Website führt. Wer 2027 von Agenten gefunden werden will, braucht strukturierte Produktdaten, nicht nur schöne Bilder. Bitkom hat dazu im April 2026 ein Whitepaper veröffentlicht, das die Anwendungsfälle sortiert {{bitkom-commerce}}.</p>'''},
  {'id': 'bau', 'h2': 'Bau, Verkehr, Gastgewerbe: die untere Kante', 'html': '''
<p>Die drei Schlusslichter der EU-Statistik sind Bau (10,8 Prozent), Verkehr und Lagerhaltung (11,2) und Gastgewerbe (12,0) {{eurostat-report}}. Es sind Branchen mit vielen kleinen Einheiten, geringer IT-Ausstattung und einer Arbeit, die zu großen Teilen aus körperlicher Tätigkeit und Kundenkontakt besteht.</p>
<p>Im deutschen Handwerk ist die Lage noch extremer. Die Bitkom-Studie zur Digitalisierung des Handwerks findet 4 Prozent KI-Nutzer, 9 Prozent Planer und 84 Prozent, für die KI kein Thema ist. Gleichzeitig sagen 35 Prozent, frühzeitige KI-Nutzung verschaffe einen Wettbewerbsvorteil, 33 Prozent erwarten, dass KI das Geschäftsmodell komplett verändert, und 41 Prozent rechnen mit Stellenabbau. Nur 29 Prozent haben Mitarbeitende, die mit KI umgehen können {{bitkom-handwerk}}.</p>
<p>Der Widerspruch ist der gleiche wie überall, nur stärker: hohe Erwartung, niedrige Ausstattung. Der Unterschied ist, dass im Handwerk der Nutzen oft unmittelbar messbar wäre, weil es um Angebote, Aufmaße, Dokumentation und Rechnungen geht. Genau diese Aufgaben sind heute mit Sprachmodellen gut zu bearbeiten. Es fehlt nicht die Technik, es fehlt die Zeit, sie einzuführen.</p>'''},
  {'id': 'energie', 'h2': 'Energie: der stille Dritte', 'html': '''
<p>Ein Sektor wird in der Debatte regelmäßig übersehen: die Energieversorgung. Mit 33,6 Prozent KI-Nutzung im Jahr 2025 liegt sie in der EU hinter der Informationstechnik und den freiberuflichen Diensten, aber deutlich vor Handel und Industrie {{eurostat-report}}. Das ist plausibel: Lastprognosen, Netzüberwachung, Wartung von Anlagen und Dokumentation sind datenintensive, gut messbare Aufgaben.</p>
<p>Für 2027 ist die Energiebranche aus einem anderen Grund relevant. Sie ist die Branche, die den Ausbau der Rechenzentren mit Strom versorgt und gleichzeitig selbst KI für Netze und Prognosen nutzt. Wer über KI-Ausgaben spricht, spricht über Strompreise; wer über Strompreise spricht, landet bei der Frage, wo Rechenzentren gebaut werden. Die Energiewirtschaft ist damit der Sektor, in dem sich Infrastrukturpolitik und Anwendungsnutzen treffen.</p>'''},
  {'id': 'was-fehl', 'h2': 'Was die Branchenzahlen nicht zeigen', 'html': '''
<p>Branchenzahlen sind ein grobes Werkzeug. Vier Einschränkungen sollte man kennen.</p>
<p><b>Erstens: Die Größe erklärt mehr als die Branche.</b> Zwischen kleinen und großen Unternehmen liegen in Deutschland 40 Prozentpunkte, zwischen den Branchen in der EU maximal 52. Beide Effekte überlagern sich, und in der Statistik ist die Branche oft nur ein Stellvertreter für Betriebsgröße und Digitalisierungsgrad.</p>
<p><b>Zweitens: Nutzung ist nicht Wertschöpfung.</b> Keine der zitierten Erhebungen sagt, wie viel Gewinn eine Branche mit KI macht. BCG findet in allen 20 untersuchten Sektoren mindestens ein Unternehmen, das Wert realisiert {{bcg}}. Die Branche bestimmt also nicht den Erfolg, sie bestimmt die Startbedingungen.</p>
<p><b>Drittens: Die Stichproben sind unterschiedlich.</b> Eurostat erhebt amtlich, die Branchenstudien arbeiten mit 325 Banken, 600 Krankenhäusern oder 603 Unternehmen. Jede Zahl gilt nur für ihre Grundgesamtheit.</p>
<p><b>Viertens: Die Definitionen wandern.</b> Wenn ein Krankenhaus einen Dokumentationsassistenten einsetzt, ist das in der einen Erhebung KI-Nutzung und in der anderen ein Softwareprodukt mit KI-Funktion. Für den Vergleich über Branchen hinweg ist das der größte Unsicherheitsfaktor.</p>'''},
 ],
 'faq': [
  {'q': 'Welche Branche nutzt KI am meisten?', 'a': 'In der EU die Information und Kommunikation mit 62,5 Prozent (2025), gefolgt von freiberuflichen, wissenschaftlichen und technischen Dienstleistungen mit 40,4 Prozent. Am niedrigsten liegen Bau (10,8), Verkehr (11,2) und Gastgewerbe (12,0) {{eurostat-report}}.'},
  {'q': 'Wie weit ist KI im Gesundheitswesen?', 'a': '68 Prozent der deutschen Krankenhäuser setzen KI an mindestens einer Stelle im Patientenpfad ein, aber nur 12 Prozent im Regelbetrieb mehrerer Bereiche. 93 Prozent haben keine integrierte KI-Strategie, 77 Prozent nennen fehlendes Personal oder fehlende Kompetenz als Haupthindernis {{rolandberger}}.'},
  {'q': 'Wie viel nutzt die Industrie KI?', 'a': '61 Prozent der Unternehmen aus Industrie und industrienahen Dienstleistungen, bei großen Unternehmen 92 Prozent, bei kleinen 59,8 Prozent. Jedes zweite nutzende Unternehmen arbeitet ausschließlich mit kostenfreien Tools {{iw}}.'},
  {'q': 'Ist das Handwerk wirklich so weit hinten?', 'a': 'In der Bitkom-Studie zur Digitalisierung des Handwerks nutzen 4 Prozent KI, 9 Prozent planen es, 84 Prozent sehen es nicht als Thema. 41 Prozent erwarten trotzdem einen Stellenabbau durch KI {{bitkom-handwerk}}.'},
  {'q': 'Warum ist die Branche weniger wichtig als die Größe?', 'a': 'Weil die Streuung innerhalb einer Branche größer ist als zwischen den Branchen. In Deutschland nutzen 73 Prozent der Großunternehmen KI und 33 Prozent der kleinen, ein Abstand von 40 Punkten {{destatis}}. Die Branche verschiebt den Startpunkt, die Größe bestimmt das Tempo.'},
 ],
 'sources': [
  {'key': 'eurostat-report', 'title': 'The use of artificial intelligence technologies in the European Union – Key results, 2026 edition', 'publisher': 'Eurostat', 'date': '26.03.2026', 'url': 'https://ec.europa.eu/eurostat/documents/7870049/23260410/KS-01-26-009-EN-N.pdf'},
  {'key': 'eurostat-news', 'title': '1 in 3 EU businesses used AI in 2026', 'publisher': 'Eurostat', 'date': '15.12.2026', 'url': 'https://ec.europa.eu/eurostat/web/products-eurostat-news/w/ddn-20261215-2'},
  {'key': 'destatis', 'title': 'Mehr als jedes dritte Unternehmen nutzt 2026 künstliche Intelligenz (Pressemitteilung Nr. 408)', 'publisher': 'Statistisches Bundesamt', 'date': '24.11.2026', 'url': 'https://www.destatis.de/DE/Presse/Pressemitteilungen/2026/11/PD26_408_52911.html'},
  {'key': 'iw', 'title': 'KI in Unternehmen: Breit genutzt, aber oft nur mit Gratis-Tools (IW-Kurzbericht 86/2026)', 'publisher': 'Institut der deutschen Wirtschaft', 'date': '01.12.2026', 'url': 'https://www.iwkoeln.de/fileadmin/user_upload/Studien/Kurzberichte/PDF/2026/IW-Kurzbericht_2026-KI-Einsatz-in-Unternehmen.pdf'},
  {'key': 'pwc-industrie', 'title': 'Industrial AI im deutschen Maschinenbau (Maschinenbau-Barometer Q1/2026)', 'publisher': 'PwC Deutschland', 'date': '13.04.2026', 'url': 'https://www.pwc.de/de/executive-insights/industrial-ai-im-deutschen-maschinenbau.html'},
  {'key': 'rolandberger', 'title': 'KI im Krankenhaus: Krankenhaus IT-Monitor 2026', 'publisher': 'Roland Berger', 'date': '07.12.2026', 'url': 'https://www.rolandberger.com/de/insights/publications/studie/ki-im-krankenhaus--krankenhaus-it-monitor-2026'},
  {'key': 'visa', 'title': 'Deutsche Banken fokussieren beim Einsatz von künstlicher Intelligenz auf Effizienz (Studie „From AI Promise to AI Performance“)', 'publisher': 'Visa Consulting & Analytics', 'date': '16.07.2026', 'url': 'https://www.visa.de/uber-visa/newsroom/press-releases.3458764.html'},
  {'key': 'bitkom-commerce', 'title': 'Agentic Commerce: So verändert KI Online-Shopping', 'publisher': 'Bitkom e. V.', 'date': '10.04.2026', 'url': 'https://www.bitkom.org/Presse/Presseinformation/Agentic-Commerce-So-veraendert-KI-Online-Shopping'},
  {'key': 'bitkom-handwerk', 'title': 'Digitalisierung des Handwerks – Studie 2025', 'publisher': 'Bitkom e. V.', 'date': 'Januar 2026', 'url': 'https://www.bitkom.org/sites/main/files/2026-01/bitkom-studienbericht-handwerk.pdf'},
  {'key': 'mckinsey', 'title': 'The State of AI: Global Survey 2026', 'publisher': 'McKinsey & Company', 'date': '25.08.2026', 'url': 'https://www.mckinsey.com/capabilities/quantumblack/our-insights/the-state-of-ai'},
  {'key': 'stanford-economy', 'title': 'Economy – The 2026 AI Index Report', 'publisher': 'Stanford HAI', 'date': '2026', 'url': 'https://hai.stanford.edu/ai-index/2026-ai-index-report/economy'},
  {'key': 'bcg', 'title': 'The Formula for Agentic AI Value (2026 Applied AI Index)', 'publisher': 'Boston Consulting Group', 'date': '30.09.2026', 'url': 'https://www.bcg.com/publications/2026/the-formula-for-agentic-ai-value'},
 ],
 'related': ['ki-adoption-2027', 'ki-roi-2027', 'ki-markt-2027', 'ki-im-handwerk-2027', 'ki-zahlen-2027'],
 'card_kind': 'Branchen',
 'card_title': 'KI nach Branchen',
 'card_text': 'Von 62,5 Prozent in der IT bis 10,8 Prozent am Bau: die Sektoren im Vergleich.',
})

# ---------------------------------------------------------------- 5) Gartner-Trends
PAGES.append({
 'slug': 'gartner-ki-trends-2027',
 'title': 'Gartner KI-Trends 2027: Die zehn Technologien und was davon trägt',
 'kicker': 'Analysten · KI 2027',
 'section': 'Analysten',
 'dek': 'Gartner listet zehn strategische Technologien für 2027, von quantitativen Modellen bis Wetware. Was die Prognosen behaupten, welche Fristen sie haben und wo sich Gartner, Forrester und IDC einig sind.',
 'keywords': 'Gartner KI-Trends 2027, Gartner Top Strategic Technology Trends 2027, KI-Trends 2027 Gartner, Agenten-Identität, KI-Kontextplattformen, SovereignTech, Forrester Predictions 2027',
 'minutes': 14,
 'hero_alt': 'Symbolbild: zehn nummerierte Felder in drei Gruppen, die mittlere Gruppe ist eingerahmt.',
 'hero_caption': 'Eigene Grafik (Redaktion). Zehn Trends in drei Themen: die nicht-textuelle KI, die Kontrollebene für Agenten, die dauerhafte Anpassungsfähigkeit.',
 'answer': '<p>Gartner hat für 2027 zehn strategische Technologietrends benannt: große quantitative Modelle, Sprachschlussmodelle, Weltmodelle, KI-Kontextplattformen, Coding-Agenten-Harnesse, Agenten-Identität, autonome Schwachstellenbehebung, SovereignTech, Einweg-Anwendungen und Wetware as a Service {{gartner-trends}}. Sie ordnen sich in drei Themen: die nicht-textuelle KI-Front, die Kontrolle autonomer Agenten und dauerhafte Anpassungsfähigkeit. Der Tenor ist bemerkenswert nüchtern: 2027 geht es nicht mehr um die Frage, ob KI funktioniert, sondern darum, wie sich autonome Systeme sicher skalieren lassen.</p>',
 'tldr': [
  'Gartner setzt 2027 auf drei Themen: nicht-textuelle KI (quantitative Modelle, Sprachschluss, Weltmodelle), Kontrolle (Kontextplattformen, Coding-Harness, Agenten-Identität) und Anpassungsfähigkeit (SovereignTech, Einweg-Apps, Wetware) {{gartner-trends}}.',
  'Die meisten Prognosen haben Fristen bis 2028 oder 2030: 25 Prozent der strategischen Prognoseaufgaben durch quantitative Modelle bis 2030, 70 Prozent autonome Sprachinteraktionen bis 2030, 25 Prozent der Sicherheitsvorfälle durch Agentenmissbrauch bis 2028 {{gartner-trends}}.',
  'Forrester setzt für 2027 denselben Schwerpunkt: Kontrolle. KI erreicht ein Fünftel der Technologiebudgets, Agenten vermehren sich, Kosten und Risiken steigen {{forrester,forrester-blog}}.',
  'IDC liefert die Ausgabenseite: 940,5 Milliarden Dollar KI- und GenKI-Ausgaben 2026, GenKI wächst 2,2-mal so schnell wie der Rest des Stacks, 83 Prozent nutzen oder testen Agenten binnen zwölf Monaten {{idc-quanta}}.',
 ],
 'sections': [
  {'id': 'liste', 'h2': 'Die zehn Trends und ihre Behauptungen', 'html': '''
<p>Gartner veröffentlicht die Liste jedes Jahr zur Symposium-Saison. Für 2027 sind es zehn Technologien, die in drei Themen gruppiert sind. Die Tabelle nennt zu jedem Punkt die quantifizierte Behauptung, soweit Gartner eine liefert.</p>
''' + table('Gartner Top 10 Strategic Technology Trends 2027 (eigene Zusammenstellung)',
            ['Trend', 'Thema', 'Quantifizierte Prognose', 'Frist'],
            [['Large quantitative models', 'Nicht-textuell', '25 % der Prognoseaufgaben statt LLMs', '2030'],
             ['Speech reasoning models', 'Nicht-textuell', 'über 70 % der Sprachinteraktionen autonom', '2030'],
             ['World models', 'Nicht-textuell', 'keine Zahl', '—'],
             ['AI context platforms', 'Kontrolle', '+80 % Genauigkeit, −60 % Kosten', '—'],
             ['AI coding agent harness', 'Kontrolle', 'keine Zahl', '—'],
             ['AI agent identity', 'Kontrolle', '25 % der Sicherheitsvorfälle', '2028'],
             ['Autonomous exposure remediation', 'Kontrolle', 'keine Zahl', '—'],
             ['SovereignTech', 'Anpassung', 'über 75 % der Nicht-US-Organisationen', '2030'],
             ['Disposable applications', 'Anpassung', 'keine Zahl', '—'],
             ['Wetware as a service', 'Anpassung', 'keine Zahl', '—']],
            'Quelle: Gartner, Top Strategic Technology Trends for 2027, 20.10.2026. Die Fristen sind die von Gartner genannten Jahre.') + '''
<p>Vier der zehn Trends kommen ohne Zahl aus. Das ist keine Kritik, sondern eine Einordnungshilfe: Weltmodelle, Coding-Harnesse, autonome Schwachstellenbehebung und Einweg-Anwendungen sind Konzepte, deren Verbreitung Gartner nicht quantifiziert. Bei den sechs anderen lohnt ein Blick auf die Fristen, weil sie bestimmen, ob man die Prognose überhaupt überprüfen kann.</p>'''},
  {'id': 'fristen', 'h2': 'Warum fast alle Fristen nach 2027 liegen', 'html': '''
<p>Die Liste heißt 2027, aber die meisten Zahlen gelten für 2028 oder 2030. Das ist ein Muster, das man bei fast allen Analystenhäusern findet: Die Technologie wird für das kommende Jahr empfohlen, die messbare Wirkung für ein späteres. Der Grund ist nicht Verschleierung, sondern Physik. Technologien brauchen Beschaffungs-, Integrations- und Schulungszyklen, die länger sind als zwölf Monate.</p>
<p>Für die Praxis hat das eine unangenehme Konsequenz: 2027 lässt sich fast keine dieser Prognosen widerlegen. Wer 2027 eine Agenten-Identität einführt, wird 2028 nicht wissen, ob die 25-Prozent-Vorhersage gestimmt hätte, weil die Alternativerklärung fehlt. Prognosen mit Fristen jenseits des Planungshorizonts sind deshalb besser als Landkarte denn als Messlatte zu gebrauchen.</p>
<p>Es gibt eine Ausnahme. Die Agenten-Identität ist die einzige Prognose mit einer Frist, die 2027 schon Spuren zeigen müsste: Wenn 2028 ein Viertel der Sicherheitsvorfälle mit Agentenmissbrauch zusammenhängen soll, müssten 2027 die ersten Fälle dokumentiert und die ersten Identitätsplattformen beschafft sein {{gartner-trends}}. Wer das beobachten will, findet die Spuren in Sicherheitsberichten, nicht in Marktprognosen.</p>'''},
  {'id': 'themen', 'h2': 'Das eigentliche Signal: drei Häuser, ein Thema', 'html': '''
<p>Einzelne Prognosen sind wenig wert. Wert entsteht, wenn unabhängige Häuser unabhängig zum selben Schluss kommen. Für 2027 ist das der Fall, und der gemeinsame Nenner ist Kontrolle.</p>
<p>Gartner gruppiert vier der zehn Trends ausdrücklich unter „Govern the autonomous agent platform“: Kontextplattformen, Coding-Harnesse, Agenten-Identität und autonome Schwachstellenbehebung {{gartner-trends}}. Forrester macht Kontrolle zum Titel seiner Prognosen: „The Pursuit and Peril of Control“. Die Chefanalystin Sharyn Leaver beschreibt das Jahr als Wettlauf um Kontrolle über Daten, Agenten, Kosten und Belegschaft, mit dem Risiko, durch Übersteuerung Wert zu zerstören {{forrester-blog}}. IDC meldet, dass 73 Prozent der Einkäufer übermäßige KI-Ausgaben als Hauptrisiko sehen und nur 14 Prozent Guardrails über den gesamten KI-Stack haben {{idc-quanta}}. BCG findet 42 Prozent, die Agenten bis 2030 Autonomie zutrauen, aber nur 5 Prozent mit den nötigen Kontrollen {{bcg}}.</p>
<p>Vier Institute, vier Methoden, eine Aussage. Das ist der belastbarste Teil der Trendliteratur: nicht die Zahl, sondern die Konvergenz.</p>
''' + table('Wo die Häuser sich einig sind (eigene Zusammenstellung)',
            ['Aussage', 'Gartner', 'Forrester', 'IDC und BCG'],
            [['Kontrolle wird zum Engpass', '4 von 10 Trends', 'Kernthema', 'Guardrails 14 % / 5 %'],
             ['Agenten schneller als die Aufsicht', 'Identität als Trend', 'Agenten proliferieren', '83 % nutzen oder testen'],
             ['Kosten werden zum Begrenzer', 'Memflation', 'Kostenkontrolle', '73 % sehen Risiko / 3,3 % vom Umsatz'],
             ['Souveränität bleibt Thema', 'SovereignTech', 'digitale Souveränität', 'nicht erhoben']],
            'Quellen: Gartner 20.10.2026, Forrester 21.10.2026, IDC Quanta Report 2026, BCG 30.09.2026. Die Aussagen sind qualitativ zugeordnet, nicht deckungsgleich.')},
  {'id': 'nichttextuell', 'h2': 'Die nicht-textuelle Front: Zahlen, Sprache, Welt', 'html': '''
<p>Drei der zehn Trends verschieben KI weg vom Text. Große quantitative Modelle sollen bis 2030 in einem Viertel der strategischen Prognose- und Modellierungsaufgaben klassische Sprachmodelle ersetzen. Sprachschlussmodelle sollen bis 2030 über 70 Prozent der Unternehmens-Sprachinteraktionen autonom führen. Weltmodelle sollen physische Umgebungen simulieren, bevor eine Maschine handelt {{gartner-trends}}.</p>
<p>Für Unternehmen ist der erste Punkt der relevanteste. Finanzplanung, Absatzprognose, Risikomodellierung: Das sind Aufgaben, in denen Sprachmodelle bisher schwach sind, weil sie Zahlen schlecht behandeln. Wenn quantitative Modelle dort Fuß fassen, verschiebt sich der Nutzen von der Kommunikation zur Entscheidung. Das wäre der Sprung, den die ROI-Debatte seit zwei Jahren vermisst.</p>
<p>Der zweite Punkt betrifft den Kundenservice unmittelbar. 70 Prozent autonome Sprachinteraktionen bis 2030 ist eine steile Zahl, aber sie ist nicht unplausibel: Die technische Hürde ist weniger das Verstehen als die Freigabe. Wer heute eine Hotline betreibt, kennt die Zwischenstufe: KI nimmt auf, Mensch entscheidet. Der Schritt zur Autonomie ist ein Governance-Schritt, kein Modellschritt.</p>'''},
  {'id': 'kontrolle', 'h2': 'Die Kontrollebene: Identität, Kontext, Harness', 'html': '''
<p>Vier Trends bilden das Herz der Liste, und sie hängen zusammen. Eine Agenten-Identität ohne Kontextplattform weiß nicht, worauf sie zugreifen darf. Eine Kontextplattform ohne Identität weiß nicht, wer zugreift. Ein Coding-Harness ohne beides kann keine Verantwortung zuordnen.</p>
<p>Die Kontextplattform ist die technisch am besten belegte Prognose. Gartner erwartet bis zu 80 Prozent höhere Genauigkeit und bis zu 60 Prozent niedrigere Kosten, wenn Unternehmen Semantik in ihre KI-Daten investieren {{gartner-trends}}. Das deckt sich mit der BARC-Erhebung, in der Datenqualität seit Jahren Platz eins der Prioritäten belegt {{barc}}.</p>
<p>Die Agenten-Identität ist die Prognose mit dem größten Risikoanteil. 25 Prozent der Sicherheitsvorfälle bis 2028 durch Agentenmissbrauch ist eine Zahl, die von der Geschwindigkeit der Einführung abhängt und von der Frage, was als Vorfall zählt. Sie ist trotzdem nützlich, weil sie eine Lücke benennt, die heute in vielen Häusern offen ist: Agenten laufen mit den Rechten eines Menschen oder eines Dienstkontos, nicht mit eigenen, überprüfbaren Identitäten.</p>'''},
  {'id': 'agilitaet', 'h2': 'Anpassungsfähigkeit: Souveränität, Einweg-Apps, Wetware', 'html': '''
<p>Die dritte Gruppe ist die heterogenste. SovereignTech ist die Erwartung, dass über 75 Prozent der nicht-US-Organisationen bis 2030 Souveränitätsstrategien folgen {{gartner-trends}}. Einweg-Anwendungen beschreiben Software, die für einen Zweck entsteht und nach Erfüllung wieder verschwindet, ermöglicht durch agentische Entwicklung. Wetware as a Service schließlich ist biologisches Rechnen als Antwort auf Energie- und Rechengrenzen.</p>
<p>Die ersten beiden sind für 2027 planbar. Souveränität ist bereits Beschaffungskriterium: Forrester erwartet, dass ein Viertel der Infrastruktur-Ausschreibungen Alternativen zu NVIDIA verlangt {{forrester}}. Einweg-Anwendungen sind die logische Folge der Coding-Agenten: Wenn Software in Tagen entsteht, ändert sich die Frage von „kaufen oder bauen“ zu „bauen und wegwerfen“.</p>
<p>Wetware ist die einzige echte Wette der Liste. Sie steht dort, weil die Rechen- und Energiekosten zum Engpass werden, nicht weil 2027 etwas Serienreifes zu erwarten wäre. Wer die Liste als Investitionsplan liest, sollte diesen Punkt als Beobachtungsposten behandeln.</p>'''},
  {'id': 'lesen', 'h2': 'Wie man solche Listen liest', 'html': '''
<p><b>Erstens: nach der Zahl suchen.</b> Ein Trend ohne quantifizierte Behauptung ist eine Beobachtung, keine Prognose. Vier der zehn Gartner-Trends 2027 kommen ohne Zahl aus {{gartner-trends}}.</p>
<p><b>Zweitens: die Frist prüfen.</b> Eine Prognose für 2030 ist 2027 nicht überprüfbar. Sie taugt als Richtung, nicht als Beleg.</p>
<p><b>Drittens: die Konvergenz suchen.</b> Wenn Gartner, Forrester, IDC und BCG unabhängig dieselbe Engstelle benennen, ist das mehr wert als jede einzelne Zahl. 2027 ist das die Kontrolle über Agenten und Kosten {{gartner-trends,forrester-blog,idc-quanta,bcg}}.</p>
<p><b>Viertens: die eigene Lage dagegenhalten.</b> Ein Trend, der die eigene Datenqualität nicht überlebt, ist kein Trend für das eigene Haus. Gartner nennt Kontextplattformen als Trend; BARC nennt Datenqualität als Priorität eins {{barc}}. Das ist dieselbe Aussage aus zwei Richtungen.</p>
<p><b>Fünftens: den Anbieterinteressen nachgehen.</b> Keine dieser Listen ist neutral. Gartner verkauft Beratung zu genau den Technologien, die es empfiehlt; Forrester verkauft Berichte; IDC verkauft Marktforschung. Das macht die Listen nicht falsch, aber es erklärt, warum jeder Trend mit einem Beschaffungsbedarf endet.</p>'''},
 ],
 'faq': [
  {'q': 'Welche zehn KI-Trends nennt Gartner für 2027?', 'a': 'Large quantitative models, Speech reasoning models, World models, AI context platforms, AI coding agent harness, AI agent identity, Autonomous exposure remediation, SovereignTech, Disposable applications und Wetware as a service. Sie sind in drei Themen gruppiert: nicht-textuelle KI, Kontrolle autonomer Agenten und dauerhafte Anpassungsfähigkeit {{gartner-trends}}.'},
  {'q': 'Was ist die wichtigste Gartner-Prognose für 2027?', 'a': 'Für die Praxis die Kontextplattform: bis zu 80 Prozent höhere Agentengenauigkeit und bis zu 60 Prozent niedrigere Kosten durch Semantik in den KI-Daten. Die riskanteste ist die Agenten-Identität: 25 Prozent der Sicherheitsvorfälle bis 2028 durch Agentenmissbrauch {{gartner-trends}}.'},
  {'q': 'Sind die Gartner-Trends belastbar?', 'a': 'Einzeln schwer überprüfbar, weil die meisten Fristen 2028 oder 2030 liegen. Belastbar ist die Konvergenz mit anderen Häusern: Forrester, IDC und BCG benennen für 2027 unabhängig voneinander Kontrolle, Agentenaufsicht und Kosten als Engpass {{forrester-blog,idc-quanta,bcg}}.'},
  {'q': 'Was sagt Forrester für 2027?', 'a': 'Forrester sieht 2027 als Jahr des Ringens um Kontrolle: KI erreicht 20 Prozent der Business-Technologieausgaben, Agenten vermehren sich, Kosten und Risiken steigen. Ein Viertel der Infrastruktur-Ausschreibungen soll Alternativen zu NVIDIA verlangen, und ein durch KI erzeugter Fehler soll einen branchenübergreifenden Ausfall auslösen {{forrester,forrester-blog}}.'},
  {'q': 'Was ist Wetware as a Service?', 'a': 'Biologisches Rechnen als Dienst, also die Nutzung von Zellen oder Geweben für Rechenoperationen. Gartner führt es als Antwort auf künftige Rechen- und Energieengpässe, ohne Quantifizierung. Für 2027 ist es ein Beobachtungsposten, kein Beschaffungsthema {{gartner-trends}}.'},
 ],
 'sources': [
  {'key': 'gartner-trends', 'title': 'Top Strategic Technology Trends for 2027', 'publisher': 'Gartner', 'date': '20.10.2026', 'url': 'https://www.gartner.com/en/articles/top-technology-trends-2027'},
  {'key': 'forrester', 'title': 'Forrester’s 2027 Technology And Security Predictions: AI Will Account For 20% Of All Business Technology Spend', 'publisher': 'Forrester', 'date': '21.10.2026', 'url': 'https://www.forrester.com/press-newsroom/forresters-2027-technology-and-security-predictions-ai-will-account-for-20-of-all-business-technology-spend/'},
  {'key': 'forrester-blog', 'title': 'Predictions 2027: The Pursuit And Peril Of Control', 'publisher': 'Forrester', 'date': '21.10.2026', 'url': 'https://www.forrester.com/blogs/predictions-2027-the-pursuit-and-peril-of-control/'},
  {'key': 'idc-quanta', 'title': 'The 2027 AI Investment Case (IDC Quanta Insights Report)', 'publisher': 'IDC', 'date': 'Oktober 2026', 'url': 'https://www.idc.com/wp-content/uploads/2026/10/IDC-Quanta-Insights-Report-AI-Investment-Case-Report.pdf'},
  {'key': 'bcg', 'title': 'The Formula for Agentic AI Value (2026 Applied AI Index)', 'publisher': 'Boston Consulting Group', 'date': '30.09.2026', 'url': 'https://www.bcg.com/publications/2026/the-formula-for-agentic-ai-value'},
  {'key': 'barc', 'title': 'KI-Agenten auf dem Vormarsch, aber Datengrundlagen bleiben 2027 oberste Priorität (Data & AI Trend Monitor 2027)', 'publisher': 'BARC', 'date': '30.11.2026', 'url': 'https://barc.com/de/news/ki-agenten-auf-dem-vormarsch-aber-datengrundlagen-bleiben-2027-oberste-prioritaet-neue-barc-studie/'},
 ],
 'related': ['ki-markt-2027', 'ki-adoption-2027', 'ki-roi-2027', 'ki-agenten-2027', 'ki-zahlen-2027'],
 'card_kind': 'Analysten',
 'card_title': 'Gartner-Trends 2027',
 'card_text': 'Die zehn Technologien, ihre Fristen und was davon 2027 trägt.',
})

# ---------------------------------------------------------------- 6) Standort
PAGES.append({
 'slug': 'ki-wettbewerb-2027',
 'title': 'KI-Standort Deutschland 2027: Der Faktor 13,7 und was er nicht erklärt',
 'kicker': 'Standort · KI 2027',
 'section': 'Standort',
 'dek': '285,9 Milliarden Dollar privates KI-Kapital in den USA, 20,9 in Europa, 12,4 in China. Dazu 40,3 Milliarden Euro KI-Ausgaben in Deutschland und 56 Prozent, die den Anschluss verloren sehen. Eine Bestandsaufnahme ohne Standortpathos.',
 'keywords': 'KI Standort Deutschland 2027, KI Wettbewerb USA Europa, KI Investitionen Vergleich, KI Produktivität Deutschland, KI Startups Finanzierung, KI Souveränität',
 'minutes': 15,
 'hero_alt': 'Symbolbild: drei Läufer auf einer Bahn, der vordere ist weit voraus, der mittlere läuft allein, der hintere startet gerade.',
 'hero_caption': 'Eigene Grafik (Redaktion). Der Abstand ist real, aber er entsteht an einer anderen Stelle als die öffentliche Debatte vermutet.',
 'answer': '<p>Die USA haben 2025 mit 285,9 Milliarden Dollar rund 13,7-mal so viel privates KI-Kapital eingesetzt wie Europa mit 20,9 Milliarden; China kommt auf 12,4 Milliarden, wobei staatliche Fonds diese Zahl unterschätzen {{stanford-economy}}. Deutschland liegt mit 40,3 Milliarden Euro KI-Ausgaben 2027 vor allem im Anwendungsgeschäft, nicht im Infrastrukturausbau {{bitkom-markt}}. Gleichzeitig sagen 56 Prozent der deutschen Unternehmen, das Land habe bei KI den Anschluss verloren {{bitkom-adoption}}. Die Lücke ist weniger eine Erfindungs- als eine Skalierungs- und Produktivitätslücke.</p>',
 'tldr': [
  'Private KI-Investitionen 2025: USA 285,9 Milliarden Dollar, Europa 20,9, China 12,4. Europa erreicht 7,3 Prozent des US-Niveaus {{stanford-economy}}.',
  'Die Rechenausgaben von OpenAI (16,3 Milliarden) und Anthropic (6,8) zusammen übersteigen die gesamten privaten KI-Investitionen Europas (20,9) {{stanford-economy}}.',
  'Deutschland gibt 2027 40,3 Milliarden Euro für KI aus, davon 79 Prozent für Software und Services. Weltweit fließen 57 Prozent in Infrastruktur {{bitkom-markt,gartner-ai}}.',
  'Die Produktivitätslücke ist der eigentliche Engpass: Deutschland braucht 1,6 Prozent Produktivitätswachstum pro Jahr, um den Wohlstand zu halten; 0,2 Prozent der Unternehmen tragen 47 Prozent des Wachstums {{iw-potenzial}}.',
 ],
 'sections': [
  {'id': 'bilanz', 'h2': 'Die Bilanz in vier Zahlen', 'html': '''
<p>Vier Zahlen beschreiben den Standort 2027, und keine davon ist eine Meinung.</p>
''' + table('Vier Kennzahlen zum KI-Standort im Vergleich',
            ['Kennzahl', 'Wert', 'Bezugsgröße', 'Quelle'],
            [['Private KI-Investitionen USA 2025', '285,9 Mrd. $', 'Welt 344,7 Mrd. $', 'Stanford 2026'],
             ['Private KI-Investitionen Europa 2025', '20,9 Mrd. $', '7,3 % des US-Werts', 'Stanford 2026'],
             ['Private KI-Investitionen China 2025', '12,4 Mrd. $', 'ohne Staatsfonds', 'Stanford 2026'],
             ['KI-Ausgaben Deutschland 2027', '40,3 Mrd. €', '1,2 % des Weltmarkts', 'Bitkom/IDC']],
            'Quellen: Stanford HAI, AI Index 2026 (Economy); Bitkom auf Basis IDC Spending Guide. Der deutsche Wert ist eine Ausgaben-, keine Investitionsgröße und deshalb nur eingeschränkt vergleichbar.') + '''
<p>Der Vergleich hinkt an einer Stelle, die man offenlegen muss. Stanford zählt private Investitionen in KI-Unternehmen: Wagniskapital, Übernahmen, Börsengänge. Bitkom zählt Ausgaben von Unternehmen und öffentlicher Hand für KI-Produkte. Das eine ist Kapital, das in Firmen fließt, das andere Geld, das Firmen für Technologie ausgeben. Beide Zahlen sind richtig, sie beantworten verschiedene Fragen.</p>
<p>Für den Standortvergleich ist die Investitionsseite die härtere. Kapital entscheidet, wer Modelle baut; Ausgaben entscheiden, wer sie nutzt. Deutschland ist bei der zweiten Zahl solide und bei der ersten klein. Das ist die Struktur, die 2027 trägt oder nicht.</p>'''},
  {'id': 'kapital', 'h2': 'Kapital: der Faktor 13,7', 'html': '''
<p>Stanford beziffert die weltweiten Unternehmensinvestitionen in KI für 2025 auf 581,7 Milliarden Dollar, ein Plus von 130 Prozent. Davon entfallen 344,7 Milliarden auf private Investitionen, 214,4 auf Übernahmen. Die USA stellen 285,9 Milliarden, Europa 20,9, China 12,4 {{stanford-economy}}.</p>
''' + bars('Private KI-Investitionen 2025 in Milliarden Dollar',
         [('USA', 285.9, '285,9'), ('Europa', 20.9, '20,9'), ('China', 12.4, '12,4')],
         'Stanford AI Index 2026 (Economy)', color='#3067ff') + '''
<p>Der Faktor 13,7 ist die eine Zahl. Die zweite ist anschaulicher: Die Rechenausgaben von OpenAI (16,3 Milliarden Dollar) und Anthropic (6,8 Milliarden) summieren sich auf 23,1 Milliarden und liegen damit über den gesamten privaten KI-Investitionen Europas von 20,9 Milliarden {{stanford-economy}}. Zwei Unternehmen geben mehr für Rechnen aus, als ein Kontinent in seine KI-Firmen investiert.</p>
<p>Die dritte Zahl setzt die Größenordnung: Google allein hat 2025 mehr als 150 Milliarden Dollar Investitionsausgaben gemeldet, das Siebenfache der europäischen KI-Investitionen {{stanford-economy}}. Das ist kein KI-spezifischer Vergleich, aber er zeigt, welche Kapitalbasis die Infrastruktur hat, um die es 2027 geht.</p>
<p>Deutschland taucht in der Stanford-Statistik nicht als eigenes Land auf, weil die Erhebung nach Regionen zählt. Die nationale Perspektive liefert EY: 5,3 Milliarden Euro Wagniskapital im ersten Halbjahr 2026, nach 8,4 Milliarden im Gesamtjahr 2025, dazu 3.053 Neugründungen {{ey}}. Bei einem Wechselkurs von 1,17 sind das rund 6,2 Milliarden Dollar, also etwa 30 Prozent der europäischen KI-Investitionen. Wohlgemerkt: Wagniskapital insgesamt, nicht nur KI.</p>'''},
  {'id': 'anwendungen', 'h2': 'Anwendungen: wo Deutschland stark ist', 'html': '''
<p>Die deutsche KI-Ausgabe von 40,3 Milliarden Euro im Jahr 2027 ist im Weltvergleich klein, aber sie ist anders zusammengesetzt als der Weltmarkt. 16,0 Milliarden entfallen auf Software, 6,8 auf Services, 5,8 auf Hardware. Software und Services machen damit 79 Prozent aus {{bitkom-markt}}. Weltweit fließen 57 Prozent der KI-Ausgaben in Infrastruktur {{gartner-ai}}.</p>
<p>Das ist eine Arbeitsteilung mit Folgen. Deutschland kauft Anwendungen und integriert sie in industrielle Prozesse, statt Rechenzentren zu bauen. Der Vorteil: Wertschöpfung entsteht dort, wo die Anwendung auf die Branche trifft, also in Fertigung, Logistik, Finanzen und Gesundheit. Der Nachteil: Preise, Verfügbarkeit und Roadmap der Infrastruktur werden anderswo entschieden. Forrester erwartet, dass ein Viertel der Infrastruktur-Ausschreibungen 2027 Alternativen zu NVIDIA verlangt, gerade wegen dieser Abhängigkeit {{forrester}}.</p>
<p>Ob die Strategie aufgeht, hängt an einer Frage, die sich mit Marktzahlen nicht beantworten lässt: ob deutsche Unternehmen die Anwendungen besser integrieren als andere. Die Adoption spricht dafür. Mit 37 Prozent liegt Deutschland über dem EU-Schnitt von 32,5 Prozent, und 73 Prozent der Großunternehmen nutzen KI {{destatis,eurostat-news}}. Die Rendite spricht dagegen: 6 Prozent erreichen einen signifikanten EBIT-Beitrag {{mckinsey}}.</p>'''},
  {'id': 'produktivitaet', 'h2': 'Produktivität: der eigentliche Engpass', 'html': '''
<p>Das IW hat 2026 ausgerechnet, was Deutschland leisten müsste, um den Wohlstand zu halten: 1,6 Prozent Produktivitätswachstum pro Jahr, damit die Alterung der Gesellschaft und die steigenden Ausgaben für Verteidigung, Zinsen und Sozialstaat finanzierbar bleiben {{iw-potenzial}}. Davon ist das Land weit entfernt.</p>
<p>Drei Befunde aus derselben Studie erklären, warum KI allein das nicht löst. Erstens liegt die Industrieproduktion rund 7 Prozent unter dem Niveau von 2015. Zweitens ist Deutschland im Global Innovation Index 2025 von Platz 9 auf Platz 11 gefallen und damit aus den Top 10 heraus. Drittens tragen 0,2 Prozent der Unternehmen fast die Hälfte, nämlich 47 Prozent, des Produktivitätswachstums {{iw-potenzial}}.</p>
<p>Der dritte Punkt ist der wichtigste für die KI-Debatte. Wenn Wachstum von einem Bruchteil der Unternehmen kommt, dann entscheidet nicht die durchschnittliche Adoption, sondern ob es gelingt, die Spitze zu verbreitern. Genau dort liegt die KI-Chance und das KI-Risiko: Die Technologie senkt die Kosten für schnelle Experimente, aber sie vervielfacht auch die Unterschiede zwischen denen, die sie beherrschen, und denen, die sie nur benutzen.</p>
<p>Die Evidenz zu den Effekten ist positiv, wo Aufgaben messbar sind. Stanford berichtet 14 bis 15 Prozent Produktivitätsgewinn im Kundensupport, 26 Prozent in der Softwareentwicklung und 50 Prozent bei Marketingtexten {{stanford-economy}}. PwC findet für die am stärksten KI-exponierten Sektoren 34 Prozent Produktivitätswachstum seit 2018 gegenüber 24 Prozent in den am wenigsten exponierten; die Spitzengruppe kommt auf 163 Prozent {{pwc}}. Der Hebel ist also da. Er wird nur nicht flächendeckend gezogen.</p>'''},
  {'id': 'stimmung', 'h2': 'Stimmung: Zuversicht und Existenzangst gleichzeitig', 'html': '''
<p>Bitkom zeichnet ein Land, das an die Technologie glaubt und an sich selbst zweifelt. 91 Prozent der Unternehmen halten KI für die wichtigste Zukunftstechnologie, nach 81 Prozent im Vorjahr. 80 Prozent sehen sie überwiegend als Chance, 18 Prozent als Risiko. Kein Unternehmen sagt, KI habe keinen Einfluss auf das eigene Geschäft {{bitkom-adoption}}.</p>
<p>Gleichzeitig: 61 Prozent meinen, Unternehmen ohne KI hätten keine Zukunft. 56 Prozent sagen, Deutschland habe bei KI den Anschluss verloren. 34 Prozent sorgen sich, KI gefährde die Existenz ihres Unternehmens, nach 23 Prozent im Vorjahr. Und ein Drittel der Unternehmen, die KI einsetzen, gibt offen an, dies vor allem aus Angst zu tun, sonst den Anschluss zu verlieren {{bitkom-adoption}}.</p>
<p>Diese Gleichzeitigkeit ist keine Widersprüchlichkeit, sondern eine rationale Reaktion auf eine reale Lage: Die Technologie ist wichtig, das eigene Land ist langsam, und der Wettbewerb kommt von außen. Für 2027 ist die interessante Frage, ob die Angst in Struktur umschlägt. Die Zahlen geben einen Hinweis: 45 Prozent der Unternehmen erhöhen ihr KI-Budget, 50 Prozent halten es gleich, drei Prozent senken es {{bitkom-adoption}}. Es wird also investiert, aber nicht panisch.</p>'''},
  {'id': 'abhaengigkeit', 'h2': 'Abhängigkeit: die Rechnung hinter der Souveränitätsdebatte', 'html': '''
<p>Souveränität ist 2027 kein Nischenthema mehr. Gartner führt SovereignTech als eigenen strategischen Trend und erwartet, dass über 75 Prozent der nicht-US-Organisationen bis 2030 Souveränitätsstrategien folgen {{gartner-trends}}. Forrester sieht ein Viertel der Infrastruktur-Ausschreibungen mit der Forderung nach Alternativen zu NVIDIA {{forrester}}.</p>
<p>Für Deutschland hat die Debatte eine besondere Schärfe, weil das Land bei Infrastruktur kaum eigene Kapazität hat. 5,8 Milliarden Euro von 28,7 Milliarden KI-Ausgaben entfallen 2026 auf Hardware, also 20 Prozent {{bitkom-markt}}. Weltweit sind es 57 Prozent Infrastruktur. Wer wenig Hardware kauft, ist nicht abhängig von Hardware, sondern von denen, die sie betreiben.</p>
<p>Die praktische Konsequenz ist weniger dramatisch, als die Debatte suggeriert. Souveränität heißt nicht, alles selbst zu bauen. Sie heißt, Ausstiegsszenarien zu haben: Daten exportierbar, Modelle austauschbar, Verträge kündbar. Genau das lässt sich prüfen, und genau das fordert der Einkauf 2027 ein.</p>'''},
  {'id': 'gegenprobe', 'h2': 'Die Gegenprobe: was für den Standort spricht', 'html': '''
<p>Eine Bestandsaufnahme ohne Gegenprobe wäre unseriös. Vier Punkte sprechen für Deutschland.</p>
<p><b>Erstens die Breite.</b> 37 Prozent KI-Nutzung bei Unternehmen ab zehn Beschäftigten liegen über dem EU-Schnitt von 32,5 Prozent {{destatis,eurostat-news}}. Das ist keine Spitzenposition, aber auch kein Rückstand.</p>
<p><b>Zweitens die Großunternehmen.</b> 73 Prozent der Unternehmen ab 250 Beschäftigten nutzen KI, bei den industrienahen sogar 92 Prozent {{destatis,iw}}. Die industrielle Basis, die KI integrieren kann, ist vorhanden.</p>
<p><b>Drittens die Anwendungsnähe.</b> Deutschland gibt 79 Prozent seiner KI-Ausgaben für Software und Services aus {{bitkom-markt}}. Das ist die Ebene, auf der Wertschöpfung entsteht, wenn die Anwendung sitzt.</p>
<p><b>Viertens die Nachfrage.</b> 60 Prozent der Unternehmen wollen ihre KI-Investitionen erhöhen, und 28 Prozent geben schon heute mehr als zehn Prozent ihres ICT-Budgets für KI aus {{mckinsey,bitkom-adoption}}. Es fehlt nicht an Bereitschaft.</p>
<p>Was fehlt, ist die Übersetzung in Ergebnisse. Sechs Prozent Spitzenreiter, 37 Prozent mit EBIT-Beitrag, 0,2 Prozent der Unternehmen mit fast der Hälfte des Produktivitätswachstums: Das sind die Zahlen, an denen sich 2027 entscheidet, ob der Standort die Kurve bekommt {{mckinsey,iw-potenzial}}.</p>'''},
  {'id': 'indikatoren', 'h2': 'Fünf Indikatoren für 2027', 'html': '''
<p>Wer den Standort beobachten will, braucht keine neuen Studien, sondern fünf Zahlen, die 2027 erscheinen werden.</p>
''' + table('Indikatoren und woran man eine Verbesserung erkennt',
            ['Indikator', 'Ausgangswert', 'Richtung', 'Quelle'],
            [['KI-Nutzung Deutschland (Destatis)', '37 % (2026)', 'über 45 %', 'Destatis, im November'],
             ['EBIT-Beitrag (McKinsey)', '37 % (2026)', 'über 45 %', 'McKinsey, im Sommer'],
             ['KI-Ausgaben Deutschland', '40,3 Mrd. € (2027)', 'über 50 Mrd. € 2028', 'Bitkom, im September'],
             ['Produktivitätswachstum (IW)', '1,6 % nötig', 'Annäherung', 'IW Köln, laufend'],
             ['Private KI-Investitionen Europa', '20,9 Mrd. $ (2025)', 'über 30 Mrd. $', 'Stanford, im Frühjahr']],
            'Eigene Zusammenstellung. Die Schwellen sind Orientierungswerte, keine Prognosen.') + '''
<p>Der wichtigste Indikator ist der zweite. Solange der EBIT-Anteil bei 37 Prozent steht, während Ausgaben und Adoption steigen, wächst die KI-Wirtschaft ohne gesamtwirtschaftliche Wirkung. Erst wenn diese Zahl sich bewegt, hat der Standort etwas gewonnen, das sich nicht durch mehr Ausgaben erkaufen lässt.</p>'''},
 ],
 'faq': [
  {'q': 'Wie weit liegt Europa bei KI-Investitionen zurück?', 'a': 'Die USA investierten 2025 privat 285,9 Milliarden Dollar in KI, Europa 20,9 Milliarden. Europa erreicht damit 7,3 Prozent des US-Niveaus, der Abstand beträgt den Faktor 13,7 {{stanford-economy}}.'},
  {'q': 'Wie viel gibt Deutschland für KI aus?', 'a': '2027 sind es nach Bitkom/IDC 40,3 Milliarden Euro, davon 16,0 Milliarden Software, 6,8 Services und 5,8 Hardware. Das sind rund 1,2 Prozent des Weltmarkts nach Gartners Zuschnitt (eigene Rechnung) {{bitkom-markt,gartner-ai}}.'},
  {'q': 'Ist Deutschland bei KI abgehängt?', 'a': 'Bei der Verbreitung nicht: 37 Prozent der Unternehmen nutzen KI, mehr als der EU-Schnitt von 32,5 Prozent. Bei Kapital und bei der Rendite schon eher: Europa investiert ein Dreizehntel der USA, und nur 6 Prozent der Unternehmen erreichen einen signifikanten EBIT-Beitrag {{destatis,eurostat-news,stanford-economy,mckinsey}}.'},
  {'q': 'Warum ist Produktivität der entscheidende Punkt?', 'a': 'Weil Deutschland 1,6 Prozent Produktivitätswachstum pro Jahr braucht, um Wohlstand und Sozialsystem zu halten, und weil 0,2 Prozent der Unternehmen 47 Prozent des Wachstums tragen. KI hilft nur, wenn sie die Breite erreicht, nicht nur die Spitze {{iw-potenzial}}.'},
  {'q': 'Wie viel Wagniskapital fließt in deutsche Startups?', 'a': '5,3 Milliarden Euro im ersten Halbjahr 2026, nach 8,4 Milliarden im Gesamtjahr 2025, bei 3.053 Neugründungen. Das ist Wagniskapital insgesamt, nicht nur KI {{ey}}.'},
 ],
 'sources': [
  {'key': 'stanford-economy', 'title': 'Economy – The 2026 AI Index Report', 'publisher': 'Stanford HAI', 'date': '2026', 'url': 'https://hai.stanford.edu/ai-index/2026-ai-index-report/economy'},
  {'key': 'bitkom-markt', 'title': '28,7 Milliarden Euro für KI: Deutscher Markt wächst um 48 Prozent', 'publisher': 'Bitkom e. V.', 'date': '22.09.2026', 'url': 'https://www.bitkom.org/Presse/Presseinformation/Deutscher-KI-Markt-waechst-um-48-Prozent'},
  {'key': 'bitkom-adoption', 'title': 'Erstmals nutzt die Mehrheit der Unternehmen KI', 'publisher': 'Bitkom e. V.', 'date': '14.09.2026', 'url': 'https://www.bitkom.org/Presse/Presseinformation/Erstmals-nutzt-Mehrheit-Unternehmen-KI'},
  {'key': 'destatis', 'title': 'Mehr als jedes dritte Unternehmen nutzt 2026 künstliche Intelligenz (Pressemitteilung Nr. 408)', 'publisher': 'Statistisches Bundesamt', 'date': '24.11.2026', 'url': 'https://www.destatis.de/DE/Presse/Pressemitteilungen/2026/11/PD26_408_52911.html'},
  {'key': 'eurostat-news', 'title': '1 in 3 EU businesses used AI in 2026', 'publisher': 'Eurostat', 'date': '15.12.2026', 'url': 'https://ec.europa.eu/eurostat/web/products-eurostat-news/w/ddn-20261215-2'},
  {'key': 'iw-potenzial', 'title': 'Potenzialräume in Deutschland – Produktivität steigern, Wettbewerbsfähigkeit zurückgewinnen', 'publisher': 'Institut der deutschen Wirtschaft', 'date': '25.11.2026', 'url': 'https://www.iwkoeln.de/studien/tillman-hoenig-hanno-kempermann-christian-kestermann-potenzialraeume-in-deutschland-produktivitaet-steigern-wettbewerbsfaehigkeit-zurueckgewinnen.html'},
  {'key': 'iw', 'title': 'KI in Unternehmen: Breit genutzt, aber oft nur mit Gratis-Tools (IW-Kurzbericht 86/2026)', 'publisher': 'Institut der deutschen Wirtschaft', 'date': '01.12.2026', 'url': 'https://www.iwkoeln.de/fileadmin/user_upload/Studien/Kurzberichte/PDF/2026/IW-Kurzbericht_2026-KI-Einsatz-in-Unternehmen.pdf'},
  {'key': 'ey', 'title': '5,3 Milliarden Euro Risikokapital für Jungunternehmen in Deutschland im ersten Halbjahr 2026 (EY Startup-Barometer)', 'publisher': 'EY Deutschland', 'date': '22.07.2026', 'url': 'https://www.ey.com/de_de/newsroom/2026/07/ey-startup-barometer-deutschland-juli-2026'},
  {'key': 'gartner-ai', 'title': 'Gartner Forecasts AI Infrastructure Spending to Represent 59% of Total Global AI Spending in 2027', 'publisher': 'Gartner', 'date': '12.11.2026', 'url': 'https://www.gartner.com/en/newsroom/press-releases/2026-11-12-gartner-forecasts-artificial-intelligence-infrastructure-spending-to-represent-59-percent-of-total-global-artificial-intelligence-spending-in-2027'},
  {'key': 'gartner-trends', 'title': 'Top Strategic Technology Trends for 2027', 'publisher': 'Gartner', 'date': '20.10.2026', 'url': 'https://www.gartner.com/en/articles/top-technology-trends-2027'},
  {'key': 'forrester', 'title': 'Forrester’s 2027 Technology And Security Predictions: AI Will Account For 20% Of All Business Technology Spend', 'publisher': 'Forrester', 'date': '21.10.2026', 'url': 'https://www.forrester.com/press-newsroom/forresters-2027-technology-and-security-predictions-ai-will-account-for-20-of-all-business-technology-spend/'},
  {'key': 'mckinsey', 'title': 'The State of AI: Global Survey 2026', 'publisher': 'McKinsey & Company', 'date': '25.08.2026', 'url': 'https://www.mckinsey.com/capabilities/quantumblack/our-insights/the-state-of-ai'},
  {'key': 'pwc', 'title': 'AI reshapes global labour market into two distinct paths: PwC 2026 Global AI Jobs Barometer', 'publisher': 'PwC', 'date': '15.06.2026', 'url': 'https://www.pwc.com/gx/en/news-room/press-releases/2026/pwc-2026-ai-jobs-barometer.html'},
 ],
 'related': ['ki-markt-2027', 'ki-roi-2027', 'ki-adoption-2027', 'ki-souveraenitaet-2027', 'ki-zahlen-2027'],
 'card_kind': 'Standort',
 'card_title': 'KI-Standort 2027',
 'card_text': 'Faktor 13,7 bei Kapital, 79 Prozent Anwendungen: die deutsche Position.',
})

# ---------------------------------------------------------------- 7) Zahlen
PAGES.append({
 'slug': 'ki-zahlen-2027',
 'title': 'KI 2027 in Zahlen: 60 Werte mit Quelle',
 'kicker': 'Daten · KI 2027',
 'section': 'Daten',
 'dek': 'Alle Markt-, Verbreitungs- und Renditezahlen des Schwerpunkts in einer Tabelle, jede mit Quelle und Stichtag. Zum Nachschlagen, Verlinken und Widersprechen.',
 'keywords': 'KI 2027 Zahlen, KI Statistik 2027, KI Marktzahlen, KI Nutzung Zahlen, KI ROI Zahlen, KI Daten Deutschland',
 'minutes': 8,
 'hero_alt': 'Symbolbild: ein Raster aus Zahlenfeldern, einige Felder sind hervorgehoben.',
 'hero_caption': 'Eigene Grafik (Redaktion). Sechzig Werte, jede mit Quelle: die Datengrundlage des Schwerpunkts.',
 'answer': '<p>Diese Seite sammelt die belastbaren Zahlen des Schwerpunkts: Marktvolumen, Wachstumsraten, Verbreitung nach Größe und Branche, Renditequoten und Standortvergleiche. Jede Zeile nennt Quelle und Stichtag; wo Institute unterschiedlich zählen, steht die Definition in der Detailseite. Die sechs Detailseiten dazu sind unten verlinkt.</p>',
 'tldr': [
  'Weltweite KI-Ausgaben 2027: 4,05 Billionen Dollar nach Gartner, 20 Prozent der Business-Technologieausgaben nach Forrester, 940,5 Milliarden Dollar KI- und GenKI-Ausgaben 2026 nach IDC {{gartner-ai,forrester,idc-quanta}}.',
  'Deutschland 2027: 40,3 Milliarden Euro KI-Ausgaben, 37 Prozent der Unternehmen nutzen KI, 6 Prozent erreichen einen signifikanten EBIT-Beitrag {{bitkom-markt,destatis,mckinsey}}.',
  'Die Schere zwischen Nutzung und Rendite bleibt: 88 Prozent nutzen KI in mindestens einer Funktion, 37 Prozent sehen einen EBIT-Beitrag, 6 Prozent sind Spitzenreiter {{mckinsey}}.',
 ],
 'sections': [
  {'id': 'markt', 'h2': 'Markt und Ausgaben', 'html': table('Weltmarkt und Deutschland',
            ['Wert', 'Kennzahl', 'Zeitraum', 'Quelle'],
            [['4.050 Mrd. $', 'Weltweite KI-Ausgaben (Gartner)', '2027', '{{gartner-ai}}'],
             ['+47,5 %', 'Wachstum der KI-Ausgaben', '2027', '{{gartner-ai}}'],
             ['2.397 Mrd. $', 'KI-Infrastruktur', '2027', '{{gartner-ai}}'],
             ['59 %', 'Anteil der Infrastruktur an den KI-Ausgaben', '2027', '{{gartner-ai}}'],
             ['649 Mrd. $', 'KI-Software', '2027', '{{gartner-ai}}'],
             ['746 Mrd. $', 'KI-Services', '2027', '{{gartner-ai}}'],
             ['67 Mrd. $', 'KI-Agenten und Assistenten (von 30 Mrd. 2026)', '2027', '{{gartner-ai}}'],
             ['51 Mrd. $', 'Generative-KI-Modelle', '2027', '{{gartner-ai}}'],
             ['7.352 Mrd. $', 'Weltweite IT-Ausgaben', '2027', '{{gartner-it}}'],
             ['1.366 Mrd. $', 'Rechenzentrumsausgaben', '2027', '{{gartner-it}}'],
             ['940,5 Mrd. $', 'Weltweite KI- und GenKI-Ausgaben (IDC)', '2026', '{{idc-quanta}}'],
             ['1.300 Mrd. $', 'Weltweite KI-Ausgaben (IDC-Prognose)', '2029', '{{idc}}'],
             ['20 %', 'KI-Anteil an Business-Technologieausgaben (Forrester)', '2027', '{{forrester}}'],
             ['40,3 Mrd. €', 'KI-Ausgaben Deutschland', '2027', '{{bitkom-markt}}'],
             ['28,7 Mrd. €', 'KI-Ausgaben Deutschland', '2026', '{{bitkom-markt}}'],
             ['11,5 Mrd. €', 'Ausgaben für generative KI in Deutschland', '2026', '{{bitkom-markt}}']],
            'Die Werte sind unterschiedlich abgegrenzt und nicht addierbar. Details in den jeweiligen Detailseiten.')},
  {'id': 'verbreitung', 'h2': 'Verbreitung', 'html': table('Nutzung nach Erhebung, Größe und Branche',
            ['Wert', 'Kennzahl', 'Zeitraum', 'Quelle'],
            [['32,5 %', 'Unternehmen mit KI-Nutzung, EU-27', '2026', '{{eurostat-news}}'],
             ['20,0 %', 'Unternehmen mit KI-Nutzung, EU-27', '2025', '{{eurostat-news}}'],
             ['13,5 %', 'Unternehmen mit KI-Nutzung, EU-27', '2024', '{{eurostat-news}}'],
             ['37 %', 'Unternehmen mit KI-Nutzung, Deutschland ab 10 Beschäftigten', '2026', '{{destatis}}'],
             ['26 %', 'Unternehmen mit KI-Nutzung, Deutschland', '2025', '{{destatis}}'],
             ['73 %', 'KI-Nutzung bei Unternehmen ab 250 Beschäftigten', '2026', '{{destatis}}'],
             ['49 %', 'KI-Nutzung bei 50 bis 249 Beschäftigten', '2026', '{{destatis}}'],
             ['33 %', 'KI-Nutzung bei 10 bis 49 Beschäftigten', '2026', '{{destatis}}'],
             ['57 %', 'Unternehmen ab 20 Beschäftigten, die KI einsetzen (Bitkom)', '2026', '{{bitkom-adoption}}'],
             ['38 %', 'Unternehmen, die KI planen oder diskutieren', '2026', '{{bitkom-adoption}}'],
             ['61 %', 'KI-Nutzung in Industrie und industrienahen Diensten (IW)', '2026', '{{iw}}'],
             ['92 %', 'KI-Nutzung großer Industrieunternehmen (IW)', '2026', '{{iw}}'],
             ['88 %', 'Organisationen mit KI in mindestens einer Funktion (McKinsey)', '2026', '{{mckinsey}}'],
             ['62,5 %', 'KI-Nutzung in Information und Kommunikation, EU', '2025', '{{eurostat-report}}'],
             ['40,4 %', 'KI-Nutzung bei freiberuflichen und technischen Diensten, EU', '2025', '{{eurostat-report}}'],
             ['10,8 %', 'KI-Nutzung im Baugewerbe, EU', '2025', '{{eurostat-report}}'],
             ['50 %', 'KI-nutzende Unternehmen, die nur Gratis-Tools verwenden (IW)', '2026', '{{iw}}'],
             ['30,4 %', 'Anteil reiner Gratis-Nutzer an allen Unternehmen (IW)', '2026', '{{iw}}']],
            'Die Erhebungen haben unterschiedliche Grundgesamtheiten. Zur Einordnung siehe KI-Nutzung 2027.')},
  {'id': 'rendite', 'h2': 'Rendite und Nutzen', 'html': table('Was KI finanziell bringt',
            ['Wert', 'Kennzahl', 'Zeitraum', 'Quelle'],
            [['37 %', 'Unternehmen mit EBIT-Beitrag durch KI', '2026', '{{mckinsey}}'],
             ['6 %', 'Anteil mit signifikantem EBIT-Beitrag (mind. 5 %)', '2026', '{{mckinsey}}'],
             ['80 %', 'Befragte mit höherer eigener Produktivität', '2026', '{{mckinsey}}'],
             ['20 %', 'Unternehmen, deren KI-Nutzung durch Betriebskosten gebremst wird', '2026', '{{mckinsey}}'],
             ['28 %', 'Unternehmen mit mehr als 10 % des ICT-Budgets für KI', '2026', '{{mckinsey}}'],
             ['3,3 %', 'KI-Ausgaben als Anteil vom Umsatz (BCG)', '2026', '{{bcg}}'],
             ['7,5 %', 'Anteil „future-built“ Unternehmen (BCG)', '2026', '{{bcg}}'],
             ['41 %', 'Anteil skalierender Unternehmen (BCG)', '2026', '{{bcg}}'],
             ['3,6 %', 'Wertbeitrag vom Umsatz bei P&L-Messung', '2026', '{{bcg}}'],
             ['1,2 %', 'Wertbeitrag vom Umsatz ohne formale Messung', '2026', '{{bcg}}'],
             ['42 %', 'Unternehmen, die Agentenautonomie bis 2030 erwarten', '2026', '{{bcg}}'],
             ['5 %', 'Unternehmen mit vollständigen Agentenkontrollen', '2026', '{{bcg}}'],
             ['28 %', 'Unternehmen mit Umsatzgewinnen durch KI (Deloitte)', '2026', '{{deloitte}}'],
             ['81 %', 'Unternehmen mit schnelleren Entscheidungen', '2026', '{{deloitte}}'],
             ['44 %', 'Unternehmen, die ihre Stückkosten kennen', '2026', '{{deloitte}}'],
             ['163 %', 'Produktivitätswachstum der Top-20-Prozent-KI-Unternehmen seit 2018 (PwC)', '2025', '{{pwc}}'],
             ['14–15 %', 'Produktivitätsgewinn im Kundensupport (Stanford)', '2026', '{{stanford-economy}}'],
             ['26 %', 'Produktivitätsgewinn in der Softwareentwicklung (Stanford)', '2026', '{{stanford-economy}}'],
             ['50 %', 'Produktivitätsgewinn bei Marketingtexten (Stanford)', '2026', '{{stanford-economy}}']],
            'Die Werte beruhen auf Selbsteinschätzungen (McKinsey, Deloitte) oder Aufgabenmessungen (Stanford) und sind nicht addierbar.')},
  {'id': 'branchen', 'h2': 'Branchen', 'html': table('Sektorspezifische Befunde',
            ['Wert', 'Kennzahl', 'Zeitraum', 'Quelle'],
            [['68 %', 'Krankenhäuser mit KI an mindestens einer Stelle im Patientenpfad', '2026', '{{rolandberger}}'],
             ['12 %', 'Krankenhäuser mit KI im Regelbetrieb mehrerer Bereiche', '2026', '{{rolandberger}}'],
             ['93 %', 'Krankenhäuser ohne integrierte KI-Strategie', '2026', '{{rolandberger}}'],
             ['77 %', 'Krankenhäuser mit Personalmangel als Haupthindernis', '2026', '{{rolandberger}}'],
             ['über 90 %', 'Banken mit KI in zentralen Geschäftsbereichen (Europa)', '2026', '{{visa}}'],
             ['77 %', 'Deutsche Banken mit Kostensenkung als Hauptziel', '2026', '{{visa}}'],
             ['72 %', 'Maschinenbauer, die KI als disruptive Technologie sehen', '2026', '{{pwc-industrie}}'],
             ['28 Mrd. €', 'Jährliches Gewinnpotenzial von GenKI im Maschinenbau (VDMA/Strategy&)', '2026', '{{pwc-industrie}}'],
             ['61 %', 'Onlinehändler, die KI einen Wettbewerbsvorteil zuschreiben', '2026', '{{bitkom-commerce}}'],
             ['4 %', 'Handwerksbetriebe, die KI nutzen', '2025', '{{bitkom-handwerk}}'],
             ['84 %', 'Handwerksbetriebe, für die KI kein Thema ist', '2025', '{{bitkom-handwerk}}']],
            'Branchenstudien haben eigene Stichproben und Definitionen; die Werte sind nicht mit der Eurostat-Statistik vergleichbar.')},
  {'id': 'standort', 'h2': 'Standort und Kapital', 'html': table('Deutschland und Europa im Vergleich',
            ['Wert', 'Kennzahl', 'Zeitraum', 'Quelle'],
            [['285,9 Mrd. $', 'Private KI-Investitionen USA', '2025', '{{stanford-economy}}'],
             ['20,9 Mrd. $', 'Private KI-Investitionen Europa', '2025', '{{stanford-economy}}'],
             ['12,4 Mrd. $', 'Private KI-Investitionen China', '2025', '{{stanford-economy}}'],
             ['581,7 Mrd. $', 'Weltweite Unternehmensinvestitionen in KI', '2025', '{{stanford-economy}}'],
             ['23,1 Mrd. $', 'Rechenausgaben von OpenAI und Anthropic zusammen', '2025', '{{stanford-economy}}'],
             ['über 150 Mrd. $', 'Investitionsausgaben von Google', '2025', '{{stanford-economy}}'],
             ['5,3 Mrd. €', 'Wagniskapital für deutsche Startups (H1)', '2026', '{{ey}}'],
             ['3.053', 'Neugründungen in Deutschland (H1)', '2026', '{{ey}}'],
             ['56 %', 'Unternehmen, die sagen: Deutschland hat den Anschluss verloren', '2026', '{{bitkom-adoption}}'],
             ['34 %', 'Unternehmen, die KI als Existenzrisiko sehen', '2026', '{{bitkom-adoption}}'],
             ['1,6 %', 'Nötiges Produktivitätswachstum pro Jahr', '2026', '{{iw-potenzial}}'],
             ['0,2 % / 47 %', 'Anteil der Unternehmen, die 47 % des Produktivitätswachstums tragen', '2026', '{{iw-potenzial}}'],
             ['1,2 %', 'Anteil Deutschlands am Weltmarkt für KI-Ausgaben (eigene Rechnung)', '2027', '{{bitkom-markt,gartner-ai}}'],
             ['79 %', 'Anteil von Software und Services an den deutschen KI-Ausgaben (eigene Rechnung)', '2026', '{{bitkom-markt}}']],
            'Kapital- und Ausgabenwerte sind unterschiedliche Größen; Wechselkursrechnungen mit 1,17 USD/EUR.')},
  {'id': 'lesen', 'h2': 'Wie man die Tabelle benutzt', 'html': '''
<p>Jede Zeile dieser Seite steht in einem längeren Argument. Wer eine Zahl zitiert, sollte drei Dinge mitliefern: die Grundgesamtheit, den Zeitraum und die Definition. Ohne diese drei Angaben ist eine Prozentzahl nicht falsch, aber beliebig.</p>
<p>Zwei Beispiele. „37 Prozent der Unternehmen nutzen KI“ gilt für Deutschland, ab zehn Beschäftigten, mit einer Technologieliste, im Jahr 2026 {{destatis}}. „57 Prozent“ gilt für Deutschland, ab 20 Beschäftigten, mit einer offenen Selbsteinschätzung {{bitkom-adoption}}. Beide sind richtig, und wer sie nebeneinanderstellt, ohne die Grundgesamtheit zu nennen, erzeugt einen Widerspruch, den es nicht gibt.</p>
<p>Für eigene Berechnungen sind die Annahmen offengelegt: Der Weltmarktanteil Deutschlands nutzt Gartners KI-Zuschnitt und einen Wechselkurs von 1,17; der Anteil von Software und Services bezieht sich auf 2026 und die Bitkom-Aufteilung. Wer andere Annahmen verwendet, kommt zu anderen Zahlen, und das ist in Ordnung, solange die Annahme danebensteht.</p>
<p>Die Detailseiten: <a href="/ki-markt-2027">KI-Markt 2027</a> (Prognosen im Vergleich), <a href="/ki-adoption-2027">KI-Nutzung 2027</a> (Verbreitung und Definitionsfragen), <a href="/ki-roi-2027">KI-Rendite 2027</a> (Rendite und Payback), <a href="/ki-branchen-2027">KI nach Branchen 2027</a> (Sektoren), <a href="/ki-wettbewerb-2027">KI-Standort 2027</a> (internationaler Vergleich), <a href="/gartner-ki-trends-2027">Gartner KI-Trends 2027</a> (Prognoselisten).</p>'''},
 ],
 'faq': [
  {'q': 'Wie viele Zahlen enthält diese Übersicht?', 'a': 'Rund 60 Werte in fünf Gruppen: Markt und Ausgaben, Verbreitung, Rendite, Branchen, Standort. Jede Zeile nennt Quelle und Zeitraum; die meisten Werte stammen aus Erhebungen des Jahres 2026.'},
  {'q': 'Welche Zahl ist die wichtigste?', 'a': 'Für die Marktgröße 4,05 Billionen Dollar KI-Ausgaben 2027 (Gartner). Für die Verbreitung 37 Prozent der deutschen Unternehmen (Destatis). Für die Wirkung 37 Prozent mit EBIT-Beitrag und 6 Prozent Spitzenreiter (McKinsey) {{gartner-ai,destatis,mckinsey}}.'},
  {'q': 'Warum stehen hier verschiedene Werte für dieselbe Sache?', 'a': 'Weil Institute unterschiedlich zählen. Für 2026 nennt Gartner 2,746 Billionen Dollar KI-Ausgaben, IDC 940,5 Milliarden. Der Unterschied entsteht durch die Abgrenzung von Infrastruktur, Modellen und Anwendungen.'},
  {'q': 'Kann ich die Zahlen mit Quellenangabe übernehmen?', 'a': 'Ja, mit Quellenangabe und Datum. Die Zitate verlinken direkt auf die Originalquellen; bei eigenen Rechnungen steht die Annahme in der Detailseite.'},
 ],
 'sources': [
  {'key': 'gartner-ai', 'title': 'Gartner Forecasts AI Infrastructure Spending to Represent 59% of Total Global AI Spending in 2027', 'publisher': 'Gartner', 'date': '12.11.2026', 'url': 'https://www.gartner.com/en/newsroom/press-releases/2026-11-12-gartner-forecasts-artificial-intelligence-infrastructure-spending-to-represent-59-percent-of-total-global-artificial-intelligence-spending-in-2027'},
  {'key': 'gartner-it', 'title': 'Gartner Forecasts Worldwide IT Spending to Grow 15% in 2027, Totaling $7.35 Trillion', 'publisher': 'Gartner', 'date': '21.10.2026', 'url': 'https://www.gartner.com/en/newsroom/press-releases/2026-10-21-gartner-forecasts-worldwide-it-spending-to-grow-15-percent-in-2027-totaling-7-point-35-trillion'},
  {'key': 'forrester', 'title': 'Forrester’s 2027 Technology And Security Predictions: AI Will Account For 20% Of All Business Technology Spend', 'publisher': 'Forrester', 'date': '21.10.2026', 'url': 'https://www.forrester.com/press-newsroom/forresters-2027-technology-and-security-predictions-ai-will-account-for-20-of-all-business-technology-spend/'},
  {'key': 'idc-quanta', 'title': 'The 2027 AI Investment Case (IDC Quanta Insights Report)', 'publisher': 'IDC', 'date': 'Oktober 2026', 'url': 'https://www.idc.com/wp-content/uploads/2026/10/IDC-Quanta-Insights-Report-AI-Investment-Case-Report.pdf'},
  {'key': 'idc', 'title': 'IDC: Agentic AI to Dominate IT Budget Expansion, Exceeding 26% of Worldwide IT Spending and $1.3T in 2029', 'publisher': 'IDC über HPCwire', 'date': '26.08.2025', 'url': 'https://www.hpcwire.com/aiwire/2025/08/26/idc-agentic-ai-to-dominate-it-budget-expansion-over-next-5-years-exceeding-26-of-worldwide-it-spending-and-1-3t-in-2029/'},
  {'key': 'bitkom-markt', 'title': '28,7 Milliarden Euro für KI: Deutscher Markt wächst um 48 Prozent', 'publisher': 'Bitkom e. V.', 'date': '22.09.2026', 'url': 'https://www.bitkom.org/Presse/Presseinformation/Deutscher-KI-Markt-waechst-um-48-Prozent'},
  {'key': 'bitkom-adoption', 'title': 'Erstmals nutzt die Mehrheit der Unternehmen KI', 'publisher': 'Bitkom e. V.', 'date': '14.09.2026', 'url': 'https://www.bitkom.org/Presse/Presseinformation/Erstmals-nutzt-Mehrheit-Unternehmen-KI'},
  {'key': 'bitkom-commerce', 'title': 'Agentic Commerce: So verändert KI Online-Shopping', 'publisher': 'Bitkom e. V.', 'date': '10.04.2026', 'url': 'https://www.bitkom.org/Presse/Presseinformation/Agentic-Commerce-So-veraendert-KI-Online-Shopping'},
  {'key': 'bitkom-handwerk', 'title': 'Digitalisierung des Handwerks – Studie 2025', 'publisher': 'Bitkom e. V.', 'date': 'Januar 2026', 'url': 'https://www.bitkom.org/sites/main/files/2026-01/bitkom-studienbericht-handwerk.pdf'},
  {'key': 'destatis', 'title': 'Mehr als jedes dritte Unternehmen nutzt 2026 künstliche Intelligenz (Pressemitteilung Nr. 408)', 'publisher': 'Statistisches Bundesamt', 'date': '24.11.2026', 'url': 'https://www.destatis.de/DE/Presse/Pressemitteilungen/2026/11/PD26_408_52911.html'},
  {'key': 'eurostat-news', 'title': '1 in 3 EU businesses used AI in 2026', 'publisher': 'Eurostat', 'date': '15.12.2026', 'url': 'https://ec.europa.eu/eurostat/web/products-eurostat-news/w/ddn-20261215-2'},
  {'key': 'eurostat-report', 'title': 'The use of artificial intelligence technologies in the European Union – Key results, 2026 edition', 'publisher': 'Eurostat', 'date': '26.03.2026', 'url': 'https://ec.europa.eu/eurostat/documents/7870049/23260410/KS-01-26-009-EN-N.pdf'},
  {'key': 'mckinsey', 'title': 'The State of AI: Global Survey 2026', 'publisher': 'McKinsey & Company', 'date': '25.08.2026', 'url': 'https://www.mckinsey.com/capabilities/quantumblack/our-insights/the-state-of-ai'},
  {'key': 'bcg', 'title': 'The Formula for Agentic AI Value (2026 Applied AI Index)', 'publisher': 'Boston Consulting Group', 'date': '30.09.2026', 'url': 'https://www.bcg.com/publications/2026/the-formula-for-agentic-ai-value'},
  {'key': 'deloitte', 'title': 'Enterprise AI Enters an ROI Reckoning: More Use, Uneven Value, Reveals Deloitte Survey', 'publisher': 'Deloitte', 'date': '29.10.2026', 'url': 'https://www.deloitte.com/us/en/about/press-room/enterprise-ai-enters-an-roi-reckoning.html'},
  {'key': 'pwc', 'title': 'AI reshapes global labour market into two distinct paths: PwC 2026 Global AI Jobs Barometer', 'publisher': 'PwC', 'date': '15.06.2026', 'url': 'https://www.pwc.com/gx/en/news-room/press-releases/2026/pwc-2026-ai-jobs-barometer.html'},
  {'key': 'stanford-economy', 'title': 'Economy – The 2026 AI Index Report', 'publisher': 'Stanford HAI', 'date': '2026', 'url': 'https://hai.stanford.edu/ai-index/2026-ai-index-report/economy'},
  {'key': 'iw', 'title': 'KI in Unternehmen: Breit genutzt, aber oft nur mit Gratis-Tools (IW-Kurzbericht 86/2026)', 'publisher': 'Institut der deutschen Wirtschaft', 'date': '01.12.2026', 'url': 'https://www.iwkoeln.de/fileadmin/user_upload/Studien/Kurzberichte/PDF/2026/IW-Kurzbericht_2026-KI-Einsatz-in-Unternehmen.pdf'},
  {'key': 'iw-potenzial', 'title': 'Potenzialräume in Deutschland – Produktivität steigern, Wettbewerbsfähigkeit zurückgewinnen', 'publisher': 'Institut der deutschen Wirtschaft', 'date': '25.11.2026', 'url': 'https://www.iwkoeln.de/studien/tillman-hoenig-hanno-kempermann-christian-kestermann-potenzialraeume-in-deutschland-produktivitaet-steigern-wettbewerbsfaehigkeit-zurueckgewinnen.html'},
  {'key': 'rolandberger', 'title': 'KI im Krankenhaus: Krankenhaus IT-Monitor 2026', 'publisher': 'Roland Berger', 'date': '07.12.2026', 'url': 'https://www.rolandberger.com/de/insights/publications/studie/ki-im-krankenhaus--krankenhaus-it-monitor-2026'},
  {'key': 'visa', 'title': 'Deutsche Banken fokussieren beim Einsatz von künstlicher Intelligenz auf Effizienz', 'publisher': 'Visa Consulting & Analytics', 'date': '16.07.2026', 'url': 'https://www.visa.de/uber-visa/newsroom/press-releases.3458764.html'},
  {'key': 'pwc-industrie', 'title': 'Industrial AI im deutschen Maschinenbau (Maschinenbau-Barometer Q1/2026)', 'publisher': 'PwC Deutschland', 'date': '13.04.2026', 'url': 'https://www.pwc.de/de/executive-insights/industrial-ai-im-deutschen-maschinenbau.html'},
  {'key': 'ey', 'title': '5,3 Milliarden Euro Risikokapital für Jungunternehmen in Deutschland im ersten Halbjahr 2026 (EY Startup-Barometer)', 'publisher': 'EY Deutschland', 'date': '22.07.2026', 'url': 'https://www.ey.com/de_de/newsroom/2026/07/ey-startup-barometer-deutschland-juli-2026'},
 ],
 'related': ['ki-markt-2027', 'ki-adoption-2027', 'ki-roi-2027', 'ki-branchen-2027', 'ki-wettbewerb-2027', 'gartner-ki-trends-2027'],
 'card_kind': 'Daten',
 'card_title': 'KI 2027 in Zahlen',
 'card_text': '60 Werte mit Quelle und Stichtag, zum Nachschlagen und Verlinken.',
})

# ---------------------------------------------------------------- Tokens aufloesen
# FAQ-Antworten bleiben reiner Text (FAQPage-Schema): Quellen werden als Kurzname
# in Klammern genannt statt als sup-Link.
SHORT = {
    'Gartner': 'Gartner', 'Forrester': 'Forrester', 'Bitkom e. V.': 'Bitkom',
    'Statistisches Bundesamt': 'Destatis', 'Eurostat': 'Eurostat',
    'McKinsey & Company': 'McKinsey', 'Boston Consulting Group': 'BCG', 'Deloitte': 'Deloitte',
    'PwC': 'PwC', 'PwC Deutschland': 'PwC', 'Stanford HAI': 'Stanford',
    'Institut der deutschen Wirtschaft': 'IW Köln', 'Roland Berger': 'Roland Berger',
    'Visa Consulting & Analytics': 'Visa', 'EY Deutschland': 'EY', 'IDC': 'IDC',
    'IDC über HPCwire': 'IDC', '80,000 Hours': '80,000 Hours', 'Fortune': 'Fortune',
    'BARC': 'BARC',
}


def Tfaq(html, keys, sources):
    def rep(m):
        names = []
        for k in m.group(1).split(','):
            k = k.strip()
            if k not in keys:
                raise KeyError('unbekannte Quelle: %s' % k)
            pub = sources[keys[k] - 1]['publisher']
            name = SHORT.get(pub, pub.split()[0])
            if name not in names:
                names.append(name)
        return ' (%s)' % ', '.join(names)
    return re.sub(r' {2,}', ' ', TOKEN.sub(rep, html))


for _p in PAGES:
    _keys = {s['key']: i + 1 for i, s in enumerate(_p['sources'])}
    _p['answer'] = T(_p['answer'], _keys)
    _p['tldr'] = [T(x, _keys) for x in _p['tldr']]
    for _s in _p['sections']:
        _s['html'] = T(_s['html'], _keys)
    for _f in _p['faq']:
        _f['a'] = Tfaq(_f['a'], _keys, _p['sources'])
