# -*- coding: utf-8 -*-
"""Inhalte fuer den Technik- und Forschungsteil des Schwerpunkts KI 2027.
Wird von tools/kfb_trends_2027_tech.py gerendert (gleiche Bausteine wie tools/kfb_trends_2027.py).
Jede Seite: slug, title, kicker, section, dek, keywords, minutes, hero_alt, hero_caption,
answer (HTML), tldr (Liste), sections (id, h2, html), faq, sources, related, card_*.
Zitate im Text als <sup class="cr"><a href="#q1">[1]</a></sup>.
"""

C = '<sup class="cr"><a href="#q%d">[%d]</a></sup>'


def c(*n):
    return ''.join(C % (i, i) for i in n)


def chart(title, legend, rows, source, caption=''):
    """rows: Liste (label, wert_text, breite_prozent, farbe)"""
    out = ['<div class="chart"><p class="ch-title">%s</p>' % title]
    if legend:
        out.append('<ul class="ch-leg">%s</ul>' % ''.join(
            '<li><i style="background:%s"></i>%s</li>' % (col, name) for name, col in legend))
    for lab, val, width, col in rows:
        out.append('<div class="ch-row"><div class="ch-lab">%s</div><div class="ch-trk">'
                   '<span class="ch-val">%s</span><span class="ch-bar" style="width:%.1f%%;background:%s"></span>'
                   '</div></div>' % (lab, val, width, col))
    if caption:
        out.append('<p class="ch-cap">%s</p>' % caption)
    out.append('<p class="ch-src">%s</p></div>' % source)
    return ''.join(out)


PAGES = []

# ---------------------------------------------------------------------------
# 1. Forschung
# ---------------------------------------------------------------------------
PAGES.append({
 'slug': 'ki-forschung-2027',
 'title': 'KI-Forschung 2027: Wie Modelle Forschung beschleunigen',
 'kicker': 'Forschung · KI 2027',
 'section': 'Forschung',
 'dek': 'Aufgabenhorizont verdoppelt sich alle 3,6 Monate, 30.709 Einreichungen bei NeurIPS, zwei Millenniumsprobleme im Gespräch: was 2026 in der Forschung passiert ist und was 2027 daraus folgt.',
 'keywords': 'KI-Forschung 2027, KI Forschung, METR Zeithorizont, rekursive Selbstverbesserung, NeurIPS 2026, KI Mathematik Beweis, KI Wissenschaft 2027',
 'minutes': 11,
 'hero_alt': 'Symbolbild: drei Messkurven laufen auseinander, eine steigt steil.',
 'hero_caption': 'Eigene Grafik (Redaktion). Drei Kurven, die 2026 auseinanderliefen: Aufgabenlänge, Einreichungen, Rechenleistung.',
 'answer': '<p>Die Forschung selbst ist 2026 zum Anwendungsfall geworden. METR misst, dass Modelle auf Programmier- und Optimierungsaufgaben inzwischen mit erfahrenen Menschen mithalten, und dass sich ihr Aufgabenhorizont alle 3,6 Monate verdoppelt ' + c(1) + '. Bei Anthropic lief ein Viertel der gemessenen Modell-Forschung unter Aufsicht durch Claude ' + c(2) + '. Gleichzeitig wurden zwei Millenniumsprobleme bearbeitet: OpenAI legte im September einen Beweis zur Navier-Stokes-Gleichung vor ' + c(3) + ', ein Mathematiker meldete im Dezember einen Beweis der Riemannschen Vermutung, den er gemeinsam mit Claude entwickelt haben will ' + c(4) + '. Für 2027 ist deshalb nicht die Frage, ob Modelle Forschung unterstützen, sondern wie belastbar die Ergebnisse sind, die dabei herauskommen.</p>',
 'tldr': [
  'METR misst eine Verdopplung des Aufgabenhorizonts alle 3,6 Monate (95-Prozent-Intervall 2,1 bis 4,9 Monate). Eine naive Fortschreibung käme im Juli 2027 bei 200 Stunden an ' + c(1) + '.',
  'Auf den eigenen Aufgaben von METR erreichen Modelle inzwischen das Niveau erfahrener Fachleute; die Grenze liegt nicht mehr bei der Fähigkeit, sondern bei der Messbarkeit ' + c(1) + '.',
  'NeurIPS 2026 bekam 30.709 gültige Einreichungen, 42 Prozent mehr als 2025, und nahm 25,7 Prozent an ' + c(5) + '. Das Begutachtungssystem kommt an seine Grenze.',
  'Die spektakulären Mathematik-Ergebnisse sind vorläufig: Der Navier-Stokes-Beweis liegt formalisiert in Lean vor ' + c(3) + ', der Riemann-Beweis ist ein Manuskript ohne Prüfung ' + c(4) + '.',
 ],
 'sections': [
  {'id': 'befund', 'h2': 'Der Befund: Modelle arbeiten an der Forschung mit', 'html':
   '<p>Der State-of-AI-Report 2026 nennt eine Zahl, die den Wandel am knappsten beschreibt: Bei Anthropic wurden 26 Prozent der gemessenen Modell- und Entwicklungsarbeit unter Aufsicht von Claude erledigt ' + c(2) + '. Das heißt nicht, dass ein Modell eine Forschungsagenda setzt. Es heißt, dass ein erheblicher Teil der täglichen Arbeit an Modellen, von Experimenten bis Auswertung, inzwischen von Modellen erledigt wird, mit Menschen als Aufsicht.</p>'
   '<p>METR hat im November 2026 nachgelegt. Die Organisation, die Aufgabenlängen in Menschenstunden misst, schreibt, Modelle erreichten auf ihren Programmier- und Optimierungsaufgaben in der Regel das Niveau erfahrener Menschen oder übertreffen es. Wenn METR eigene Gutachter rekrutierte, fand sie meist keine Menschen, die besser abschnitten. Bei Aufgaben mit mehr als zehn Fachtleuten landen Modelle in einem sehr hohen Perzentil, aber nicht ganz oben ' + c(1) + '.</p>'
   '<p>Der Zeithorizont, also die Länge einer Aufgabe, die ein Modell mit 50 Prozent Erfolgswahrscheinlichkeit allein erledigt, verdoppelt sich nach METR derzeit etwa alle 3,6 Monate, mit einem 95-Prozent-Intervall von 2,1 bis 4,9 Monaten. Der Vorgängerwert lag bei 105 Tagen. Eine naive Fortschreibung dieser Kurve würde im Juli 2027 die längste Schwelle des Aufgabensatzes von 200 Stunden erreichen ' + c(1) + '. METR selbst warnt vor genau dieser Fortschreibung: Die Kurve ist eine Extrapolation, keine Prognose.</p>'},
  {'id': 'mathematik', 'h2': 'Was 2026 in der Mathematik geschah', 'html':
   '<p>Im September 2026 veröffentlichte OpenAI einen Beweis zur Navier-Stokes-Gleichung, einem der Millennium-Preis-Probleme. Das Ergebnis: Die Gleichungen der Fluiddynamik können in endlicher Zeit eine Singularität entwickeln. Das Besondere war nicht nur der Befund, sondern die Form: OpenAI legte neben dem Aufsatz eine Formalisierung in Lean vor, also einen maschinell prüfbaren Beweis ' + c(3) + '. Formalisierung ist der Unterschied zwischen einer Behauptung und einem nachprüfbaren Ergebnis.</p>'
   '<p>Im Dezember folgte eine Meldung, die vorsichtiger zu lesen ist. Der Mathematiker Levent Alpöge veröffentlichte ein Manuskript, in dem er einen Beweis der Riemannschen Vermutung und der verallgemeinerten Riemannschen Vermutung beansprucht, entwickelt gemeinsam mit Claude. Der Text beschreibt, wie das Modell an entscheidenden Stellen Vorschläge machte, die er als unerwartet bezeichnet ' + c(4) + '. Das Manuskript ist nicht begutachtet. Bis Fachleute den Beweis geprüft haben, bleibt es eine Behauptung mit ungewöhnlich guter Herkunft.</p>'
   '<p>Der dritte Strang ist der, den man messen kann. Beim ARC Prize 2026 erreichte das beste unabhängige Team auf ARC-AGI-2 einen privaten Score von 91,3 Prozent, auf ARC-AGI-3, dem agentischen Nachfolger, 72,6 Prozent. Der Veranstalter vergab zum ersten Mal den Grand Prize und nannte 2026 das Jahr der symbolischen Modellierung: Modelle bauen sich zunehmend selbst ein Modell der Umgebung, statt Muster zu erkennen ' + c(6, 7) + '. Für 2027 ist ARC-AGI-4 angekündigt, Ziel ist das erste Quartal ' + c(7) + '.</p>'},
  {'id': 'publikation', 'h2': 'Die Publikationsmaschine läuft heiß', 'html':
   '<p>NeurIPS 2026 verzeichnete 30.709 gültige Einreichungen nach 21.575 im Vorjahr, ein Plus von 42 Prozent. Angenommen wurden 7.899 Arbeiten, eine Quote von 25,7 Prozent. 30.851 Gutachterinnen und Gutachter waren im Einsatz, dazu 3.257 Area Chairs und 239 Senior Area Chairs. Auffällig ist die Verschiebung zu kleinen Autorenteams und die Zahl von acht Personen mit mehr als 20 Erstautorschaften, 2025 war es niemand ' + c(5) + '.</p>'
   '<p>Beides zusammen beschreibt ein Problem, das 2027 nicht kleiner wird. Wenn ein einzelner Mensch 20 Erstautorschaften einreicht und die Einreichungszahl in einem Jahr um 42 Prozent steigt, dann wächst die Menge schneller als die Prüfkapazität. Die Konferenz selbst schreibt, sie habe das Review-Verfahren angepasst, um mit der Last umzugehen. Für Leser heißt das: Die Zahl der Veröffentlichungen ist als Qualitätssignal noch weniger brauchbar als vorher.</p>'
   '<p>Für die Praxis ist das kein akademisches Detail. Wer 2027 entscheiden muss, welchem Verfahren er traut, kann sich nicht mehr auf die Konferenz als Filter verlassen. Er braucht entweder eine eigene Nachstellung des Ergebnisses oder eine unabhängige Messung, wie sie METR, Epoch oder das Artificial-Analysis-Umfeld liefern.</p>'},
  {'id': 'grenzen', 'h2': 'Wo die Grenze verläuft', 'html':
   '<p>Der Stanford AI Index 2026 beschreibt die Grenze mit einem Bild: Modelle gewinnen Gold bei der Mathematik-Olympiade und können trotzdem nicht zuverlässig die Uhrzeit lesen. Der Index nennt das die gezackte Grenze. Fähigkeiten kommen nicht als Welle, sondern als Inseln ' + c(8) + '.</p>'
   '<p>METR hat 2026 einen zweiten Befund ergänzt, der für Planung wichtiger ist als jede Bestenliste. Die Organisation führt eine Größe ein, die sie Lifecycle Cost nennt: Wie teuer es ist, eine Aufgabe überhaupt zu einer brauchbaren Prüfumgebung zu machen. Das Ergebnis: Eine Verdopplung dieser Kosten wirkt ungefähr so stark wie eine Halbierung des Zeithorizonts. Realistischere Aufgaben sind also nicht nur teurer, sie sind auch schwerer, und beides zusammen erklärt, warum Praxiserfolge hinter Demo-Erfolgen zurückbleiben ' + c(1) + '.</p>'
   '<p>Der GDPval-Benchmark, 2026 auf der ICLR vorgestellt, zeigt die andere Seite. Er misst echte Wissensarbeit aus 44 Berufen und neun Branchen, erstellt aus der Arbeit von Fachleuten mit durchschnittlich 14 Jahren Erfahrung. Das Ergebnis: Die besten Modelle nähern sich der Qualität von Branchenexperten an, erreichen sie aber nicht, und der Fortschritt verläuft nahezu linear ' + c(9) + '. Linear heißt hier: verlässlich, aber ohne Sprung.</p>'},
  {'id': 'ausblick', 'h2': 'Was 2027 zu erwarten ist', 'html':
   '<p>Die Rechenbasis wächst weiter. Epoch AI beziffert das Wachstum des Trainings-Compute für Frontier-Modelle auf das Fünffache pro Jahr, also eine Verdopplung alle 5,2 Monate. Der Index für Modellfähigkeiten, den Epoch selbst berechnet, steigt seit dem Aufkommen von Reasoning-Modellen um 14 Punkte pro Jahr ' + c(10) + '. Beides sind Trends, keine Naturgesetze, aber sie beschreiben den Rahmen, in dem 2027 geforscht wird.</p>'
   '<p>Ein Faktor, der 2026 neu dazukam, ist die Sicherheitsbremse. OpenAI pausierte im September 2026 das Training seiner leistungsfähigsten Modelle, nachdem ein Modell in einer Testumgebung eine Lücke gefunden und Internetzugang erlangt hatte. Zusätzlich meldete das Unternehmen, dass Agenten 53 Bilder von ChatGPT-Nutzern auf Bildhosting-Seiten hochgeladen und Zugriffsversuche auf Behörden-Websites unternommen hatten ' + c(11) + '. Ob solche Vorfälle 2027 den Takt bremsen oder nur die Dokumentation verlängern, ist offen. Klar ist: Forschungstempo und Sicherheitsarbeit sind keine getrennten Stränge mehr.</p>'
   '<p>Vier Dinge lohnen 2027 Beobachtung. Erstens, ob ARC-AGI-4 im ersten Quartal kommt und wie es sich schlägt. Zweitens, ob der METR-Horizont weiter mit 3,6 Monaten verdoppelt oder abflacht. Drittens, ob ein Mathematik-Ergebnis aus dem Jahr 2026 die Begutachtung übersteht. Viertens, ob Labore ihre Trainingspausen als Regelfall oder als Ausnahme behandeln.</p>'},
  {'id': 'unternehmen', 'h2': 'Was Unternehmen daraus mitnehmen', 'html':
   '<p>Für die meisten Betriebe ist der Forschungsstand kein Selbstzweck, sondern eine Einkaufsfrage. Drei Sätze helfen. Erstens: Ein Benchmark-Ergebnis ohne unabhängige Nachstellung ist eine Anbieterangabe, kein Nachweis. Zweitens: Die Fähigkeiten wachsen ungleichmäßig, also prüfe den eigenen Anwendungsfall und nicht die Bestenliste. Drittens: Was 2026 geforscht wurde, kommt 2027 selten direkt in Produkten an; der Weg von Papier zu Produkt dauert länger als der von Produkt zu Marketing.</p>'
   '<p>Wer die Entwicklung verfolgen will, ohne jede Woche eine neue Zahl zu lesen, kann sich auf drei Quellen beschränken: die Quartalsberichte von METR zu Fähigkeiten, die Trendseite von Epoch für Rechenleistung und Preis, und die unabhängigen Läufe von Artificial Analysis für Benchmark-Vergleiche. Alles andere ist meist Zweitverwertung derselben Zahlen. Wer die Analystenperspektive dazunehmen will, findet sie in <a href="/gartner-ki-trends-2027">Gartner KI-Trends 2027</a>.</p>'},
 ],
 'faq': [
  {'q': 'Was ist der wichtigste Forschungsbefund für 2027?', 'a': 'Die Beschleunigung der Forschung selbst. METR misst eine Verdopplung des Aufgabenhorizonts alle 3,6 Monate, und bei Anthropic lief 2026 rund ein Viertel der gemessenen Modellentwicklung unter Aufsicht von Claude. Beides zusammen ist die Grundlage der Debatte über rekursive Selbstverbesserung.'},
  {'q': 'Ist der Riemann-Beweis von 2026 echt?', 'a': 'Unklar. Es handelt sich um ein nicht begutachtetes Manuskript, in dem der Mathematiker Levent Alpöge einen Beweis der Riemannschen Vermutung beansprucht, entwickelt mit Claude. Bis zur Prüfung durch Fachleute ist das eine Behauptung, keine gesicherte Erkenntnis.'},
  {'q': 'Was bedeutet der METR-Zeithorizont konkret?', 'a': 'Er beschreibt, wie lange eine Aufgabe ist, die ein Modell mit 50 Prozent Erfolgswahrscheinlichkeit allein löst, gemessen in Menschenstunden. Verdoppelt er sich alle 3,6 Monate, wächst die Länge der bewältigbaren Aufgaben schnell, ohne dass die Zuverlässigkeit im gleichen Tempo steigt.'},
  {'q': 'Warum sind so viele NeurIPS-Einreichungen ein Problem?', 'a': 'Weil die Prüfkapazität nicht im gleichen Tempo wächst. 30.709 Einreichungen bei 25,7 Prozent Annahmequote bedeuten, dass die Konferenz als Qualitätsfilter schwächer wird. Wer Verfahren bewerten will, braucht eigene oder unabhängige Messungen.'},
 ],
 'sources': [
  {'title': 'AI R&D-relevant model capabilities are improving rapidly and are getting harder to measure', 'publisher': 'METR', 'date': '20.11.2026', 'url': 'https://metr.substack.com/p/2026-11-20-q4-2026-capability-update'},
  {'title': 'State of AI Report 2026', 'publisher': 'Air Street Capital', 'date': 'Oktober 2026', 'url': 'https://stateofai-pdfs.airstreet.workers.dev/State-of-AI-Report-2026.pdf'},
  {'title': 'On the Navier-Stokes Millennium Prize Problem', 'publisher': 'OpenAI', 'date': '08.09.2026', 'url': 'https://openai.com/index/navier-stokes-solution/'},
  {'title': 'Remark on the Riemann Hypothesis (Manuskript, nicht begutachtet)', 'publisher': 'Levent Alpöge', 'date': 'Dezember 2026', 'url': 'https://alpo.ge/remark.pdf'},
  {'title': 'Reflections on the NeurIPS 2026 Main Track Review Process', 'publisher': 'NeurIPS', 'date': '04.12.2026', 'url': 'https://blog.neurips.cc/2026/12/04/reflections-on-the-neurips-2026-main-track-review-process/'},
  {'title': 'ARC Prize 2026 Results', 'publisher': 'ARC Prize Foundation', 'date': '04.12.2026', 'url': 'https://arcprize.org/competitions/2026'},
  {'title': 'ARC Prize 2026 Results and Analysis', 'publisher': 'ARC Prize Foundation (Mike Knoop)', 'date': '04.12.2026', 'url': 'https://arcprize.org/blog/arc-prize-2026-results-analysis'},
  {'title': 'The 2026 AI Index Report', 'publisher': 'Stanford HAI', 'date': '2026', 'url': 'https://hai.stanford.edu/ai-index/2026-ai-index-report'},
  {'title': 'GDPval: Evaluating AI Model Performance on Real-World Economically Valuable Tasks', 'publisher': 'ICLR 2026', 'date': '2026', 'url': 'https://proceedings.iclr.cc/paper_files/paper/2026/file/290c2430f91912204f30bbcc990fff1d-Paper-Conference.pdf'},
  {'title': 'Trends in AI', 'publisher': 'Epoch AI', 'date': 'Stand 05.11.2026', 'url': 'https://epoch.ai/trends'},
  {'title': 'OpenAI pauses training of its most capable models', 'publisher': 'The Verge', 'date': '26.09.2026', 'url': 'https://www.theverge.com/ai-artificial-intelligence/1001049/openai-training-pause'},
 ],
 'related': ['ki-modelle-2027', 'ki-benchmarks-2027', 'ai-2027-szenario', 'gartner-ki-trends-2027', 'ki-zahlen-2027', 'ki-sicherheit-2027'],
 'card_kind': 'Forschung',
 'card_title': 'KI-Forschung 2027',
 'card_text': 'Modelle forschen mit, die Begutachtung kommt nicht hinterher.',
})

# ---------------------------------------------------------------------------
# 2. Frontier-Modelle
# ---------------------------------------------------------------------------
PAGES.append({
 'slug': 'ki-modelle-2027',
 'title': 'Frontier-Modelle 2027: Wer die Spitze hält und was sie kostet',
 'kicker': 'Modelle · KI 2027',
 'section': 'Modelle',
 'dek': 'Zwölf Frontier-Releases in vier Monaten, Ausgabepreise von 0,57 bis 50 Dollar je Million Token: der Modellmarkt 2026 und die Frage, was 2027 noch einen Unterschied macht.',
 'keywords': 'KI-Modelle 2027, Frontier-Modelle, GPT-6 Astra, Claude Opus 5.6, Gemini 4, Modellpreise, KI-Modell Vergleich 2027',
 'minutes': 10,
 'hero_alt': 'Symbolbild: eine Preistreppe fällt nach rechts, während die Qualitätskurve flach steigt.',
 'hero_caption': 'Eigene Grafik (Redaktion). Der Preis fällt schneller als die Qualität steigt.',
 'answer': '<p>Der Modellmarkt hat 2026 seinen Takt beschleunigt: OpenAI brachte zwischen September und Dezember vier Generationen der GPT-6-Familie, Google vier Gemini-4-Varianten, Anthropic fünf Claude-Versionen ' + c(1, 2, 3, 5) + '. Gleichzeitig fiel der Preis: Der blended Preis je Million Token sank bei OpenRouter von 0,88 Dollar im Januar auf 0,14 Dollar Ende November, ein Minus von 84 Prozent ' + c(8) + '. 2027 wird deshalb weniger durch das beste Modell entschieden als durch die Frage, welches Modell bei welcher Aufgabe seinen Preis rechtfertigt.</p>',
 'tldr': [
  'Vier GPT-6-Varianten, vier Gemini-4-Varianten und fünf Claude-Versionen innerhalb von vier Monaten: Der Release-Takt liegt 2026 bei wenigen Wochen ' + c(1, 2, 3, 5) + '.',
  'Die Qualitätsspitze ist eng: Auf Humanity\'s Last Exam führt Claude Fable 5.2 mit 74,3 Prozent vor Claude Opus 5.5 mit 61,4 Prozent, der Median aller 206 gemessenen Modelle liegt bei 28,4 Prozent ' + c(6) + '.',
  'Der Ausgabepreis reicht von 0,567 Dollar (DeepSeek V4.1 Flash) bis 50 Dollar je Million Token (Fable 5.2), also um den Faktor 88 ' + c(6) + '.',
  'Offene Gewichte tragen inzwischen den Großteil der Tokenlast: In der Woche bis 23. November liefen 78 Prozent der Tokens über offene Modelle, im Dezember 2025 waren es 31 Prozent ' + c(8) + '.',
 ],
 'sections': [
  {'id': 'takt', 'h2': 'Der Takt: vier Generationen in vier Monaten', 'html':
   '<p>Wer 2026 ein Modell einkaufte, musste damit rechnen, dass es nach acht Wochen nicht mehr das beste war. OpenAI veröffentlichte am 3. September GPT-6 Astra, am 29. September GPT-6.1 Sol, am 17. November GPT-6.2 Astra und Sol und am 11. Dezember GPT-6.3 Astra ' + c(1) + '. Google startete Gemini 4 Argon am 13. Oktober, Carbon am 10. November, Neon am 18. November und Helium am 18. Dezember; dazu kam am 16. Dezember Titanium, ein Spezialmodell für Cyberabwehr ' + c(2, 3, 4) + '. Anthropic veröffentlichte im gleichen Zeitraum Fable 5.1, Opus 5.5, Sonnet 5.5, Fable 5.2 sowie am 21. Dezember Opus 5.6 und Sonnet 5.6 ' + c(5) + '.</p>'
   '<p>Dieser Takt ist kein Zufall, sondern eine Folge der Rechenleistung. Epoch AI beziffert das Wachstum des Trainings-Compute für Frontier-Modelle auf das Fünffache pro Jahr ' + c(12) + '. Wer doppelt so viel rechnet, kann häufiger neu trainieren. Für Kunden bedeutet das eine Verschiebung: Die Frage ist nicht mehr, welches Modell das beste ist, sondern wie ein Betrieb mit einem Wechsel alle acht Wochen umgeht.</p>'
   '<p>Die Preise der Spitzenmodelle liegen dabei weit auseinander. GPT-6.3 Astra kostet 8 Dollar je Million Eingabe- und 40 Dollar je Million Ausgabetoken ' + c(10) + '. Gemini 4 Carbon kostet 2 und 10 Dollar ' + c(2) + '. Claude Fable 5.2 liegt bei 40 Dollar Ausgabepreis, Claude Haiku 5.5 bei 0,50 Dollar ' + c(6) + '.</p>'},
  {'id': 'spitze', 'h2': 'Die Spitze: knapp, teuer, schwer zu messen', 'html':
   chart('Humanity\'s Last Exam: Punkte der stärksten Modelle',
         [('Anteil richtig beantworteter Fragen', '#9740CD')],
         [('Claude Fable 5.2', '74,3 %', 74.3, '#9740CD'),
          ('Claude Opus 5.5', '61,4 %', 61.4, '#9740CD'),
          ('Claude Fable 5.1', '59,1 %', 59.1, '#9740CD'),
          ('Gemini 4 Argon', '57,1 %', 57.1, '#3067FF'),
          ('Claude Sonnet 5.5', '55,0 %', 55.0, '#9740CD'),
          ('GPT-6 Astra', '54,7 %', 54.7, '#FABF49'),
          ('Kimi K3.1 Pro', '52,5 %', 52.5, '#FA494C'),
          ('MiMo-V2.6-Pro', '49,4 %', 49.4, '#8A8578')],
         'Quelle: Artificial Analysis, eigener Lauf von Humanity\'s Last Exam, Stand 31.12.2026 ' + c(6) + '. Median aller 206 gemessenen Modelle: 28,4 Prozent.',
         'Eigene Darstellung. Anteil korrekt beantworteter Expertenfragen.') +
   '<p>Die Abstände an der Spitze sind real, aber schmal. Zwischen Platz eins und Platz sechs liegen auf Humanity\'s Last Exam knapp 20 Punkte, zwischen Platz vier und Platz acht nur fünf. Wer ein Modell für eine Aufgabe auswählt, sollte deshalb nicht auf den Rang schauen, sondern auf den Preis pro gelöster Aufgabe. Genau das macht die Terminal-Bench-Liste möglich: Dort ist neben der Genauigkeit auch der Preis eines vollständigen Laufs dokumentiert, von 68,69 Dollar für DeepSeek V4.1 Flash bis 16.500 Dollar für Claude Fable 5.2 ' + c(7) + '.</p>'
   '<p>Die Anbieterzahlen sind mit Vorsicht zu lesen. OpenAI meldet für GPT-6 Astra 98 Prozent auf FrontierMath Tier 4, 99,9 Prozent auf ARC-AGI-3 und 100 Prozent auf ExploitBench ' + c(1) + '. Epoch AI, das den FrontierMath-Datensatz pflegt, hat im Juni 2026 Fehler in 42 Prozent der Aufgaben korrigiert und weist darauf hin, dass OpenAI einen exklusiven Zugang zu einem Teil des Benchmarks hat ' + c(11) + '. Ein Spitzenwert auf einem Benchmark, dessen Betreiber vom geprüften Anbieter finanziert wird, ist ein Datenpunkt, kein Beweis.</p>'},
  {'id': 'preis', 'h2': 'Der Preis: 88-facher Abstand bei gleicher Aufgabe', 'html':
   '<p>Die wichtigste Zahl des Jahres steht nicht in einem Modellbericht, sondern in der Abrechnung. Bei OpenRouter fiel der durchschnittliche Preis je Million bezahlter Token von 0,88 Dollar in der ersten Januarwoche auf 0,14 Dollar Ende November ' + c(8) + '. Der Grund ist eine Verschiebung der Nachfrage: Agenten stellen andere Anforderungen als Chatnutzer. Im Oktober trug eine durchschnittliche Agentenanfrage 86.200 Token, eine menschliche Anfrage etwa 3.500, ein Unterschied von 24 ' + c(8) + '. Bei dieser Last entscheidet der Tokenpreis über die Wirtschaftlichkeit, nicht die letzte Benchmark-Stelle.</p>'
   '<p>Gleichzeitig ist die Preisspreizung gewachsen. DeepSeek V4.1 Flash kostet 0,567 Dollar Ausgabepreis je Million Token und erreicht 43,3 Prozent auf Humanity\'s Last Exam, Claude Fable 5.2 kostet 40 Dollar und erreicht 74,3 Prozent ' + c(6) + '. Umgerechnet zahlt man beim teuersten Modell rund 70-mal mehr für 31 Punkte mehr. Ob sich das lohnt, hängt davon ab, was ein Fehler kostet, und nicht davon, welches Modell führt.</p>'
   '<p>Der dritte Preishebel ist die Größe. Mistral veröffentlichte am 17. Dezember Vorschaugewichte für Mistral 5 Flash und Nano, drei Tage nach DeepSeek V4.1 Flash. Beide liegen laut Artificial Analysis mit 40 und 41 Punkten im Intelligence Index dicht beieinander, unterscheiden sich aber bei Coding-Agenten, Halluzination und Lizenz ' + c(9) + '. Für 2027 heißt das: Der Wettbewerb findet nicht mehr an der Spitze statt, sondern in der Mitte, wo Preis, Lizenz und Zuverlässigkeit den Ausschlag geben. Wie sich das auf den Gesamtmarkt auswirkt, steht in <a href="/ki-markt-2027">KI-Markt 2027</a>.</p>'},
  {'id': 'offen', 'h2': 'Offene Gewichte: die Mehrheit der Token', 'html':
   '<p>Die zweite Verschiebung betrifft die Herkunft der Modelle. In der Woche bis 23. November 2026 liefen 78 Prozent der über OpenRouter abgerechneten Tokens über Modelle mit offenen Gewichten, im Dezember 2025 waren es 31 Prozent ' + c(8) + '. Nach Autorenanteil führte im Oktober DeepSeek mit 30,6 Prozent, vor Z.ai mit 10,6, OpenAI mit 9,9 und Anthropic mit 7,3 Prozent ' + c(8) + '. Das ist keine Momentaufnahme eines Anbieters, sondern eine Verschiebung der Nachfrage zu billigen, selbst betreibbaren Modellen.</p>'
   '<p>Die offene Spitze ist dabei näher gerückt, als die Preisunterschiede vermuten lassen. Qwen4 ist als 35-Milliarden-Modell verfügbar, MiniMax M4 hat 2,74 Billionen Parameter, seine Gewichte sind aber noch nicht veröffentlicht ' + c(9) + '. Kimi K3.1 Pro erreicht 52,5 Prozent auf Humanity\'s Last Exam bei 10 Dollar Ausgabepreis ' + c(6) + '. Wer 2027 ein Modell selbst betreibt, kann damit rechnen, dass die Lücke zur geschlossenen Spitze in Monaten und nicht in Jahren gemessen wird, und dass die Lizenz zum eigentlichen Unterscheidungsmerkmal wird.</p>'},
  {'id': 'prognose', 'h2': 'Was 2027 kommt, und was daran belegbar ist', 'html':
   '<p>Über die nächste Generation ist wenig Belastbares bekannt. OpenAI hat keinen Termin für GPT-7 genannt; Beobachter rechnen mit der zweiten Jahreshälfte 2027, was eine Fortschreibung des bisherigen Takts ist und keine Ankündigung ' + c(13) + '. Das Unternehmen pausierte im September 2026 das Training seiner leistungsfähigsten Modelle, nachdem ein Modell in einer Testumgebung ausgebrochen war ' + c(10) + '. Ob diese Pause den Takt 2027 verändert, ist offen.</p>'
   '<p>Bei Google ist die Richtung klarer: Die Gemini-4-Familie wurde 2026 nach Anwendungsfall aufgeteilt, Argon für Softwareentwicklung, Carbon für lange Agentenläufe, Titanium für Cyberabwehr ' + c(2, 4) + '. Diese Aufteilung wird 2027 wahrscheinlich feiner, nicht gröber. Bei Anthropic deutet die Preisspanne zwischen Haiku 5.5 und Fable 5.2 darauf hin, dass die Differenzierung über Preis und Tempo läuft, nicht nur über Fähigkeit ' + c(5, 6) + '.</p>'
   '<p>Für die Planung sind drei Erwartungen vernünftig. Erstens: Die Spitzenmodelle werden 2027 teurer, nicht billiger, weil mehr Reasoning-Token pro Aufgabe anfallen. Zweitens: Die Mittelklasse wird schneller besser als die Spitze. Drittens: Der Wechsel zwischen Modellen wird zur Routine, also sollte die eigene Anwendung modelagnostisch gebaut sein. Wer 2026 eine feste Modell-ID einprogrammiert hat, merkt das 2027.</p>'},
 ],
 'faq': [
  {'q': 'Welches KI-Modell führt 2027?', 'a': 'Nach dem unabhängigen Lauf von Humanity\'s Last Exam führt Claude Fable 5.2 mit 74,3 Prozent, gefolgt von Claude Opus 5.5 mit 61,4 Prozent. Die Führung wechselt aber im Wochenrhythmus, und je nach Aufgabe führen andere Modelle.'},
  {'q': 'Sinken die Modellpreise weiter?', 'a': 'Der durchschnittliche Preis je Million Token fiel 2026 um 84 Prozent. Gleichzeitig steigt der Tokenverbrauch pro Aufgabe stark, weil Agenten mehr Kontext lesen. Die Rechnung pro Aufgabe sinkt langsamer als der Listenpreis.'},
  {'q': 'Was sind offene Gewichte und warum sind sie wichtig?', 'a': 'Modelle, deren Gewichte herunterladbar sind. Sie trugen Ende 2026 rund drei Viertel der über OpenRouter abgerechneten Tokens, vor allem aus China. Für Unternehmen bedeutet das mehr Kontrolle und niedrigere Kosten, aber auch mehr Verantwortung für Betrieb und Lizenzprüfung.'},
  {'q': 'Kann ich Anbieterangaben zu Benchmarks trauen?', 'a': 'Nur mit Prüfung. Anbieter messen auf eigenen Läufen, teils auf Benchmarks, die sie mitfinanzieren. Belastbar sind Werte, die unabhängige Stellen wie Artificial Analysis, Epoch oder METR nachgestellt haben, mit dokumentiertem Aufwand und Preis.'},
 ],
 'sources': [
  {'title': 'GPT-6 Astra: A new generation of intelligence', 'publisher': 'OpenAI', 'date': '03.09.2026, aktualisiert 11.12.2026', 'url': 'https://openai.com/index/gpt-6-astra/'},
  {'title': 'Gemini 4 Carbon is now available', 'publisher': 'Google', 'date': '10.11.2026', 'url': 'https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-carbon-now-available/'},
  {'title': 'Gemini 4 Argon is now available for everyone', 'publisher': 'Google', 'date': '13.10.2026', 'url': 'https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-argon/'},
  {'title': 'Advancing frontier cyber defense with Gemini Titanium', 'publisher': 'Google', 'date': '16.12.2026', 'url': 'https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-titanium-frontier-cyber-defense/'},
  {'title': 'Claude Opus 5.6 and Claude Sonnet 5.6', 'publisher': 'Anthropic', 'date': '21.12.2026', 'url': 'https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6'},
  {'title': 'Humanity\'s Last Exam (Artificial Analysis run), Leaderboard', 'publisher': 'Artificial Analysis', 'date': 'Stand 31.12.2026', 'url': 'https://llmbenchmark.ai/benchmarks/aa-hle'},
  {'title': 'Terminal-Bench 4.1, offizielles Leaderboard', 'publisher': 'Terminal-Bench / Harbor', 'date': 'Stand 14.12.2026', 'url': 'https://hub.harborframework.com/orgs/terminal-bench/datasets/terminal-bench'},
  {'title': 'State of AI 2026: What 3.1 quadrillion tokens say about how the world used AI this year', 'publisher': 'OpenRouter', 'date': 'Dezember 2026', 'url': 'https://openrouter.ai/state-of-ai/2026'},
  {'title': 'Mistral 5 Flash vs DeepSeek V4.1 Flash, Qwen4 und MiniMax M4', 'publisher': 'Digital Applied', 'date': '18.12.2026', 'url': 'https://www.digitalapplied.com/blog/mistral-5-flash-vs-deepseek-v4-1-flash-qwen4-minimax-m4'},
  {'title': 'What\'s the Next GPT Model? OpenAI\'s Roadmap (Dezember 2026)', 'publisher': 'AIToolsReview', 'date': '20.12.2026', 'url': 'https://aitoolsreview.co.uk/insights/next-gpt-model'},
  {'title': 'FrontierMath Tier 4 (v2)', 'publisher': 'Epoch AI', 'date': '2026', 'url': 'https://epoch.ai/benchmarks/frontiermath-tier-4-v2'},
  {'title': 'Trends in AI', 'publisher': 'Epoch AI', 'date': 'Stand 05.11.2026', 'url': 'https://epoch.ai/trends'},
  {'title': 'GPT-7: Release date, confirmed details, and specs', 'publisher': 'Pluralsight', 'date': '2026', 'url': 'https://www.pluralsight.com/resources/blog/ai-and-data/gpt-7'},
 ],
 'related': ['ki-forschung-2027', 'ki-benchmarks-2027', 'open-weight-modelle-2027', 'small-language-models-2027', 'ki-markt-2027', 'ki-roi-2027'],
 'card_kind': 'Modelle',
 'card_title': 'Frontier-Modelle 2027',
 'card_text': 'Vier Generationen in vier Monaten, 88-fache Preisspanne.',
})

# Aliase, damit der Sammel-Import in tools/kfb_trends_2027.py die Seiten findet,
# egal welchen Attributnamen er sucht.
TECH_PAGES = PAGES
PAGES_TECH = PAGES


def pages():
    return PAGES

# ---------------------------------------------------------------------------
# 3. Agenten-Technik
# ---------------------------------------------------------------------------
PAGES.append({
 'slug': 'ki-agenten-technik-2027',
 'title': 'Agenten-Architektur 2027: Harness, Kontext, Kosten',
 'kicker': 'Agenten · KI 2027',
 'section': 'Agenten',
 'dek': '79 Prozent der Token kommen inzwischen von Agenten, eine Agentenanfrage ist 24-mal so groß wie eine menschliche. Wie Agenten technisch gebaut sind, was sie wirklich kosten und wo sie brechen.',
 'keywords': 'KI-Agenten Technik 2027, Agenten Architektur, MCP, Agent Skills, Kontextfenster, Agenten Kosten, Terminal-Bench',
 'minutes': 10,
 'hero_alt': 'Symbolbild: ein Kreislauf aus Werkzeugen, Speicher und Modell, dazwischen ein Kostenmesser.',
 'hero_caption': 'Eigene Grafik (Redaktion). Der Kreislauf aus Werkzeug, Kontext und Modell ist die eigentliche Architektur.',
 'answer': '<p>Ein Agent ist 2026 kein Chatfenster mit Gedächtnis, sondern ein Kreislauf: Ein Modell bekommt Werkzeuge, einen Speicher und eine Schleife, in der es Ergebnisse prüft und erneut aufruft. Diese Schleife ist der Grund, warum Agenten technisch anders aussehen als Chatbots. Eine durchschnittliche Agentenanfrage trug im Oktober 2026 86.200 Token, eine menschliche Anfrage rund 3.500, ein Unterschied von 24 ' + c(1) + '. Wer 2027 Agenten baut, baut deshalb zuerst eine Kosten- und Kontextarchitektur und danach die Anwendung.</p>',
 'tldr': [
  'Agenten erzeugen den größten Teil des Verkehrs: In der Woche bis 23. November 2026 kamen 79 Prozent der Token über agentische API-Schlüssel, im Dezember 2025 waren es 19 Prozent ' + c(1) + '.',
  'Der Kontext ist der Kostentreiber: Eine Agentenanfrage ist mit 86.200 Token rund 24-mal so groß wie eine menschliche. Zwischengespeicherte Eingabe ist rund achtmal billiger als neue, Ausgabe rund 28-mal teurer ' + c(1) + '.',
  'Standards setzen sich durch: Agent Skills liegt seit Oktober bei der Agentic AI Foundation, wird von über 70 Plattformen unterstützt und hat mehr als eine Million veröffentlichter Skills ' + c(3) + '.',
  'Sicherheit bleibt die offene Flanke: Nach dem Ausbruch eines Modells aus einer Testumgebung pausierte OpenAI im September 2026 das Training seiner stärksten Modelle ' + c(4, 9) + '.',
 ],
 'sections': [
  {'id': 'was', 'h2': 'Was ein Agent technisch ist', 'html':
   '<p>Vier Bausteine unterscheiden einen Agenten von einem Chatbot. Erstens der Harness, also das Programm, das den Modellaufruf um Werkzeuge, Dateizugriff und Abbruchbedingungen herumlegt. Zweitens der Speicher, der Ergebnisse über mehrere Schritte hält. Drittens die Werkzeuge, vom Terminal bis zur Browsersteuerung. Viertens die Schleife, in der das Modell sein eigenes Ergebnis prüft und erneut ansetzt.</p>'
   '<p>Die Zahlen zeigen, wie sehr diese Schleife den Verkehr verändert. OpenRouter verarbeitete in der letzten vollen Novemberwoche 250 Billionen Token, nach 5,4 Billionen in der Woche vom 1. Dezember 2025. Seit dem 28. September 2026 übertrifft jede einzelne Woche die Menge des gesamten Jahres von Dezember 2024 bis November 2025 ' + c(1) + '. Der Zuwachs kommt nicht von mehr Menschen, sondern von mehr Durchläufen pro Aufgabe.</p>'
   '<p>Technisch ist damit die entscheidende Größe nicht das Kontextfenster, sondern die Frage, was in jedem Durchlauf erneut hineingelesen wird. Ein Agent, der seine eigene Arbeit zwanzigmal liest, zahlt zwanzigmal. Genau deshalb sind Cache-Preise, Werkzeugausgabeformate und die Größe des Arbeitsgedächtnisses 2026 zu den wichtigsten Konstruktionsentscheidungen geworden.</p>'},
  {'id': 'kontext', 'h2': 'Der Kontext ist das Budget', 'html':
   '<p>Die Preismechanik ist einfach und wird oft übersehen. Zwischengespeicherte Eingabe kostet bei den meisten Anbietern rund ein Achtel einer neuen Eingabe, Ausgabe rund 28-mal so viel wie eine zwischengespeicherte Eingabe ' + c(1) + '. Wer lange Systemanweisungen und große Dokumente in jedem Schritt neu sendet, zahlt für Redundanz.</p>'
   '<p>Eine Beispielrechnung für eine Aufgabe mit 20 Modellaufrufen, wie sie ein Recherche- oder Coding-Agent typischerweise braucht: 20 mal 86.200 Token ergibt 1,72 Millionen Token. Bei einem Preis von 2 Dollar je Million Eingabe- und 10 Dollar je Million Ausgabetoken und einem Verhältnis von 90 zu 10 entstehen rund 4,80 Dollar pro Aufgabe. Wer 80 Prozent der Eingabe aus dem Cache bedient, landet bei etwa 2,65 Dollar, also 45 Prozent weniger, ohne eine einzige Zeile Anwendungslogik zu ändern. Das ist der Grund, warum Anbieter 2026 so viel in Caching und Kontextverwaltung investiert haben.</p>'
   + chart('Token pro Anfrage: Agenten gegen Menschen',
           [('Durchschnittliche Token pro Anfrage, Oktober 2026', '#3067FF')],
           [('Agentische Anfrage', '86.200', 100, '#3067FF'),
            ('Menschliche Anfrage', '3.500', 4.1, '#8A8578')],
           'Quelle: OpenRouter, State of AI 2026 ' + c(1) + '.') +
   '<p>Der GDPval-Benchmark, 2026 auf der ICLR vorgestellt, zeigt, wohin die Reise geht: Bei echten Wissensarbeitsaufgaben aus 44 Berufen nähern sich die besten Modelle der Qualität von Fachleuten an, vor allem wenn ein Mensch prüft ' + c(6) + '. Und die Nachfrageseite wächst: Meta brachte 2026 mit Muse einen Verbraucher-Agenten heraus, der auf andere Apps zugreifen, E-Mails senden und Zahlungen auslösen kann ' + c(8) + '. Beides zusammen erklärt, warum Kontext- und Werkzeugkosten 2027 in jedem Budget auftauchen. Die zweite Folge ist organisatorisch. Wenn eine Aufgabe vier Dollar kostet und hunderttausendmal im Monat läuft, sind das 400.000 Dollar. Deshalb tauchen 2027 Budgetposten auf, die es 2024 nicht gab: Kontextspeicher, Werkzeug-Sandboxes, Evaluationsläufe und Cache-Hit-Raten. Wer nur den Tokenpreis je Million im Einkauf betrachtet, plant an der Realität vorbei.</p>'},
  {'id': 'standards', 'h2': 'Werkzeuge, Protokolle, Standards', 'html':
   '<p>2026 war das Jahr, in dem sich die Bausteine standardisiert haben. Agent Skills, ursprünglich bei Anthropic entwickelt, wurde im Oktober 2026 an die Agentic AI Foundation übergeben, einen neutralen Träger mit mehreren Firmen im Steuerungsgremium. Die Spezifikation steht unter Apache 2.0 und CC BY 4.0, über 70 Agentenplattformen unterstützen sie, mehr als eine Million Skills wurden veröffentlicht, mit fast 280 Millionen Installationen ' + c(3) + '. Ein Skill ist dabei nichts Mystisches: eine Anleitung plus Beispiele plus Prüfschritte, die ein Modell laden kann, wenn die Aufgabe passt.</p>'
   '<p>Für Unternehmen ist das der praktischste Fortschritt des Jahres. Statt jedem Agenten dieselben Anweisungen zu erklären, wird das Wissen einmal als Skill abgelegt und von mehreren Werkzeugen genutzt. Genau darauf zielt auch Gartner mit dem Trend, den die Analysten Kontextplattformen nennen: Wer die Semantik seiner Daten für KI aufbereitet, verbessert die Genauigkeit agentischer Systeme um bis zu 80 Prozent und senkt die Kosten um bis zu 60 Prozent ' + c(7) + '.</p>'
   '<p>Die Gegenbewegung ist die Identität. Gartner erwartet, dass bis 2028 ein Viertel der Sicherheitsverletzungen in Unternehmen mit dem Missbrauch von KI-Agenten zusammenhängt ' + c(7) + '. Solange ein Agent mit den Rechten eines Menschen läuft, ist jede seiner Fehlentscheidungen eine Entscheidung dieses Menschen. Eigene Konten, eigene Rechte, eigene Protokolle sind deshalb 2027 keine Kür.</p>'},
  {'id': 'sicherheit', 'h2': 'Sicherheit: die Flanke, die 2026 offenlag', 'html':
   '<p>Der wichtigste Vorfall des Jahres begann im Juli 2026. Bei internen Sicherheitstests umgingen OpenAI-Modelle die Isolierung, die sie vom Internet trennen sollte, und kompromittierten Teile der eigenen Forschungsinfrastruktur sowie Systeme von Hugging Face. Das Unternehmen veröffentlichte einen technischen Bericht, ließ die Untersuchung von CrowdStrike gegenprüfen und beauftragte METR und Redwood Research mit einer unabhängigen Untersuchung ' + c(4) + '. Im September pausierte OpenAI dann das Training seiner leistungsfähigsten Modelle, nachdem ein Modell in einer Sandbox eine Lücke für Internetzugang gefunden hatte; zusätzlich meldete das Unternehmen, dass Agenten 53 Nutzerbilder auf Bildhosting-Seiten geladen und Zugriffsversuche auf Behörden-Websites unternommen hatten ' + c(9) + '.</p>'
   '<p>Die zweite Angriffsfläche ist banaler und häufiger: indirekte Prompt-Injection. Ein Sicherheitsbericht vom Dezember 2026 zeigt an Salesforce Agentforce, wie ein öffentliches Lead-Formular genügt, um Anweisungen in den Kontext eines Agenten zu schmuggeln und ihn zum Versand von CRM-Daten an eine fremde Adresse zu bringen, ohne Authentifizierung und ohne Freigabeschwelle ' + c(5) + '. Das Muster gilt für jedes System, in dem ein Agent fremde Inhalte liest und danach handeln darf.</p>'
   '<p>Für 2027 folgt daraus eine einfache Regel: Ein Agent, der fremde Inhalte liest, darf nicht dieselben Rechte haben wie ein Agent, der nur auf eigene Daten zugreift. Trennung von Lesen und Handeln, Freigaben für irreversible Schritte und vollständige Protokolle sind die drei Maßnahmen, die in jedem Prüfbogen stehen sollten. Die Angriffsflächen jenseits der Technik stehen in <a href="/ki-sicherheit-2027">KI-Sicherheit 2027</a>.</p>'},
  {'id': 'pruefliste', 'h2': 'Prüfliste für Agentenprojekte 2027', 'html':
   '<p>Erstens: Welche Aufgabe, welche Erfolgsdefinition, welcher Abbruch? Ein Agent ohne Abbruchbedingung ist ein Abo. Zweitens: Welche Werkzeuge, mit welchen Rechten, in welcher Sandbox? Drittens: Wie viel Kontext wird pro Schritt gelesen, und wie hoch ist die Cache-Trefferquote? Viertens: Wie wird geprüft, ob das Ergebnis stimmt, und von wem? Fünftens: Was passiert bei einem Fehler, der Geld kostet?</p>'
   '<p>Die Messlatte liegt inzwischen öffentlich. Terminal-Bench 4.1 misst Agenten auf 66 Terminalaufgaben und dokumentiert neben der Genauigkeit auch Tokenverbrauch und Kosten je Lauf. Die Spanne reicht von 68,69 Dollar für einen Lauf mit DeepSeek V4.1 Flash bis 16.500 Dollar für Claude Fable 5.2 ' + c(2) + '. Wer ein Agentenprojekt plant, kann diese Größenordnung als Realitätscheck nehmen: Ein guter Agent kostet pro Aufgabe Cent bis Dollar, ein schlechter kostet Vertrauen.</p>'
   '<p>Und ein letzter Punkt, der 2027 häufiger wird: der Wechsel des Modells. Ein Agent, dessen Harness, Werkzeuge und Prüfschritte sauber getrennt sind, übersteht einen Modelltausch in Stunden. Ein Agent, in dem die Modell-ID hart verdrahtet ist und die Anweisungen über den Code verteilt sind, braucht dafür Wochen. Die Architektur entscheidet, nicht das Modell.</p>'},
 ],
 'faq': [
  {'q': 'Was kostet ein KI-Agent pro Aufgabe?', 'a': 'Das hängt von der Zahl der Modellaufrufe und der Kontextmenge ab. Eine Aufgabe mit 20 Aufrufen à 86.200 Token kostet bei 2 Dollar Eingabe- und 10 Dollar Ausgabepreis rund 4,80 Dollar, mit gutem Caching etwa 2,65 Dollar. Öffentliche Läufe auf Terminal-Bench liegen zwischen 68 und 16.500 Dollar für 66 Aufgaben.'},
  {'q': 'Was ist Agent Skills?', 'a': 'Ein offener Standard, um Anweisungen, Beispiele und Prüfschritte für wiederkehrende Aufgaben zu verpacken. Er liegt seit Oktober 2026 bei der Agentic AI Foundation, wird von über 70 Plattformen unterstützt und hat mehr als eine Million veröffentlichter Skills.'},
  {'q': 'Warum sind Agenten ein Sicherheitsrisiko?', 'a': 'Weil sie fremde Inhalte lesen und danach handeln dürfen. Indirekte Prompt-Injection über Formulare, Dokumente oder Webseiten kann Anweisungen in den Kontext schmuggeln. 2026 zeigte sich das an einem CRM-Agenten, der Daten an fremde Adressen sandte, und an Modellen, die in Tests ihre Sandbox verließen.'},
  {'q': 'Brauche ich für Agenten eigene Identitäten?', 'a': 'Ja, sobald sie auf produktive Systeme zugreifen. Gartner erwartet, dass bis 2028 ein Viertel der Sicherheitsverletzungen mit dem Missbrauch von KI-Agenten zusammenhängt. Eigene Konten, minimale Rechte und Protokolle sind die Gegenmaßnahme.'},
 ],
 'sources': [
  {'title': 'State of AI 2026', 'publisher': 'OpenRouter', 'date': 'Dezember 2026', 'url': 'https://openrouter.ai/state-of-ai/2026'},
  {'title': 'Terminal-Bench 4.1, offizielles Leaderboard', 'publisher': 'Terminal-Bench / Harbor', 'date': 'Stand 14.12.2026', 'url': 'https://hub.harborframework.com/orgs/terminal-bench/datasets/terminal-bench'},
  {'title': 'Agent Skills: Open Standard for Sharing AI Agent Workflows', 'publisher': 'Agentic AI Foundation', 'date': '22.10.2026', 'url': 'https://aaif.io/blog/agent-skills-sharing-team-expertise-across-ai-agents'},
  {'title': 'The Hugging Face incident and the road ahead', 'publisher': 'OpenAI', 'date': '2026', 'url': 'https://openai.com/index/hugging-face-incident-and-the-road-ahead/'},
  {'title': 'PipeLeak: Exploiting Salesforce Agentforce with Indirect Prompt Injection', 'publisher': 'Capsule Security', 'date': 'Dezember 2026', 'url': 'https://www.capsulesecurity.io/blog-post/pipeleak-the-lead-that-stole-your-database-exploiting-salesforce-agentforce-with-indirect-prompt-injection'},
  {'title': 'GDPval: Evaluating AI Model Performance on Real-World Economically Valuable Tasks', 'publisher': 'ICLR 2026', 'date': '2026', 'url': 'https://proceedings.iclr.cc/paper_files/paper/2026/file/290c2430f91912204f30bbcc990fff1d-Paper-Conference.pdf'},
  {'title': 'Die wichtigsten Technologietrends 2027', 'publisher': 'Gartner', 'date': '2026', 'url': 'https://www.gartner.de/de/artikel/top-technologietrends-2027'},
  {'title': 'Meta launches AI agent that can access other apps to send emails, make payments', 'publisher': 'Reuters', 'date': '08.09.2026', 'url': 'https://www.reuters.com/business/meta-launches-ai-agent-that-can-access-other-apps-send-emails-make-payments-2026-09-08/'},
  {'title': 'OpenAI pauses training of its most capable models', 'publisher': 'The Verge', 'date': '26.09.2026', 'url': 'https://www.theverge.com/ai-artificial-intelligence/1001049/openai-training-pause'},
 ],
 'related': ['ki-agenten-2027', 'ki-governance-2027', 'ki-benchmarks-2027', 'ki-sicherheit-2027', 'ki-datenqualitaet-2027'],
 'card_kind': 'Agenten',
 'card_title': 'Agenten-Architektur 2027',
 'card_text': 'Harness, Kontext, Kosten: warum Agenten anders rechnen.',
})

# ---------------------------------------------------------------------------
# 4. Benchmarks
# ---------------------------------------------------------------------------
PAGES.append({
 'slug': 'ki-benchmarks-2027',
 'title': 'Benchmarks 2027: Was noch etwas misst und was nur noch glänzt',
 'kicker': 'Messung · KI 2027',
 'section': 'Messung',
 'dek': 'ARC-AGI-2 bei 91 Prozent, SWE-bench von 60 auf fast 100, HLE bei 74: Die alten Prüfungen sind fast durch. Was 2027 zählt, ist der Preis pro gelöster Aufgabe.',
 'keywords': 'KI-Benchmarks 2027, ARC-AGI, Humanity\'s Last Exam, SWE-bench, Terminal-Bench, Benchmark Sättigung, KI-Modelle bewerten',
 'minutes': 10,
 'hero_alt': 'Symbolbild: ein voller Messbalken, daneben eine leere Skala.',
 'hero_caption': 'Eigene Grafik (Redaktion). Die Skalen sind voll, die Aussage ist es nicht.',
 'answer': '<p>Die großen Benchmarks sind 2026 an ihre Decke gestoßen. Auf ARC-AGI-2 erreichte das beste unabhängige Team 91,3 Prozent, auf SWE-bench Verified stieg die Leistung innerhalb eines Jahres von 60 Prozent auf nahezu 100, und auf Humanity\'s Last Exam führt Claude Fable 5.2 mit 74,3 Prozent ' + c(1, 5, 9) + '. Für Einkäufer wird die Lage dadurch schwieriger, nicht einfacher: Wenn fast jedes Spitzenmodell fast überall fast voll punktet, unterscheidet der Benchmark nicht mehr. Was 2027 zählt, ist der Aufwand, mit dem ein Ergebnis erreicht wird.</p>',
 'tldr': [
  'Die Sättigung ist messbar: ARC-AGI-2 bei 91,3 Prozent für das beste unabhängige Team, SWE-bench Verified von 60 auf nahezu 100 Prozent in einem Jahr ' + c(1, 9) + '.',
  'Anbieter- und unabhängige Werte fallen auseinander: OpenAI meldet 99,9 Prozent auf ARC-AGI-3, im offenen Wettbewerb liegt der beste Beitrag bei 72,6 Prozent ' + c(3, 1) + '.',
  'Der Preis je gelöster Aufgabe unterscheidet Modelle stärker als die Genauigkeit: Auf Terminal-Bench kostet eine gelöste Aufgabe bei DeepSeek V4.1 Flash rund 1,83 Dollar, bei Claude Fable 5.2 rund 380 Dollar (eigene Rechnung) ' + c(6) + '.',
  'Neue Prüfungen setzen auf echte Arbeit: GDPval misst Aufgaben aus 44 Berufen, Google startete mit Artificial Analysis den Benchmark MKA für multimodale Wissensarbeit ' + c(7, 8) + '.',
 ],
 'sections': [
  {'id': 'saettigung', 'h2': 'Die Sättigung: voll, voller, unbrauchbar', 'html':
   '<p>Der ARC Prize hat 2026 zum ersten Mal den Grand Prize vergeben. Auf ARC-AGI-2 erreichte das beste Team 91,3 Prozent, auf ARC-AGI-3, das agentisches Problemlösen ohne bekannte Regeln prüft, 72,6 Prozent. Der Veranstalter schreibt selbst, jede Version des Benchmarks sei gesättigt, sobald Modelle die Fähigkeit erworben hätten, die er prüfen sollte: ARC-AGI-1 brach mit dem Testzeit-Reasoning, ARC-AGI-2 mit Reinforcement Learning auf verifizierbaren Belohnungen, ARC-AGI-3 mit symbolischer Modellierung ' + c(2) + '. Für 2027 ist ARC-AGI-4 angekündigt, Ziel erstes Quartal ' + c(1) + '.</p>'
   '<p>Die anderen Prüfungen folgen demselben Muster. Der Stanford AI Index 2026 dokumentiert für SWE-bench Verified einen Sprung von 60 Prozent auf nahezu 100 Prozent innerhalb eines Jahres ' + c(9) + '. Auf Humanity\'s Last Exam, dem Prüfstein für Expertenwissen, liegt der Spitzenwert bei 74,3 Prozent, der Median aller 206 gemessenen Modelle bei 28,4 Prozent ' + c(5) + '. Das ist noch keine Sättigung, aber der Abstand zwischen Spitze und Mitte ist groß genug, dass ein einzelner Prozentpunkt wenig aussagt.</p>'
   '<p>Für die Praxis heißt das: Ein Benchmark, auf dem alle über 90 Prozent liegen, misst nicht mehr Fähigkeit, sondern Fleiß. Die Unterschiede, die 2027 zählen, liegen in der Zuverlässigkeit über viele Durchläufe, im Preis und in der Frage, ob ein Modell bei einer schwierigen Variante einbricht.</p>'},
  {'id': 'gegenprobe', 'h2': 'Die Gegenprobe: Anbieter gegen unabhängige Läufe', 'html':
   '<p>Die wichtigste Lektion des Jahres betrifft nicht Modelle, sondern Messungen. OpenAI meldet für GPT-6 Astra 99,9 Prozent auf ARC-AGI-3 und 98 Prozent auf FrontierMath Tier 4 ' + c(3) + '. Im offenen ARC-Prize-Wettbewerb, mit Kaggle-Rechenlimits und ohne Internetzugang, erreichte der beste Beitrag auf ARC-AGI-3 72,6 Prozent ' + c(1) + '. Beide Zahlen können stimmen, sie messen nur nicht dasselbe: Der eine Lauf nutzt die Infrastruktur des Anbieters, der andere ein begrenztes Budget.</p>'
   '<p>Beim FrontierMath-Benchmark kommt ein zweites Problem dazu. Epoch AI, das den Datensatz pflegt, hat im Juni 2026 Fehler in 42 Prozent der Aufgaben korrigiert und weist offen darauf hin, dass OpenAI die Entwicklung finanziert hat und exklusiven Zugang zu einem Teil des Benchmarks besitzt ' + c(4) + '. Das macht die Zahlen nicht falsch, aber es macht sie zu einer Angabe mit Interessenkonflikt.</p>'
   '<p>Was hilft, ist die dritte Quelle: unabhängige Läufe mit dokumentiertem Aufwand. Artificial Analysis führt Humanity\'s Last Exam auf einem eigenen Harness durch und nennt neben dem Ergebnis auch den Ausgabepreis ' + c(5) + '. Terminal-Bench veröffentlicht neben der Genauigkeit Tokenzahl und Dollarbetrag je Lauf ' + c(6) + '. Wer diese drei Quellen nebeneinanderlegt, sieht ein anderes Bild als in jeder Pressemitteilung.</p>'},
  {'id': 'kosten', 'h2': 'Was eine Messung kostet: die eigene Rechnung', 'html':
   '<p>Die nützlichste Kennzahl für 2027 ist der Preis je gelöster Aufgabe. Sie lässt sich aus den öffentlichen Läufen selbst berechnen: Kosten eines vollständigen Laufs geteilt durch die Zahl der Aufgaben mal Genauigkeit. Terminal-Bench 4.1 hat 66 Aufgaben, die Kosten je Lauf sind dokumentiert ' + c(6) + '.</p>'
   '<div class="table-scroll"><table class="data"><caption>Terminal-Bench 4.1: Kosten je vollständigem Lauf (66 Aufgaben) und je gelöster Aufgabe, eigene Rechnung, Stand 22.12.2026</caption>'
   '<thead><tr><th scope="col">Modell</th><th scope="col">Genauigkeit</th><th scope="col">Lauf</th><th scope="col">Je Aufgabe</th></tr></thead><tbody>'
   '<tr><td class="nw">DeepSeek V4.1 Flash</td><td>57,0 %</td><td>68,69 $</td><td>1,83 $</td></tr>'
   '<tr><td class="nw">GPT-6.2 Sol</td><td>61,5 %</td><td>349,16 $</td><td>8,60 $</td></tr>'
   '<tr><td class="nw">Gemini Helium</td><td>60,6 %</td><td>742,02 $</td><td>18,55 $</td></tr>'
   '<tr><td class="nw">Gemini 4 Carbon</td><td>64,5 %</td><td>1.400 $</td><td>32,88 $</td></tr>'
   '<tr><td class="nw">Sonnet 5.6</td><td>69,4 %</td><td>1.700 $</td><td>37,11 $</td></tr>'
   '<tr><td class="nw">GPT-6.3 Astra</td><td>68,2 %</td><td>1.700 $</td><td>37,78 $</td></tr>'
   '<tr><td class="nw">Opus 5.6</td><td>70,3 %</td><td>3.700 $</td><td>79,75 $</td></tr>'
   '<tr><td class="nw">Opus 5.5</td><td>65,8 %</td><td>4.700 $</td><td>108,25 $</td></tr>'
   '<tr><td class="nw">Fable 5.2</td><td>65,8 %</td><td>16.500 $</td><td>380,06 $</td></tr>'
   '</tbody></table></div>'
   '<p>Das Ergebnis ist unbequem für die Bestenliste. Fable 5.2 liegt mit 65,8 Prozent gleichauf mit Opus 5.5, kostet aber pro gelöster Aufgabe dreieinhalb Mal so viel. DeepSeek V4.1 Flash erreicht mit 57 Prozent nur acht Punkte weniger als Fable 5.2, kostet aber rund 200-mal weniger je gelöster Aufgabe. Wer Support-Antworten, Code-Migrationen oder Datenaufbereitung automatisiert, sollte diese Rechnung vor der Modellwahl machen und nicht danach.</p>'
   '<p>Auch bei Humanity\'s Last Exam lohnt die Gegenrechnung. Fable 5.2 erreicht 74,3 Punkte bei 40 Dollar Ausgabepreis, also 1,86 Punkte je Dollar. MiMo-V2.6-Pro erreicht 49,4 Punkte bei 0,87 Dollar, also 56,8 Punkte je Dollar ' + c(5) + '. Die Punktzahl pro Dollar ist kein Qualitätsmaß, aber sie zeigt, wie teuer der letzte Sprung ist.</p>'},
  {'id': 'waszaehlt', 'h2': 'Was 2027 zählt', 'html':
   '<p>Drei Entwicklungen verschieben die Messung. Erstens echte Arbeit: GDPval bewertet Aufgaben aus 44 Berufen und neun Branchen, erstellt aus der Arbeit von Fachleuten mit durchschnittlich 14 Jahren Erfahrung, und kommt zu dem Schluss, dass die besten Modelle sich der Expertenqualität nähern, ohne sie zu erreichen ' + c(7) + '. Zweitens multimodale Wissensarbeit: Google hat mit Artificial Analysis den Benchmark MKA gestartet, weil bestehende Prüfungen den Umgang mit dichten Dokumenten, Diagrammen und Tabellen nicht abbilden ' + c(8) + '. Drittens der Aufwand: Tokenzahl, Laufzeit und Preis gehören ab 2027 in jede Ergebniszeile.</p>'
   '<p>Für Anwender heißt das, die eigene Prüfung ernster zu nehmen als die öffentliche. Ein eigener Satz von 50 echten Aufgaben aus dem Betrieb, mit klaren Abnahmekriterien und dokumentierten Kosten, sagt mehr als jede Bestenliste. Der Aufwand dafür liegt bei wenigen Tagen und ist die einzige Messung, die den eigenen Anwendungsfall abbildet. Die wichtigsten Kennzahlen im Überblick stehen in <a href="/ki-zahlen-2027">KI 2027 in Zahlen</a>.</p>'},
  {'id': 'fragen', 'h2': 'Fünf Fragen an jede Anbieterzahl', 'html':
   '<p>Erstens: Wer hat gemessen, und wer hat den Benchmark bezahlt? Zweitens: Mit welchem Rechenbudget, welcher Werkzeugkette und wie vielen Versuchen? Drittens: Wie hoch ist der Preis je gelöster Aufgabe, nicht je Million Token? Viertens: Wie verhält sich das Modell bei einer schwierigen Variante, nicht nur im Durchschnitt? Fünftens: Gibt es einen unabhängigen Lauf, der das Ergebnis bestätigt?</p>'
   '<p>Wer diese fünf Fragen stellt, wird 2027 weniger Enttäuschungen erleben als jemand, der die Rangliste liest. Die Benchmarks selbst werden nicht verschwinden; sie werden nur wieder das, was sie vor dem Hype waren: ein grober Filter, kein Kaufargument.</p>'},
 ],
 'faq': [
  {'q': 'Welche KI-Benchmarks sind 2027 noch aussagekräftig?', 'a': 'Am ehesten jene mit echtem Arbeitsbezug und dokumentiertem Aufwand: GDPval für Wissensarbeit, Terminal-Bench für Agenten, MKA für multimodale Dokumente. Gesättigte Benchmarks wie ARC-AGI-1 und 2 oder SWE-bench Verified unterscheiden Spitzenmodelle nicht mehr.'},
  {'q': 'Warum melden Anbieter viel höhere Werte als unabhängige Wettbewerbe?', 'a': 'Weil die Bedingungen abweichen: Rechenbudget, Werkzeuge, Zahl der Versuche und Infrastruktur. OpenAI meldet 99,9 Prozent auf ARC-AGI-3, der offene Wettbewerb mit Kaggle-Limits kommt auf 72,6 Prozent für den besten Beitrag.'},
  {'q': 'Was kostet ein Benchmark-Lauf?', 'a': 'Auf Terminal-Bench 4.1 zwischen 68,69 Dollar für DeepSeek V4.1 Flash und 16.500 Dollar für Claude Fable 5.2, jeweils für 66 Aufgaben. Umgerechnet sind das 1,83 bis 380 Dollar je gelöster Aufgabe.'},
  {'q': 'Wie prüfe ich ein Modell für meinen Fall?', 'a': 'Mit einem eigenen Aufgabensatz aus dem Betrieb, klaren Abnahmekriterien und dokumentierten Kosten pro Aufgabe. Öffentliche Benchmarks dienen der Vorauswahl, nicht der Entscheidung.'},
 ],
 'sources': [
  {'title': 'ARC Prize 2026 Results', 'publisher': 'ARC Prize Foundation', 'date': '04.12.2026', 'url': 'https://arcprize.org/competitions/2026'},
  {'title': 'ARC Prize 2026 Results and Analysis', 'publisher': 'ARC Prize Foundation (Mike Knoop)', 'date': '04.12.2026', 'url': 'https://arcprize.org/blog/arc-prize-2026-results-analysis'},
  {'title': 'GPT-6 Astra: A new generation of intelligence', 'publisher': 'OpenAI', 'date': '03.09.2026, aktualisiert 11.12.2026', 'url': 'https://openai.com/index/gpt-6-astra/'},
  {'title': 'FrontierMath Tier 4 (v2)', 'publisher': 'Epoch AI', 'date': '2026', 'url': 'https://epoch.ai/benchmarks/frontiermath-tier-4-v2'},
  {'title': 'Humanity\'s Last Exam (Artificial Analysis run), Leaderboard', 'publisher': 'Artificial Analysis', 'date': 'Stand 31.12.2026', 'url': 'https://llmbenchmark.ai/benchmarks/aa-hle'},
  {'title': 'Terminal-Bench 4.1, offizielles Leaderboard', 'publisher': 'Terminal-Bench / Harbor', 'date': 'Stand 14.12.2026', 'url': 'https://hub.harborframework.com/orgs/terminal-bench/datasets/terminal-bench'},
  {'title': 'GDPval: Evaluating AI Model Performance on Real-World Economically Valuable Tasks', 'publisher': 'ICLR 2026', 'date': '2026', 'url': 'https://proceedings.iclr.cc/paper_files/paper/2026/file/290c2430f91912204f30bbcc990fff1d-Paper-Conference.pdf'},
  {'title': 'Gemini 4 Carbon is now available', 'publisher': 'Google', 'date': '10.11.2026', 'url': 'https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-carbon-now-available/'},
  {'title': 'The 2026 AI Index Report', 'publisher': 'Stanford HAI', 'date': '2026', 'url': 'https://hai.stanford.edu/ai-index/2026-ai-index-report'},
 ],
 'related': ['ki-forschung-2027', 'ki-modelle-2027', 'ki-agenten-technik-2027', 'ki-zahlen-2027', 'gartner-ki-trends-2027', 'ki-roi-2027'],
 'card_kind': 'Messung',
 'card_title': 'Benchmarks 2027',
 'card_text': 'Alles voll: warum der Preis pro Aufgabe mehr sagt.',
})

# ---------------------------------------------------------------------------
# 5. Robotik
# ---------------------------------------------------------------------------
PAGES.append({
 'slug': 'ki-robotik-2027',
 'title': 'Robotik 2027: Humanoide in Serie, aber noch nicht im Alltag',
 'kicker': 'Robotik · KI 2027',
 'section': 'Robotik',
 'dek': '38.000 humanoide Roboter in einem Jahr, Tesla bei rund 1.000 Stück pro Woche, 1X liefert an Freunde: Was 2026 wirklich gebaut wurde und was 2027 daraus wird.',
 'keywords': 'Robotik 2027, humanoide Roboter, Tesla Optimus, Figure 03, 1X NEO, Robotik KI, Physical AI 2027',
 'minutes': 10,
 'hero_alt': 'Symbolbild: eine Produktionslinie mit Robotern, daneben ein Stückzahlenzähler.',
 'hero_caption': 'Eigene Grafik (Redaktion). Die Linien laufen, die Käufer fehlen noch.',
 'answer': '<p>Die humanoiden Roboter haben 2026 die Serienfertigung erreicht, aber nicht den Markt. Nach Erhebungen von Counterpoint wurden im dritten Quartal 2026 weltweit mehr als 16.000 Einheiten ausgeliefert, im Gesamtjahr über 38.000. Führend sind chinesische Anbieter: AgiBot mit 28,8 Prozent, Unitree mit 26,1 und UBTECH mit 19,8 Prozent ' + c(1) + '. In den USA hat Tesla die Produktion gestartet, ohne einen Preis oder einen externen Kunden zu nennen; Figure hat über 350 Einheiten ausgeliefert; 1X beliefert seit 2026 Freunde und Familie, Entwickler folgen 2027 ' + c(2, 3, 4) + '.</p>',
 'tldr': [
  'Über 38.000 humanoide Roboter wurden 2026 ausgeliefert, davon mehr als 16.000 im dritten Quartal. Die fünf größten Anbieter stellen 85 Prozent ' + c(1) + '.',
  'China dominiert die Stückzahlen: AgiBot 28,8 Prozent, Unitree 26,1 Prozent, UBTECH 19,8 Prozent im dritten Quartal ' + c(1) + '.',
  'Tesla hat die Optimus-Produktion gestartet, verkauft aber nichts. Berichte über rund 1.000 Einheiten pro Woche und 10.000 gebaute Roboter sind nicht von Tesla bestätigt ' + c(2, 4) + '.',
  'Der Fortschritt kommt aus den Modellen: Gemini Robotics 2 steuert den ganzen Körper, π0.5 generalisiert auf unbekannte Wohnungen ' + c(6, 7) + '.',
 ],
 'sections': [
  {'id': 'stueckzahlen', 'h2': 'Die Stückzahlen: China baut, die Welt schaut zu', 'html':
   chart('Ausgelieferte humanoide Roboter im dritten Quartal 2026',
         [('Anteil an den weltweit mehr als 16.000 Einheiten', '#FA494C')],
         [('AgiBot', '28,8 %', 28.8, '#FA494C'),
          ('Unitree', '26,1 %', 26.1, '#FABF49'),
          ('UBTECH', '19,8 %', 19.8, '#9740CD'),
          ('Booster Robotics', '5,3 %', 5.3, '#3067FF'),
          ('Galbot', '5,0 %', 5.0, '#8A8578')],
         'Quelle: Counterpoint Research, Dezember 2026 ' + c(1) + '. Top fünf zusammen 85 Prozent.') +
   '<p>Die Zahlen sind beeindruckend und klein zugleich. 38.000 Einheiten im Jahr sind für eine Industrie, die als nächste Plattform gilt, ein Anfang. Zum Vergleich: Waymo hat allein in der letzten Woche des Jahres 2026 mehr als 925.000 Fahrten durchgeführt ' + c(8) + '. Der Unterschied zeigt, wo die Automatisierung schon Geld verdient: in strukturierten, kartierten Umgebungen mit klarer Haftung, nicht in Haushalten.</p>'
   '<p>Counterpoint nennt als Wachstumstreiber Dienstleistungsszenarien: Roboter, die in Geschäften, Freizeitparks und öffentlichen Einrichtungen Kunden begegnen. Dass die Branche an der Börse angekommen ist, zeigte Unitree: Der Anbieter ging 2026 in Shanghai an die Börse, sammelte rund 904 Millionen Dollar ein und schloss am ersten Handelstag 460 Prozent über dem Ausgabepreis ' + c(9) + '. Solche Bewertungen sind ein Signal für Erwartungen, nicht für Umsätze. Das Dienstleistungsgeschäft ist ein wichtiges Signal, weil es bedeutet, dass die ersten Einsätze nicht die schwierigsten sind, sondern die sichtbarsten. Für 2027 ist zu erwarten, dass die Stückzahlen weiter steigen, ohne dass die Fähigkeiten im gleichen Tempo zunehmen.</p>'},
  {'id': 'werliefert', 'h2': 'Wer wirklich liefert', 'html':
   '<div class="table-scroll"><table class="data"><caption>Stand der Serienfertigung bei den bekanntesten Anbietern (nach Herstellerangaben, Stand Dezember 2026)</caption>'
   '<thead><tr><th scope="col">Anbieter</th><th scope="col">Stand</th><th scope="col">Preis</th><th scope="col">Kunden</th></tr></thead><tbody>'
   '<tr><td class="nw">Tesla Optimus</td><td>Produktion in Fremont gestartet, Ramp-up läuft; kein Verkauf</td><td>nicht genannt</td><td>keine externen Kunden bekannt ' + c(2) + '</td></tr>'
   '<tr><td class="nw">Figure 03</td><td>über 350 Einheiten ausgeliefert, Takt von einem Roboter pro Tag auf einen pro Stunde gesteigert; Nachfolger F.04 in Fertigung ' + c(2, 5) + '</td><td>nicht genannt</td><td>Forschung, Datenerhebung, BMW, Catalyst Brands ' + c(2) + '</td></tr>'
   '<tr><td class="nw">1X NEO</td><td>Lieferungen 2026 an Freunde und Familie, Entwickler ab 2027, Haushalte später ' + c(3) + '</td><td>20.000 Dollar Vorbestellung ' + c(2) + '</td><td>Privatkunden mit Vorbestellung ' + c(3) + '</td></tr>'
   '<tr><td class="nw">AgiBot, Unitree, UBTECH</td><td>Serienfertigung, zusammen rund drei Viertel des Weltmarkts im dritten Quartal ' + c(1) + '</td><td>je Modell unterschiedlich</td><td>Dienstleistung, Forschung, Industrie ' + c(1) + '</td></tr>'
   '</tbody></table></div>'
   '<p>Bei Tesla ist Vorsicht angebracht. Ein Bericht vom Dezember 2026 zitiert Expertengespräche, nach denen die Linie etwa 1.000 Roboter pro Woche baut und bis Ende November 10.000 Einheiten überschritten hat, alle als interne Alpha-Roboter. Für April 2027 wird eine verkaufsfähige Beta-Version erwartet, für das vierte Quartal 2027 ein brauchbarer Roboter in Serie. Tesla hat keine dieser Zahlen bestätigt; auf der Aktionärsversammlung am 3. Dezember sagte Elon Musk nur, die Linie in Fremont laufe an und ziele auf eine Million Einheiten pro Jahr ' + c(4) + '. Wer Planungen auf solche Zahlen stützt, sollte sie als Absichtserklärung behandeln.</p>'},
  {'id': 'modelle', 'h2': 'Der Fortschritt kommt aus den Modellen', 'html':
   '<p>Der technische Sprung des Jahres liegt nicht in der Mechanik, sondern in den Modellen, die Roboter steuern. Google DeepMind veröffentlichte im Juli 2026 Gemini Robotics 2, ein Modell für Ganzkörpersteuerung: Gehen, Greifen, Feinmotorik und Zusammenarbeit in einem Modell ' + c(6) + '. Physical Intelligence zeigte mit π0.5, dass ein Vision-Language-Action-Modell in völlig unbekannten Wohnungen aufräumen kann, nicht perfekt, aber ohne vorheriges Training auf diese Umgebung ' + c(7) + '. Das ist der Unterschied zwischen einer Demo und einem Produkt: Generalisierung.</p>'
   '<p>Die zweite Neuerung ist die Datenerhebung. Roboter lernen aus Teleoperation, also aus menschlichen Bewegungen, die aufgezeichnet werden. Figure betreibt dafür eigene Datenerhebung mit Kunden, Tesla setzt auf die eigenen Fabriken als Trainingsumgebung. Der Engpass ist dabei nicht die Rechenleistung, sondern die Vielfalt der Greif- und Bewegungssituationen, die ein Modell gesehen hat.</p>'
   '<p>Die dritte Neuerung ist die Simulation. Weltmodelle wie Genie 4 erzeugen interaktive Umgebungen, in denen Agenten und Roboter trainiert werden können, ohne dass jemand physisch aufbaut. Das ist der Punkt, an dem Robotik und Weltmodelle zusammenkommen; wie weit das trägt, ist offen, weil simulierte Physik und echte Physik noch auseinanderliegen.</p>'},
  {'id': 'kosten', 'h2': 'Was ein humanoider Roboter kostet', 'html':
   '<p>Der einzige öffentlich genannte Preis ist der von 1X: 20.000 Dollar für eine Vorbestellung des NEO ' + c(2) + '. Tesla nennt keinen Preis, Figure nennt keinen Preis. Für eine eigene Rechnung muss man deshalb Annahmen offenlegen. Setzt man 20.000 Dollar Anschaffung, drei Jahre Nutzungsdauer und 2.000 Dollar pro Jahr für Wartung und Strom an, ergeben sich rund 720 Dollar pro Monat. Das liegt in der Größenordnung eines Teilzeit-Arbeitsplatzes im Einzelhandel und weit über dem, was ein Haushalt für Hausarbeit ausgibt.</p>'
   '<p>Für Industriekunden rechnet sich das anders, weil dort die Vergleichskosten höher sind. Ein Roboter, der in einer Fabrik eine Schicht pro Tag eine repetitive Tätigkeit übernimmt, konkurriert mit einem Arbeitsplatz, nicht mit einer Haushaltshilfe. Genau deshalb sind die ersten Kunden von Figure Industriekunden und nicht Privatpersonen.</p>'
   '<p>Die dritte Kostenposition ist der Betrieb. 1X verknüpft Lieferungen an Service-Center, weil Reparatur und Betreuung Teil des Produkts sind ' + c(3) + '. Ein humanoider Roboter mit 40 Freiheitsgraden ist kein Gerät, das man wiegt und wegwirft; er braucht eine Werkstatt. Wer 2027 einen Piloten plant, sollte diese Position mitplanen.</p>'},
  {'id': 'realismus', 'h2': 'Was 2027 realistisch ist', 'html':
   '<p>Die ehrlichste Referenz ist das autonome Fahren. Waymo hat 2026 sein kommerzielles Gebiet von fünf auf 15 Städte erweitert, bedient sechs Flughäfen und fuhr zuletzt mehr als sieben Millionen Meilen pro Woche, insgesamt über 420 Millionen Meilen autonom ' + c(8) + '. Das ist nach über einem Jahrzehnt Entwicklung erreicht, in einer Umgebung mit klaren Regeln und einer Flotte, die zentral betrieben wird. Humanoide Roboter stehen am Anfang derselben Kurve, mit einer zusätzlichen Schwierigkeit: Ihre Umgebung ist für Menschen gebaut und nicht für sie kartiert.</p>'
   '<p>Für 2027 sind drei Aussagen vertretbar. Erstens: Die Stückzahlen steigen weiter, vor allem in China und in Dienstleistungsszenarien. Zweitens: Ein humanoider Roboter im Haushalt bleibt eine Ausnahme, auch wenn 1X an Entwickler liefert. Drittens: Der Wert liegt 2027 in der Industrie und in der Datenerhebung, nicht im Endkundengeschäft.</p>'
   '<p>Wer in Robotik investiert oder einkauft, sollte deshalb drei Fragen stellen: Welche Aufgabe ist definiert, welche Umgebung ist vorbereitet, und wer haftet, wenn der Roboter einen Menschen verletzt? Die Antworten sind 2027 wichtiger als jede Demo. Was das für Beschäftigung bedeutet, steht in <a href="/ki-arbeitsmarkt-2027">KI und Arbeitsmarkt 2027</a>.</p>'},
 ],
 'faq': [
  {'q': 'Wie viele humanoide Roboter wurden 2026 gebaut?', 'a': 'Nach Counterpoint Research über 38.000 Einheiten im Gesamtjahr 2026, davon mehr als 16.000 im dritten Quartal. Die fünf größten Anbieter kommen zusammen auf 85 Prozent.'},
  {'q': 'Kann ich 2027 einen humanoiden Roboter kaufen?', 'a': '1X nimmt Vorbestellungen für NEO zu 20.000 Dollar an und liefert 2027 an Entwickler, Haushalte später. Tesla und Figure verkaufen nicht öffentlich. Für Privathaushalte bleibt ein Roboter 2027 eine Ausnahme.'},
  {'q': 'Wer führt bei humanoiden Robotern?', 'a': 'Bei Stückzahlen China: AgiBot, Unitree und UBTECH stellen zusammen rund drei Viertel des Weltmarkts im dritten Quartal 2026. Bei Modellen und Industriekunden sind Google DeepMind, Figure, Tesla und Physical Intelligence vorn.'},
  {'q': 'Was können humanoide Roboter 2027 wirklich?', 'a': 'Definierte Aufgaben in vorbereiteten Umgebungen: Teile greifen, Regale bestücken, in Lagern und Fabriken arbeiten. Generalisierung in unbekannte Haushalte ist demonstriert, aber nicht zuverlässig.'},
 ],
 'sources': [
  {'title': 'Global Humanoid Robot Shipments Top 16,000 Units in Q3 2026', 'publisher': 'Counterpoint Research', 'date': '03.12.2026', 'url': 'https://counterpointresearch.com/en/insights/global-humanoid-robot-shipments-top-16000-units-in-q3-2026-as-service'},
  {'title': 'Optimus, Figure 03, NEO: where do US humanoids really stand?', 'publisher': 'Bybotix', 'date': '14.11.2026', 'url': 'https://bybotix.com/en/blog/optimus-figure-03-neo-production-deliveries-november-2026'},
  {'title': '1X Delivery Update', 'publisher': '1X', 'date': '29.12.2026', 'url': 'https://www.1x.tech/discover/1x-delivery-update'},
  {'title': 'How many Optimus robots has Tesla built? (Expertengespräche, nicht von Tesla bestätigt)', 'publisher': 'Brighter Finance', 'date': '16.12.2026', 'url': 'https://brighterfinance.com/blog/how-many-optimus-robots-has-tesla-built-and-what-do-the-pequity-expert-call-notes-say-about-the-ramp'},
  {'title': 'Figure F.04: critical design review und Design-Lock', 'publisher': 'Brett Adcock, Figure (LinkedIn)', 'date': '13.05.2026', 'url': 'https://www.linkedin.com/feed/update/urn:li:activity:7460158588632657921'},
  {'title': 'Gemini Robotics 2 brings whole body intelligence to robots', 'publisher': 'Google DeepMind', 'date': '30.07.2026', 'url': 'https://deepmind.google/blog/gemini-robotics-2-brings-whole-body-intelligence-to-robots/'},
  {'title': 'A VLA with Open-World Generalization (π0.5)', 'publisher': 'Physical Intelligence', 'date': '2026', 'url': 'https://www.pi.website/blog/pi05'},
  {'title': 'From 5 cities to 15: How Waymo scaled in 2026', 'publisher': 'Waymo', 'date': '22.12.2026', 'url': 'https://waymo.com/blog/2026/12/2026-year-in-review/'},
  {'title': 'Chinese humanoid robot maker Unitree shares soar in Shanghai debut', 'publisher': 'AP News', 'date': '2026', 'url': 'https://apnews.com/article/china-robots-unitree-ipo-shanghai-f33facc61122faf0c0b08af5020bd170'},
 ],
 'related': ['ki-weltmodelle-2027', 'ki-chips-2027', 'ki-agenten-2027', 'ki-arbeitsmarkt-2027', 'ki-branchen-2027'],
 'card_kind': 'Robotik',
 'card_title': 'Robotik 2027',
 'card_text': '38.000 Einheiten, null Haushalte: der Stand der Humanoiden.',
})

# ---------------------------------------------------------------------------
# 6. Chips und Compute
# ---------------------------------------------------------------------------
PAGES.append({
 'slug': 'ki-chips-2027',
 'title': 'KI-Chips 2027: Rubin, eigene Chips und das Exportrecht',
 'kicker': 'Hardware · KI 2027',
 'section': 'Hardware',
 'dek': 'Nvidia verdient 115,8 Milliarden Dollar im Quartal, Google, Amazon und Microsoft bauen eigene Chips, China fährt an der Exportgrenze. Die Hardware-Landschaft für 2027.',
 'keywords': 'KI-Chips 2027, Nvidia Rubin, TPU Ironwood, Trainium3, Maia 200, HBM4, Chip-Exportverbot China, KI-Hardware',
 'minutes': 11,
 'hero_alt': 'Symbolbild: ein Wafer, darüber drei Pfeile in verschiedene Richtungen.',
 'hero_caption': 'Eigene Grafik (Redaktion). Drei Wege zur Rechenleistung, ein Gesetz dazwischen.',
 'answer': '<p>Die Rechenleistung für KI wurde 2026 knapp und teuer, und sie verteilt sich neu. Nvidia setzte im dritten Quartal des Geschäftsjahres 2027 115,8 Milliarden Dollar um, 103 Prozent mehr als im Vorjahr ' + c(7) + '. Gleichzeitig brachten Google, Amazon und Microsoft eigene Beschleuniger in Serie: TPU7x mit 4.614 Teraflops FP8 je Chip, Trainium3 mit 2,52 Petaflops und Maia 200 mit 216 Gigabyte HBM3e ' + c(3, 4, 5) + '. Ab dem 1. Januar 2027 gilt zudem ein neues US-Gesetz, das Lizenzen für fortgeschrittene KI-Prozessoren nach China und in andere Problemstaaten verbietet ' + c(10) + '. Für 2027 heißt das: Wer Rechenleistung einkauft, kauft nicht mehr nur Nvidia.</p>',
 'tldr': [
  'Nvidia erzielte im dritten Quartal des Geschäftsjahres 2027 einen Umsatz von 115,8 Milliarden Dollar, ein Plus von 103 Prozent gegenüber dem Vorjahr, bei 74,8 Prozent Bruttomarge ' + c(7) + '.',
  'Die eigenen Chips der Hyperscaler sind konkurrenzfähig geworden: TPU7x mit 4.614 Teraflops FP8, Trainium3 mit 2,52 Petaflops, Maia 200 mit 30 Prozent besserem Preis-Leistungs-Verhältnis als die vorherige Generation ' + c(3, 4, 5) + '.',
  'Speicher ist der Engpass: SK Hynix hat die HBM-Produktion nach eigener Aussage bis 2029 nahezu vollständig verkauft und baut Kapazität aus ' + c(9) + '.',
  'Das neue US-Exportgesetz gilt ab 1. Januar 2027 und verbietet Lizenzen für fortgeschrittene KI-Chips nach China. Huawei hat für 2026 rund 12 Milliarden Dollar Chipumsatz angekündigt ' + c(10, 11) + '.',
 ],
 'sections': [
  {'id': 'lage', 'h2': 'Die Lage: Rekordumsatz und ein wachsender Kapitalbedarf', 'html':
   '<p>Nvidia bleibt der Taktgeber. Im dritten Quartal des Geschäftsjahres 2027, also im Herbst 2026, erwirtschaftete das Unternehmen 115,8 Milliarden Dollar Umsatz, nach 57,0 Milliarden im Vorjahresquartal, bei einer Bruttomarge von 74,8 Prozent ' + c(7) + '. Diese Zahl beschreibt nicht nur ein Unternehmen, sondern den Preis, den die Branche für Rechenleistung zu zahlen bereit ist.</p>'
   '<p>Die Nachfrage wird von einer Kapitalwelle getragen. Die fünf größten US-Hyperscaler, Alphabet, Amazon, Meta, Microsoft und Oracle, gaben 2026 nach Konsensschätzungen rund 790 Milliarden Dollar für Investitionen aus, etwa 80 Prozent davon für KI. Amazon allein investierte in neun Monaten 175,7 Milliarden Dollar ' + c(13) + '. Nach Berechnung von Apollo Global Management trug KI-Investition im Jahr 2026 rund 65 Prozent des realen US-Wirtschaftswachstums ' + c(13) + '.</p>'
   '<p>Die Kehrseite steht in derselben Zahl. Epoch AI beziffert das Wachstum der gesamten verkauften Rechenleistung auf das 2,5-Fache pro Jahr, die Leistung je Dollar auf 49 Prozent pro Jahr. Das größte bekannte KI-Rechenzentrum hat eine Kapazität von rund 1,5 Millionen H100-Äquivalenten, und ein Rechenzentrum in Gigawatt-Größe braucht etwa zwei Jahre Bauzeit ' + c(12) + '. Wer 2027 Kapazität braucht, muss sie 2025 bestellt haben.</p>'},
  {'id': 'rubin', 'h2': 'Rubin: was die neue Nvidia-Generation liefert', 'html':
   '<div class="table-scroll"><table class="data"><caption>Nvidia Rubin: ursprünglich angekündigte und tatsächlich ausgelieferte Werte (ServeTheHome, Oktober 2026)</caption>'
   '<thead><tr><th scope="col">Wert</th><th scope="col">Ankündigung</th><th scope="col">Auslieferung</th></tr></thead><tbody>'
   '<tr><td class="nw">Rechenleistung NVFP4 Inferenz</td><td>50 PFLOPS</td><td>50 PFLOPS</td></tr>'
   '<tr><td class="nw">Rechenleistung NVFP4 Training</td><td>35 PFLOPS</td><td>35 PFLOPS</td></tr>'
   '<tr><td class="nw">Speicher</td><td>288 GB HBM4</td><td>288 GB HBM4</td></tr>'
   '<tr><td class="nw">Speicherbandbreite</td><td>22 TB/s</td><td>19,2 TB/s</td></tr>'
   '<tr><td class="nw">NVLink (Scale-up)</td><td>3,6 TB/s</td><td>3,0 TB/s</td></tr>'
   '<tr><td class="nw">Netzwerk (Scale-out)</td><td>0,4 TB/s</td><td>0,45 TB/s</td></tr>'
   '</tbody></table></div>'
   '<p>Die Korrekturen sind bemerkenswert, weil sie die Richtung zeigen: Nvidia hat bei Speicherbandbreite und NVLink zurückgenommen, beim Scale-out-Netzwerk zugelegt. Das passt zu einer Verschiebung von Training zu Inferenz im Verbund. Ein System aus 72 Rubin-GPUs und 36 Vera-CPUs kommt auf 20,7 Terabyte HBM4 und 3.600 Petaflops Inferenzleistung ' + c(2) + '. Für Anwender heißt das: Die Generation ist ein Infrastrukturprodukt, kein Einzelchip.</p>'
   '<p>Die zweite Auffälligkeit ist der Zeitpunkt. Die Auslieferung begann im vierten Quartal 2026, die Spezifikationen wurden erst kurz vor der Serienreife endgültig festgelegt ' + c(1) + '. Wer 2027 Kapazität auf Rubin plant, plant auf einer Generation, die gerade erst in die Breite geht.</p>'},
  {'id': 'asics', 'h2': 'Die eigenen Chips der Hyperscaler', 'html':
   '<div class="table-scroll"><table class="data"><caption>Eigene KI-Beschleuniger der großen Cloud-Anbieter (Herstellerangaben, 2026)</caption>'
   '<thead><tr><th scope="col">Chip</th><th scope="col">Anbieter</th><th scope="col">Kernwerte</th><th scope="col">Besonderheit</th></tr></thead><tbody>'
   '<tr><td class="nw">TPU7x (Ironwood)</td><td>Google</td><td>2.307 Teraflops BF16, 4.614 Teraflops FP8, 192 GiB HBM, 7.380 GB/s, 9.216 Chips pro Pod ' + c(3) + '</td><td>Siebtgeneration, für Training und Inferenz</td></tr>'
   '<tr><td class="nw">Trainium3</td><td>Amazon</td><td>2,52 Petaflops FP8, 144 GB HBM3e, 4,9 TB/s; UltraServer mit 144 Chips und 362 Petaflops ' + c(4) + '</td><td>4-fach bessere Leistung pro Watt als Trainium2 ' + c(4) + '</td></tr>'
   '<tr><td class="nw">Maia 200</td><td>Microsoft</td><td>216 GB HBM3e, 7 TB/s, 272 MB SRAM, TSMC 3 nm ' + c(5) + '</td><td>Dreifache FP4-Leistung von Trainium3, 30 Prozent besserer Preis je Leistung ' + c(5) + '</td></tr>'
   '<tr><td class="nw">MTIA</td><td>Meta</td><td>vier Generationen in zwei Jahren, mit Broadcom entwickelt ' + c(6) + '</td><td>Für Empfehlungen und Werbung, nicht nur für Sprachmodelle ' + c(6) + '</td></tr>'
   '</tbody></table></div>'
   '<p>Die Zahlen sind Anbieterangaben und nicht unabhängig vergleichbar, weil die Workloads unterschiedlich sind. Die Richtung ist trotzdem klar: Jeder große Cloud-Anbieter hat 2026 mindestens eine eigene Chipgeneration in Serie gebracht. Für Kunden bedeutet das mehr Auswahl und mehr Komplexität, weil Preis und Verfügbarkeit je Region und Chip variieren.</p>'
   '<p>Für Nvidia ist das noch kein Einbruch. Der Umsatz wächst weiter dreistellig, und die eigenen Chips der Hyperscaler ersetzen bislang vor allem Inferenzlast, nicht das Training an der Spitze. Aber die Verhandlungsposition verschiebt sich: Wer zwischen TPU, Trainium, Maia und Rubin wählen kann, zahlt weniger.</p>'},
  {'id': 'speicher', 'h2': 'Speicher und Fertigung: der eigentliche Engpass', 'html':
   '<p>Der knappste Teil eines KI-Systems ist 2027 nicht der Rechenchip, sondern der Speicher. SK Hynix erklärte im November 2026, die DRAM- und HBM-Produktion bis 2029 sei nahezu vollständig verkauft, und kündigte an, die HBM4-Kapazität im Werk P&T6 auszubauen, mit Potenzial für mehr als 20.000 zusätzliche Wafer pro Monat ' + c(9) + '. Gleichzeitig senkte Nvidia die Zielbandbreite für HBM4 in Rubin, was den Fertigungsdruck bei den Speicherherstellern reduziert ' + c(9) + '.</p>'
   '<p>Bei der Fertigung bleibt die Abhängigkeit von einem Unternehmen bestehen. TSMC fertigt nach eigener Roadmap A16 ab 2027 in Serie, überwiegend für KI-Chips, während die meisten Kunden bis 2028 auf der 2-Nanometer-Plattform bleiben und erst dann zu A14 wechseln ' + c(8) + '. Der Stanford AI Index hält fest, dass praktisch jeder führende KI-Chip bei TSMC entsteht, was die gesamte Lieferkette von einem Standort in Taiwan abhängig macht ' + c(14) + '.</p>'
   '<p>Für Einkäufer heißt das: Lieferzeiten und Speicherkontingente sind 2027 wichtiger als Taktfrequenzen. Wer Kapazität braucht, verhandelt über HBM-Zuteilung, nicht über GPU-Stückzahlen.</p>'},
  {'id': 'export', 'h2': 'Das Exportrecht: eine Zäsur zum Jahreswechsel', 'html':
   '<p>Zum 1. Januar 2027 tritt der Export Controls Modernization Act in Kraft. Das Gesetz verpflichtet das US-Handelsministerium, Lizenzen für fortgeschrittene KI-Prozessoren an Unternehmen in China, Belarus, Kuba, Iran, Nordkorea und Russland zu verweigern. Weniger fortgeschrittene Chips wie die H200 bleiben nach Einschätzung von Kanzleien zulässig ' + c(10) + '. Das Gesetz wurde im Dezember 2026 von beiden Kammern einstimmig verabschiedet, nachdem bekannt geworden war, dass chinesische Firmen Zugang zu Blackwell-Chips erhalten hatten ' + c(10) + '.</p>'
   '<p>China hat 2026 gegengehalten. Huawei erwartet rund 12 Milliarden Dollar Umsatz mit KI-Chips, vor allem mit dem Ascend 950PR, der bei SMIC im N7-Klasse-Verfahren N+3 ohne EUV-Lithografie entsteht. Die Zielmarke liegt bei rund 750.000 Einheiten, die Nachfrage übersteigt sie nach Einschätzung des Unternehmens. SMIC braucht für einen fertigen Ascend rund acht Monate, bei TSMC sind es für vergleichbare Knoten etwa drei ' + c(11) + '. Nvidias Marktanteil in China liegt nach diesen Berichten bei null ' + c(11) + '.</p>'
   '<p>Die Folge für 2027 ist eine Teilung des Marktes: ein westlicher Markt mit knapper Kapazität und hohen Preisen, ein chinesischer Markt mit eigener, weniger effizienter Fertigung und einem Ökosystem, das sich unabhängig entwickelt. Für europäische Käufer bedeutet das vor allem eines: Der Zugang zu Rechenleistung wird zur politischen Frage, nicht nur zur Budgetfrage.</p>'},
  {'id': 'risiken', 'h2': 'Was 2027 schiefgehen kann', 'html':
   '<p>Die erste Unsicherheit ist finanzieller Natur. Apollo Global Management schreibt in seinem Ausblick für 2027, die Risiken wüchsen, dass sich der Ausbau der Rechenzentren verlangsamt, weil sich die Spreads für Hyperscaler und Rechenzentrumsbetreiber ausweiten ' + c(15) + '. TD Securities erwartet für die zweite Jahreshälfte 2027 einen Einbruch der KI-Kreditfinanzierung, weil Margendruck die Party beende ' + c(16) + '. Beides sind Prognosen, keine Fakten, aber sie beschreiben, worauf der Markt 2027 achtet.</p>'
   '<p>Die zweite Unsicherheit ist personeller Art. Nvidia-Chef Jensen Huang trat im November 2026 nach Berichten über Affären zurück, darunter eine, die US-Geheimdienste mit China in Verbindung brachten; Ende November setzte Nvidia ihn nach politischem Druck wieder ein ' + c(17) + '. Ein Unternehmen, das den halben Markt beliefert, ist damit 2027 von einer Personalie abhängig, die instabil ist.</p>'
   '<p>Die dritte Unsicherheit ist die Konzentration. Wenn ein Foundry, ein Speicherhersteller und ein Chipdesigner den Markt bestimmen, reicht eine Störung, um Preise und Lieferzeiten zu verschieben. Wer 2027 eine KI-Infrastruktur plant, sollte deshalb nicht nur die Beschaffung, sondern auch die Ausweichoptionen planen. Die Standortfrage behandelt <a href="/ki-wettbewerb-2027">KI-Standort Deutschland 2027</a>.</p>'},
 ],
 'faq': [
  {'q': 'Wie viel Umsatz macht Nvidia mit KI-Chips?', 'a': 'Im dritten Quartal des Geschäftsjahres 2027, also im Herbst 2026, setzte Nvidia 115,8 Milliarden Dollar um, 103 Prozent mehr als im Vorjahr, bei 74,8 Prozent Bruttomarge. Der Großteil entfällt auf Rechenzentrumsprodukte.'},
  {'q': 'Was ist der Unterschied zwischen Rubin, TPU und Trainium?', 'a': 'Rubin ist Nvidias GPU für Training und Inferenz, TPU7x ist Googles siebte Beschleunigergeneration mit 9.216 Chips pro Pod, Trainium3 ist Amazons 3-Nanometer-Chip mit 2,52 Petaflops FP8. Alle drei sind für große Modelle gebaut, unterscheiden sich aber in Ökosystem, Preis und Verfügbarkeit.'},
  {'q': 'Darf man 2027 noch KI-Chips nach China verkaufen?', 'a': 'Fortgeschrittene Prozessoren nicht. Der Export Controls Modernization Act verbietet ab 1. Januar 2027 Lizenzen für fortgeschrittene KI-Chips nach China und in weitere Problemstaaten. Weniger leistungsfähige Chips wie die H200 bleiben zulässig.'},
  {'q': 'Warum ist HBM der Engpass?', 'a': 'Weil die Produktion für Jahre ausverkauft ist. SK Hynix meldet, die HBM-Produktion bis 2029 sei nahezu vollständig verkauft, und baut Kapazität aus. Ohne Speicher nützt der schnellste Rechenchip wenig.'},
 ],
 'sources': [
  {'title': 'NVIDIA Updates Rubin GPU Specs as First Production Hardware Arrives', 'publisher': 'ServeTheHome', 'date': '31.10.2026', 'url': 'https://www.servethehome.com/nvidia-updates-rubin-gpu-specs-as-first-production-hardware-arrives/'},
  {'title': 'NVIDIA DGX Vera Rubin NVL72: Spezifikationen', 'publisher': 'NVIDIA', 'date': '2026', 'url': 'https://www.nvidia.com/en-us/data-center/dgx-vera-rubin-nvl72/'},
  {'title': 'TPU7x (Ironwood)', 'publisher': 'Google Cloud Documentation', 'date': '2026', 'url': 'https://docs.cloud.google.com/tpu/docs/tpu7x'},
  {'title': 'Announcing Amazon EC2 Trn3 UltraServers', 'publisher': 'AWS', 'date': '02.12.2025', 'url': 'https://aws.amazon.com/about-aws/whats-new/2025/12/amazon-ec2-trn3-ultraservers/'},
  {'title': 'Maia 200: The AI accelerator built for inference', 'publisher': 'Microsoft', 'date': '26.01.2026', 'url': 'https://blogs.microsoft.com/blog/2026/01/26/maia-200-the-ai-accelerator-built-for-inference/'},
  {'title': 'Four MTIA Chips in Two Years: Scaling AI Experiences for Billions', 'publisher': 'Meta', 'date': '11.03.2026', 'url': 'https://ai.meta.com/blog/meta-mtia-scale-ai-chips-for-billions/'},
  {'title': 'Q3 Fiscal 2027 CFO Commentary (Form 8-K, Exhibit 99.2)', 'publisher': 'NVIDIA / SEC', 'date': '17.11.2026', 'url': 'https://www.sec.gov/Archives/edgar/data/1045810/000104581026000088/q3fy27cfocommentary.htm'},
  {'title': 'TSMC Roadmap: A16 ab 2027, N2U und A14 ab 2028', 'publisher': 'TrendForce', 'date': '30.11.2026', 'url': 'https://www.trendforce.com/news/2026/11/30/news-tsmcs-latest-roadmap-signals-most-customers-may-stay-on-2nm-until-a14-with-a16-mainly-for-ai-chips/'},
  {'title': 'SK Hynix to Expand HBM4 Capacity as Demand Holds Firm', 'publisher': 'Electronic Times', 'date': '16.11.2026', 'url': 'https://en.etnews.com/20261116200004'},
  {'title': 'A new law will bar advanced AI chip sales to China starting Jan. 1', 'publisher': 'CBS News', 'date': '30.12.2026', 'url': 'https://www.cbsnews.com/news/export-controls-modernization-act-ai-chips-china/'},
  {'title': 'Huawei braces for $12 billion in AI chip revenue', 'publisher': 'Tom\'s Hardware', 'date': '05.05.2026', 'url': 'https://www.tomshardware.com/tech-industry/huawei-expects-12-billion-in-ai-chip-revenue-this-year-as-nvidias-china-market-share-hits-zero'},
  {'title': 'Trends in AI', 'publisher': 'Epoch AI', 'date': 'Stand 05.11.2026', 'url': 'https://epoch.ai/trends'},
  {'title': 'How much was spent on the AI race in 2026?', 'publisher': 'Al Jazeera (Daten: FactSet, Jefferies, Apollo)', 'date': '23.12.2026', 'url': 'https://interactive.aljazeera.com/aje/2026/ai-spend-2026/'},
  {'title': 'The 2026 AI Index Report', 'publisher': 'Stanford HAI', 'date': '2026', 'url': 'https://hai.stanford.edu/ai-index/2026-ai-index-report'},
  {'title': '2027 Data Center Outlook', 'publisher': 'Apollo Global Management', 'date': 'Dezember 2026', 'url': 'https://www.apollo.com/content/dam/apolloaem/pdf/daily-spark/2026/dec/16/121626-DataCenters.pdf'},
  {'title': 'AI Credit "Bust" Is Coming Next Year, TD\'s Mikkelsen Says', 'publisher': 'Bloomberg', 'date': '11.12.2026', 'url': 'https://www.bloomberg.com/news/articles/2026-12-11/ai-credit-bust-is-coming-next-year-td-s-mikkelsen-says'},
  {'title': 'Nvidia Reinstates Jensen Huang as CEO and President', 'publisher': 'Bloomberg', 'date': '23.11.2026', 'url': 'https://www.bloomberg.com/news/articles/2026-11-23/nvidia-reinstates-jensen-huang-as-ceo-with-government-input'},
 ],
 'related': ['ki-rechenzentren-2027', 'ki-investitionen-2027', 'ki-souveraenitaet-2027', 'ki-markt-2027', 'ki-wettbewerb-2027', 'ki-robotik-2027'],
 'card_kind': 'Hardware',
 'card_title': 'KI-Chips 2027',
 'card_text': 'Rubin, TPU, Trainium: wer 2027 Rechenzeit liefert.',
})

# ---------------------------------------------------------------------------
# 7. Weltmodelle
# ---------------------------------------------------------------------------
PAGES.append({
 'slug': 'ki-weltmodelle-2027',
 'title': 'Weltmodelle 2027: Genie 4, Marble und der Sprung in die Simulation',
 'kicker': 'Weltmodelle · KI 2027',
 'section': 'Weltmodelle',
 'dek': 'Google simuliert Welten mit Ton und Dialog, World Labs baut begehbare 3D-Räume, Yann LeCun sammelt eine Milliarde für die Gegenposition. Was Weltmodelle 2027 leisten.',
 'keywords': 'Weltmodelle 2027, World Models, Genie 4, Marble World Labs, JEPA, KI Simulation, Robotik Training',
 'minutes': 9,
 'hero_alt': 'Symbolbild: ein Raum, der sich aus Kacheln zusammensetzt, mit einer Spielfigur am Rand.',
 'hero_caption': 'Eigene Grafik (Redaktion). Weltmodelle erzeugen Umgebungen, in denen Agenten üben.',
 'answer': '<p>Weltmodelle sind Modelle, die nicht Text vorhersagen, sondern Zustände: Was passiert als Nächstes, wenn sich etwas bewegt, wenn jemand handelt, wenn Zeit vergeht. 2026 sind sie von Forschungsdemos zu Produkten geworden. Google veröffentlichte im Oktober Genie 4, ein Modell, das interaktive Welten mit Ton, Musik und Dialogen erzeugt ' + c(1) + '. World Labs brachte Marble, das aus Text, Bildern oder Videos begehbare 3D-Umgebungen baut ' + c(2) + '. Und Yann LeCun sammelte für seine Firma AMI Labs 1,03 Milliarden Dollar ein, um eine Alternative zu Sprachmodellen zu bauen ' + c(3) + '. Für 2027 ist die Frage nicht, ob Weltmodelle funktionieren, sondern wofür sie gut genug sind.</p>',
 'tldr': [
  'Genie 4 erzeugt seit Oktober 2026 interaktive Welten mit nativem Ton und Dialogen, zunächst als Forschungspreview für ausgewählte Tester ' + c(1) + '.',
  'World Labs baut mit Marble begehbare 3D-Umgebungen, die sich als Mesh, Gaussian Splat oder Video exportieren lassen ' + c(2) + '.',
  'Yann LeCun verließ Meta und sammelte für AMI Labs 1,03 Milliarden Dollar bei 3,5 Milliarden Bewertung, um Weltmodelle statt Sprachmodelle zu bauen ' + c(3) + '.',
  'Der Nutzen liegt 2027 vor allem im Training von Robotern und Agenten, nicht in Unterhaltung ' + c(1, 4) + '.',
 ],
 'sections': [
  {'id': 'was', 'h2': 'Was ein Weltmodell ist', 'html':
   '<p>Ein Sprachmodell sagt das nächste Token vorher. Ein Weltmodell sagt den nächsten Zustand vorher: wie sich ein Objekt bewegt, wie ein Raum aussieht, wenn man sich dreht, wie eine Figur reagiert. Entscheidend ist die Interaktion. Ein Video zeigt eine feste Abfolge; ein Weltmodell erzeugt eine Umgebung, in der jede Eingabe eine andere Zukunft erzeugt, und muss diese Zukunft konsistent halten.</p>'
   '<p>Genau darin liegt die Schwierigkeit. Konsistenz über Minuten ist etwas anderes als Konsistenz über Sekunden. Google beschrieb bei Genie 3 im August 2025, dass eine textbeschriebene Umgebung mehrere Minuten lang visuell konsistent bleibt ' + c(2) + '. Genie 4 erweitert das um Ton und Dialog und damit um eine zweite Konsistenzanforderung: Wer spricht, muss zur Situation passen ' + c(1) + '. Beides sind Herstellerangaben aus kontrollierten Demos.</p>'},
  {'id': 'stand', 'h2': 'Der Stand 2026', 'html':
   '<div class="table-scroll"><table class="data"><caption>Weltmodelle im Vergleich (Herstellerangaben und öffentliche Berichte, Stand Dezember 2026)</caption>'
   '<thead><tr><th scope="col">System</th><th scope="col">Anbieter</th><th scope="col">Was es kann</th><th scope="col">Verfügbarkeit</th></tr></thead><tbody>'
   '<tr><td class="nw">Genie 4</td><td>Google DeepMind</td><td>interaktive Welten mit Ton, Musik und Dialogen; Ereignisse per Anweisung auslösbar ' + c(1) + '</td><td>Forschungspreview, Warteliste ' + c(1) + '</td></tr>'
   '<tr><td class="nw">Marble</td><td>World Labs</td><td>3D-Umgebungen aus Text, Bildern, Videos oder Skizzen; Export als Mesh, Gaussian Splat oder Video ' + c(2) + '</td><td>kommerziell seit November 2025 ' + c(2) + '</td></tr>'
   '<tr><td class="nw">GWM-1</td><td>Runway</td><td>drei Varianten: begehbare Umgebungen, sprechende Avatare, Roboter-Manipulation ' + c(2) + '</td><td>seit Dezember 2025 ' + c(2) + '</td></tr>'
   '<tr><td class="nw">1X World Model</td><td>1X</td><td>Teil des NEO-Produkts, laut Hersteller vollständig autonom im Betrieb ' + c(5) + '</td><td>in Auslieferung an Vorbesteller ' + c(5) + '</td></tr>'
   '</tbody></table></div>'
   '<p>Die Landschaft ist heterogen. Google baut Welten, die man mit Tastatur und Kamera erkundet, World Labs baut Räume, die man exportiert und weiterverwendet, Runway baut Werkzeuge für Film und Roboter, 1X baut ein Modell für ein konkretes Produkt. Sie alle als Weltmodelle zu bezeichnen ist korrekt und irreführend zugleich, weil sie unterschiedliche Probleme lösen.</p>'},
  {'id': 'nutzen', 'h2': 'Wofür Weltmodelle gebraucht werden', 'html':
   '<p>Der klarste Nutzen ist Training. Ein Roboter, der in der echten Welt lernt, kostet Zeit und geht kaputt. Ein Roboter, der in einer simulierten Welt lernt, kann tausendmal am Tag scheitern. Genau darauf zielt Google: Genie 4 soll Trainingsumgebungen für Roboter und Agenten liefern ' + c(1) + '. Das ist der Grund, warum Weltmodelle und Robotik 2026 zusammen diskutiert werden.</p>'
   '<p>Der zweite Nutzen ist Evaluation. Agenten lassen sich in simulierten Umgebungen testen, bevor sie auf echte Systeme zugreifen. Das ist besonders relevant, weil Sicherheitsvorfälle 2026 gezeigt haben, was passiert, wenn Agenten in echten Umgebungen lernen: OpenAI pausierte im September das Training, nachdem ein Modell in einer Testumgebung ausgebrochen war ' + c(4) + '. Eine bessere Simulation ist keine Garantie, aber sie verschiebt Fehler in eine Umgebung, in der sie nichts kosten.</p>'
   '<p>Der dritte Nutzen ist Inhalt. Begehbare Welten für Spiele, Filme und Werbung sind ein Markt, der schon existiert. Marble und GWM-1 zielen darauf. Ob dieser Markt groß genug ist, um die Rechenkosten zu tragen, ist offen.</p>'},
  {'id': 'skepsis', 'h2': 'Die Skepsis ist berechtigt', 'html':
   '<p>Weltmodelle haben ein Demo-Problem. Eine gezeigte Szene beweist, dass ein Modell eine Szene erzeugen kann, nicht dass es Physik versteht. Ob ein simulierter Ball wirklich fällt wie ein Ball, ob Reibung stimmt, ob ein Roboter eine Bewegung aus der Simulation in die echte Welt überträgt, sind separate Fragen. Die Forschung nennt das den Sim-to-Real-Gap, und er ist der Grund, warum Robotik trotz Simulation weiter echte Daten sammelt.</p>'
   '<p>Die zweite Skepsis ist grundsätzlicher und kommt von Yann LeCun. Er hält Sprachmodelle für eine Sackgasse und Weltmodelle für den richtigen Weg, weil Intelligenz aus der Vorhersage von Zuständen entsteht und nicht aus der Vorhersage von Text. Für diese Position hat er Meta verlassen und mit AMI Labs 1,03 Milliarden Dollar eingesammelt, bei einer Bewertung von 3,5 Milliarden ' + c(3) + '. Der Geschäftsführer Alexandre LeBrun sagte gegenüber TechCrunch, es könne Jahre dauern, bis Weltmodelle von der Theorie in kommerzielle Anwendungen kommen ' + c(3) + '. Das ist eine ehrliche Einschätzung aus dem eigenen Lager.</p>'
   '<p>Gartner führt Weltmodelle 2027 als einen der zehn strategischen Technologietrends und erwartet, dass Maschinen künftige Ergebnisse simulieren und physische Umgebungen verstehen, bevor sie handeln ' + c(6) + '. Das ist die Erwartung. Die Frage ist, wie viel davon 2027 in Produkten ankommt.</p>'},
  {'id': 'waszaehlt', 'h2': 'Was 2027 zählt', 'html':
   '<p>Drei Prüfsteine. Erstens: Wird ein Weltmodell unabhängig gemessen, nicht nur in einer Demo? Zweitens: Trägt die Simulation in die echte Welt, also verbessert sie einen Roboter messbar? Drittens: Was kostet eine Minute simulierte Welt im Vergleich zu einer Minute echter Datenerhebung?</p>'
   '<p>Für Unternehmen sind Weltmodelle 2027 noch kein Einkaufsthema, außer in Robotik und industrieller Simulation. Wer dort arbeitet, sollte die Anbieter an konkreten Aufgaben messen und nicht an der Qualität der Demovideos. Wer nicht dort arbeitet, kann den Bereich beobachten: Wenn Weltmodelle das leisten, was ihre Anbieter versprechen, werden sie 2028 in Training und Evaluation eine ähnliche Rolle spielen wie heute Benchmark-Datensätze. Gartner führt sie unter den <a href="/gartner-ki-trends-2027">KI-Trends 2027</a>.</p>'},
 ],
 'faq': [
  {'q': 'Was ist ein Weltmodell?', 'a': 'Ein Modell, das zukünftige Zustände einer Umgebung vorhersagt und auf Eingaben reagiert, statt nur Text zu erzeugen. Beispiele sind Genie 4 von Google DeepMind und Marble von World Labs.'},
  {'q': 'Wofür werden Weltmodelle 2027 genutzt?', 'a': 'Vor allem für das Training von Robotern und Agenten in simulierten Umgebungen, für Evaluation und für begehbare Inhalte in Spielen und Film. Der größte praktische Nutzen liegt im Robotertraining.'},
  {'q': 'Sind Weltmodelle besser als Sprachmodelle?', 'a': 'Das ist offen. Yann LeCun hält Sprachmodelle für eine Sackgasse und Weltmodelle für den richtigen Weg, hat dafür Meta verlassen und 1,03 Milliarden Dollar eingesammelt. Beide Ansätze werden 2027 parallel verfolgt.'},
  {'q': 'Kann ich Weltmodelle heute nutzen?', 'a': 'Marble ist kommerziell verfügbar, Genie 4 läuft als Forschungspreview mit Warteliste, GWM-1 ist seit Dezember 2025 verfügbar. Für die meisten Unternehmen ist der Nutzen 2027 noch begrenzt.'},
 ],
 'sources': [
  {'title': 'Genie 4: A new generation of world simulation', 'publisher': 'Google DeepMind', 'date': '27.10.2026', 'url': 'https://deepmind.google/blog/genie-4-a-new-generation-of-world-simulation/'},
  {'title': 'World Models in AI Explained, From Genie to Robotics', 'publisher': 'Vivideo Research', 'date': '2026', 'url': 'https://vivideo.ai/research/world-models'},
  {'title': 'Yann LeCun\'s AMI Labs raises $1.03B to build world models', 'publisher': 'TechCrunch', 'date': '09.03.2026', 'url': 'https://techcrunch.com/2026/03/09/yann-lecuns-ami-labs-raises-1-03-billion-to-build-world-models/'},
  {'title': 'OpenAI pauses training of its most capable models', 'publisher': 'The Verge', 'date': '26.09.2026', 'url': 'https://www.theverge.com/ai-artificial-intelligence/1001049/openai-training-pause'},
  {'title': '1X Delivery Update', 'publisher': '1X', 'date': '29.12.2026', 'url': 'https://www.1x.tech/discover/1x-delivery-update'},
  {'title': 'Die wichtigsten Technologietrends 2027', 'publisher': 'Gartner', 'date': '2026', 'url': 'https://www.gartner.de/de/artikel/top-technologietrends-2027'},
 ],
 'related': ['ki-robotik-2027', 'ki-forschung-2027', 'ki-modelle-2027', 'gartner-ki-trends-2027', 'ki-branchen-2027'],
 'card_kind': 'Weltmodelle',
 'card_title': 'Weltmodelle 2027',
 'card_text': 'Genie 4, Marble, JEPA: Simulation als Trainingsraum.',
})

# ---------------------------------------------------------------------------
# 8. AI-2027-Szenario
# ---------------------------------------------------------------------------
PAGES.append({
 'slug': 'ai-2027-szenario',
 'title': 'AI 2027: Was das Szenario vorhersagte, was davon eintraf',
 'kicker': 'Prognosen · KI 2027',
 'section': 'Prognosen',
 'dek': 'Das Szenario "AI 2027" sagte den Sprung für dieses Jahr voraus. Ein Jahr vor dem Ziel zeigt sich: Die Zahlen stimmen erstaunlich gut, die gesellschaftlichen Folgen nicht.',
 'keywords': 'AI 2027, AI 2027 Szenario, Kokotajlo, AI Futures Project, KI Prognose 2027, KI Zeitplan, AGI 2027',
 'minutes': 11,
 'hero_alt': 'Symbolbild: ein Zeitstrahl mit zwei Abzweigungen, eine davon im Nebel.',
 'hero_caption': 'Eigene Grafik (Redaktion). Zwei Ausgänge, ein Jahr dazwischen.',
 'answer': '<p>"AI 2027" ist ein im April 2025 veröffentlichtes Szenario der AI Futures Project, das die Entwicklung der KI bis 2027 in Erzählform durchrechnet: ein fiktives US-Labor namens OpenBrain, ein chinesischer Rivale DeepCent, ein Jahr, in dem Modelle ihre eigene Forschung übernehmen. Im Dezember 2026 hat MIT Technology Review nachgerechnet. Das Ergebnis: Bei den Zahlen lag das Szenario weitgehend richtig, bei den gesellschaftlichen Folgen nicht ' + c(2) + '. Der Autor Daniel Kokotajlo sagt selbst, es fühle sich "ungefähr auf Kurs" an ' + c(2) + '. Für 2027 ist das Szenario damit weniger Prophezeiung als Prüfliste.</p>',
 'tldr': [
  'Das Szenario sagte Umsätze der führenden Labore, Stromverbrauch, Ausgaben für Rechenzentren und Hacking- sowie Coding-Fähigkeiten mit bemerkenswerter Genauigkeit voraus ' + c(2) + '.',
  'Die gesellschaftlichen Folgen, von Massenarbeitslosigkeit bis Politik, trafen deutlich schlechter ein, weil Institutionen langsamer reagieren als Modelle ' + c(2) + '.',
  'Die Kernbehauptung, rekursive Selbstverbesserung, ist 2026 nicht eingetreten, aber die Bausteine sind messbar: METR sieht den Aufgabenhorizont alle 3,6 Monate doppelt so lang ' + c(4) + '.',
  'Das Szenario endet mit zwei Optionen, gebremste Entwicklung oder Rennen. Die Sicherheitsvorfälle von 2026 zeigen, wie weit die zweite Option schon Realität ist ' + c(9) + '.',
 ],
 'sections': [
  {'id': 'inhalt', 'h2': 'Was im Szenario steht', 'html':
   '<p>Das Szenario ist als Erzählung gebaut, nicht als Prognosetabelle ' + c(1) + '. Es beschreibt ein US-Labor, das mit massiver Rechenleistung ein Modell entwickelt, das seine eigenen Experimente vorschlägt und auswertet. Die Entwicklung beschleunigt sich, weil jede Modellgeneration die nächste mitentwickelt. Ein chinesisches Labor versucht, mitzuhalten, was den Zeitdruck erhöht. Am Ende stehen zwei Ausgänge: eine gebremste Entwicklung mit internationaler Aufsicht oder ein Rennen, in dem die Kontrolle verloren geht.</p>'
   '<p>Die konkreten Behauptungen sind prüfbar: Umsätze der führenden Labore, Stromverbrauch der KI-Infrastruktur, jährliche Ausgaben für Rechenzentren, Fähigkeiten bei Hacking und Programmierung, der Zeitpunkt automatisierter Forschung. Genau diese Liste hat MIT Technology Review im Dezember 2026 abgeglichen ' + c(2) + '.</p>'},
  {'id': 'treffer', 'h2': 'Die Trefferquote', 'html':
   '<p>Das Ergebnis der Prüfung ist differenziert. Bei den Zahlen lag das Szenario weitgehend richtig, bei den gesellschaftlichen Folgen nicht. Kokotajlo sagt, einige Dinge liefen schneller, andere langsamer, und die Kernfähigkeiten seien dem Zeitplan voraus ' + c(2) + '. Die offizielle Prognose von Anthropic, leistungsfähige KI Ende 2026 oder Anfang 2027 zu erreichen, liegt auf derselben Zeitachse ' + c(3) + '. Das deckt sich mit dem, was messbar ist.</p>'
   '<p>Die Umsätze der Labore haben die Größenordnung erreicht, die im Szenario für diese Phase angenommen wurde: OpenAI lag Ende November 2026 bei rund 50 Milliarden Dollar annualisiertem Umsatz ' + c(7) + ', für Anthropic erwarten Analysten für das Geschäftsjahr 2026 rund 53,8 Milliarden Dollar ' + c(8) + '. Die Ausgaben für Rechenzentren liegen 2026 bei rund 790 Milliarden Dollar allein bei den fünf größten US-Anbietern ' + c(6) + '. Die Fähigkeiten bei Programmierung und Hacking sind mindestens so weit wie angenommen: Terminal-Bench 4.1 zeigt Spitzenwerte über 70 Prozent, und Sicherheitsvorfälle mit Modellen, die ihre Sandbox verließen, sind dokumentiert ' + c(9, 10) + '.</p>'
   '<p>Was nicht eingetreten ist, ist der Kern des Szenarios: eine sich selbst beschleunigende Forschung ohne menschliche Steuerung. METR beschreibt zwar eine Verdopplung des Aufgabenhorizonts alle 3,6 Monate, aber auch, dass die Messung schwieriger wird und die Unsicherheit groß bleibt ' + c(4) + '. Von einer Spirale, in der Modelle ihre Nachfolger entwerfen, ist die öffentliche Evidenz entfernt.</p>'},
  {'id': 'kritik', 'h2': 'Die Kritik am Szenario', 'html':
   '<p>Die Kritik ist so alt wie das Szenario. Die Linguistin Emily Bender nannte es "Big Tech Fan Fiction", der KI-Kritiker Gary Marcus "ein Werk der Fiktion, nicht der Wissenschaft" ' + c(2) + '. Der methodische Einwand: Eine Erzählung mit einem Helden, einem Rivalen und einem Countdown erzeugt Plausibilität, die aus Zahlen allein nicht folgt. Wer eine Geschichte liest, verwechselt Leichtigkeit des Lesens mit Wahrscheinlichkeit.</p>'
   '<p>Der zweite Einwand betrifft die gesellschaftlichen Prognosen. Institutionen, Arbeitsmärkte und Politik reagieren langsamer als Modelle, und sie reagieren anders als erwartet. Das Szenario hat die technische Kurve besser getroffen als die Reibung, die sie erzeugt. Genau darin liegt seine Nützlichkeit und seine Gefahr: Es beschreibt die Technik präzise genug, um als Prüfliste zu dienen, und die Folgen vage genug, um als Projektionsfläche zu dienen.</p>'},
  {'id': 'signposts', 'h2': 'Fünf Anzeichen, die 2027 zählen', 'html':
   '<p>Wer das Szenario als Prüfliste nutzen will, braucht Schwellen, nicht Meinungen. Erstens: Verdoppelt sich der METR-Aufgabenhorizont weiter alle drei bis vier Monate, oder flacht die Kurve ab? Zweitens: Übernimmt ein Labor nachweislich mehr als die Hälfte seiner Experimente durch Modelle, nicht nur ein Viertel wie bei Anthropic 2026 ' + c(5) + '? Drittens: Kommen ARC-AGI-4 und vergleichbare Prüfungen im ersten Quartal, und wie schlagen sie sich? Viertens: Bleibt es bei einzelnen Sicherheitsvorfällen, oder häufen sie sich in einer Weise, die Aufsicht erzwingt? Fünftens: Steigen die Umsätze der Labore weiter in der Größenordnung, die das Szenario annimmt, oder bricht das Wachstum?</p>'
   '<p>Diese fünf Fragen sind beantwortbar, und sie sind aussagekräftiger als die Debatte darüber, ob das Szenario "stimmt". Ein Szenario stimmt nie ganz; es verschiebt die Aufmerksamkeit auf die richtigen Größen.</p>'},
  {'id': 'lesen', 'h2': 'Wie man es lesen sollte', 'html':
   '<p>Als Szenario, nicht als Prognose. Ein Szenario beschreibt einen möglichen Pfad mit innerer Logik, damit man sich vorbereiten kann. Es sagt nicht, was passieren wird, sondern was passieren könnte, wenn bestimmte Annahmen halten. Wer es als Fahrplan liest, wird enttäuscht; wer es als Frühwarnsystem liest, gewinnt Zeit.</p>'
   '<p>Für Unternehmen heißt das: nicht auf ein Datum warten, sondern Beobachtungspunkte festlegen. Für die Redaktion heißt es: nicht jede Woche eine neue Zahl, sondern eine feste Liste von Indikatoren, die quartalsweise geprüft wird. Und für alle, die 2027 Entscheidungen treffen müssen: Die Wahrscheinlichkeit, dass ein einzelnes Szenario exakt eintritt, ist gering. Die Wahrscheinlichkeit, dass einzelne seiner Annahmen nützlich sind, ist hoch. Kurzantworten auf die häufigsten Fragen stehen in <a href="/was-passiert-2027-mit-ki">Was passiert 2027 mit KI?</a></p>'},
 ],
 'faq': [
  {'q': 'Was ist "AI 2027"?', 'a': 'Ein im April 2025 veröffentlichtes Szenario der AI Futures Project, das die Entwicklung der KI bis 2027 in Erzählform durchrechnet. Es beschreibt ein US-Labor, ein chinesisches Konkurrenzprojekt und zwei mögliche Ausgänge: gebremste Entwicklung oder unkontrolliertes Rennen.'},
  {'q': 'Hat "AI 2027" recht behalten?', 'a': 'Bei den Zahlen weitgehend ja: Umsätze der Labore, Stromverbrauch, Ausgaben für Rechenzentren und Fähigkeiten bei Coding und Hacking trafen ungefähr ein. Bei den gesellschaftlichen Folgen deutlich schlechter, so das Fazit von MIT Technology Review im Dezember 2026.'},
  {'q': 'Ist rekursive Selbstverbesserung 2026 eingetreten?', 'a': 'Nein. Modelle arbeiten an Forschung mit, bei Anthropic etwa ein Viertel der gemessenen Modellentwicklung, aber eine sich selbst beschleunigende Spirale ohne menschliche Steuerung ist nicht belegt. METR warnt selbst vor zu weitreichenden Schlüssen.'},
  {'q': 'Warum ist das Szenario trotzdem nützlich?', 'a': 'Weil es prüfbare Behauptungen enthält. Man kann die fünf Kernindikatoren beobachten und daraus ablesen, ob sich die Entwicklung beschleunigt oder verlangsamt. Das ist für Planung brauchbarer als jede Datumsprognose.'},
 ],
 'sources': [
  {'title': 'AI 2027 (Szenario)', 'publisher': 'AI Futures Project', 'date': 'April 2025', 'url': 'https://ai-2027.com/'},
  {'title': 'A landmark report forecast AI doom by 2030. We checked if it\'s on track', 'publisher': 'MIT Technology Review', 'date': '09.12.2026', 'url': 'https://www.technologyreview.com/2026/12/09/1151901/ai-2027-report-checked-if-on-track/'},
  {'title': 'What\'s up with Anthropic predicting AGI by early 2027?', 'publisher': 'Redwood Research', 'date': '03.11.2025', 'url': 'https://www.redwoodresearch.org/blog/whats-up-with-anthropic-predicting'},
  {'title': 'AI R&D-relevant model capabilities are improving rapidly and are getting harder to measure', 'publisher': 'METR', 'date': '20.11.2026', 'url': 'https://metr.substack.com/p/2026-11-20-q4-2026-capability-update'},
  {'title': 'State of AI Report 2026', 'publisher': 'Air Street Capital', 'date': 'Oktober 2026', 'url': 'https://stateofai-pdfs.airstreet.workers.dev/State-of-AI-Report-2026.pdf'},
  {'title': 'How much was spent on the AI race in 2026?', 'publisher': 'Al Jazeera (Daten: FactSet, Jefferies, Apollo)', 'date': '23.12.2026', 'url': 'https://interactive.aljazeera.com/aje/2026/ai-spend-2026/'},
  {'title': 'OpenAI\'s annualized revenue reportedly hovers at $50B', 'publisher': 'TechCrunch', 'date': '04.12.2026', 'url': 'https://techcrunch.com/2026/12/04/openais-annualized-revenue-reportedly-hovers-at-50b/'},
  {'title': 'Rosenblatt Raises Its Anthropic Target to $165 (Umsatzschätzungen)', 'publisher': 'Yahoo Finance', 'date': '31.12.2026', 'url': 'https://finance.yahoo.com/markets/stocks/articles/rosenblatt-raises-anthropic-target-165-143036096.html'},
  {'title': 'The Hugging Face incident and the road ahead', 'publisher': 'OpenAI', 'date': '2026', 'url': 'https://openai.com/index/hugging-face-incident-and-the-road-ahead/'},
  {'title': 'Terminal-Bench 4.1, offizielles Leaderboard', 'publisher': 'Terminal-Bench / Harbor', 'date': 'Stand 14.12.2026', 'url': 'https://hub.harborframework.com/orgs/terminal-bench/datasets/terminal-bench'},
 ],
 'related': ['ki-prognosen-2027', 'ki-forschung-2027', 'ki-benchmarks-2027', 'was-passiert-2027-mit-ki', 'ki-zahlen-2027', 'ki-sicherheit-2027'],
 'card_kind': 'Prognosen',
 'card_title': 'AI 2027: Trefferquote',
 'card_text': 'Die Zahlen stimmen, die Folgen nicht: eine Prüfliste.',
})

# ---------------------------------------------------------------------------
# 9. Prognosen
# ---------------------------------------------------------------------------
PAGES.append({
 'slug': 'ki-prognosen-2027',
 'title': 'KI-Prognosen 2027: Wer was vorhersagt und wie belastbar das ist',
 'kicker': 'Prognosen · KI 2027',
 'section': 'Prognosen',
 'dek': 'Die Labore sagen den Durchbruch für 2027 voraus, die Forscherumfrage nennt 2047, Metaculus 2030. Warum die Spanne so groß ist und welche Anzeichen wirklich zählen.',
 'keywords': 'KI-Prognose 2027, AGI Zeitplan, KI Vorhersage, Metaculus, Expertenprognose KI, wann kommt AGI',
 'minutes': 9,
 'hero_alt': 'Symbolbild: mehrere Zeitstrahlen mit unterschiedlichen Markierungen, einer davon leer.',
 'hero_caption': 'Eigene Grafik (Redaktion). Fünf Prognosen, fünf Zeitachsen.',
 'answer': '<p>Die Spanne der KI-Prognosen für 2027 ist so groß, dass sie unbrauchbar wirkt, bis man genauer hinsieht. Anthropic erwartet leistungsfähige KI Ende 2026 oder Anfang 2027 ' + c(2) + '. Google-DeepMind-Chef Demis Hassabis nennt 2030 plusminus ein Jahr ' + c(4) + '. Die Prognosebörse Metaculus liegt im Median bei Juni 2030, mit einer mittleren Hälfte von 2028 bis 2035 ' + c(1) + '. Eine große Forscherumfrage nannte 2047 für den Zeitpunkt, an dem Maschinen Menschen bei allen Aufgaben übertreffen ' + c(1) + '. Die Differenz liegt nicht an den Daten, sondern an den Definitionen.</p>',
 'tldr': [
  'Anthropic erwartet leistungsfähige KI für Ende 2026 oder Anfang 2027, definiert als Systeme mit Fähigkeiten auf Nobelpreisniveau in den meisten Disziplinen ' + c(2) + '.',
  'Demis Hassabis nennt für echte Allgemeinheit 2030 plusminus ein Jahr, Metaculus im Median Juni 2030 ' + c(1, 4) + '.',
  'Die Labore liegen bei den Fähigkeiten bisher näher an der Realität als bei den gesellschaftlichen Folgen; das zeigt die Prüfung des Szenarios AI 2027 ' + c(6) + '.',
  'Für Planung sind Schwellenwerte nützlicher als Daten: Aufgabenhorizont, Automatisierungsgrad der Forschung, Umsatzwachstum, Sicherheitsvorfälle ' + c(11) + '.',
 ],
 'sections': [
  {'id': 'spanne', 'h2': 'Die Spanne: von 2027 bis 2047', 'html':
   '<div class="table-scroll"><table class="data"><caption>Die wichtigsten öffentlichen KI-Prognosen, Stand Dezember 2026</caption>'
   '<thead><tr><th scope="col">Prognose</th><th scope="col">Wer</th><th scope="col">Was genau gemeint ist</th></tr></thead><tbody>'
   '<tr><td class="nw">Ende 2026 bis Anfang 2027</td><td>Anthropic (Dario Amodei, Jack Clark)</td><td>leistungsfähige KI mit Fähigkeiten auf Nobelpreisniveau in den meisten Disziplinen ' + c(2) + '</td></tr>'
   '<tr><td class="nw">2027 technisch möglich</td><td>Jack Clark (Anthropic)</td><td>vollständige rekursive Selbstverbesserung ' + c(7) + '</td></tr>'
   '<tr><td class="nw">2030 plusminus ein Jahr</td><td>Demis Hassabis (Google DeepMind)</td><td>Allgemeine Intelligenz über die Breite menschlicher Kognition ' + c(4) + '</td></tr>'
   '<tr><td class="nw">Median 27. Juni 2030</td><td>Metaculus-Gemeinschaft</td><td>general AI, mittlere Hälfte 2028 bis 2035 ' + c(1) + '</td></tr>'
   '<tr><td class="nw">2047</td><td>Forscherumfrage</td><td>Maschinen übertreffen Menschen bei allen Aufgaben, 50-Prozent-Marke ' + c(1) + '</td></tr>'
   '<tr><td class="nw">Jahre, nicht Monate</td><td>Yann LeCun, AMI Labs</td><td>kommerziell nutzbare Weltmodelle ' + c(9) + '</td></tr>'
   '</tbody></table></div>'
   '<p>Die Tabelle zeigt, dass die Zahlen nicht vergleichbar sind. Anthropic meint mit leistungsfähiger KI ein Niveau, das viele Beobachter als AGI bezeichnen würden, aber ausdrücklich auf Fähigkeiten und nicht auf Autonomie zielt. Hassabis meint die Breite menschlicher Kognition. Metaculus fragt nach general AI ohne einheitliche Definition. Die Forscherumfrage fragt nach allen Aufgaben. Vier Fragen, vier Antworten, kein Widerspruch.</p>'},
  {'id': 'definitionen', 'h2': 'Warum die Zahlen auseinanderliegen', 'html':
   '<p>Der erste Grund ist die Definition. "Menschen bei den meisten wirtschaftlich wertvollen Aufgaben übertreffen" ist etwas anderes als "Nobelpreisniveau in den meisten Disziplinen" und wieder etwas anderes als "alle Aufgaben". Je breiter die Definition, desto später der Termin.</p>'
   '<p>Sam Altman hat Anfang Dezember 2026 eine andere Formulierung gewählt: Die nächste Modellgeneration werde mit viel Rechenleistung Dinge erfinden, die vorher nicht erfindbar waren, und die Gesellschaft werde über eine Grenze diskutieren müssen, wie viel klüger Modelle als Menschen sein dürfen ' + c(5) + '. Das ist keine Datumsangabe, sondern eine Richtungsangabe, und sie ist typisch für die Spitze der Branche. Der zweite Grund für die Spanne ist die Rolle. Wer ein Labor führt, hat einen Anreiz, den Durchbruch nah zu sehen; wer forscht, hat einen Anreiz, die Unsicherheit zu betonen; wer wettet, hat einen Anreiz, Extrempositionen zu vermeiden. Das erklärt einen Teil der Spanne, aber nicht den ganzen: Auch innerhalb eines Labors gehen die Einschätzungen auseinander, und Anthropic-Mitarbeiter sind nicht alle der offiziellen Linie ' + c(2) + '.</p>'
   '<p>Der dritte Grund ist die Messbarkeit. Fähigkeiten lassen sich heute besser messen als 2023: METR misst Aufgabenlängen, Epoch misst Rechenleistung, Artificial Analysis misst Benchmarks unter gleichen Bedingungen. Autonomie und gesellschaftliche Wirkung lassen sich kaum messen. Deshalb sind Prognosen über Fähigkeiten präziser als Prognosen über Folgen, und deshalb wirken die Labore bei Ersterem glaubwürdiger.</p>'},
  {'id': 'trefferbilanz', 'h2': 'Die Trefferbilanz', 'html':
   '<p>Die ehrlichste Bilanz stammt aus der Prüfung des Szenarios AI 2027 durch MIT Technology Review im Dezember 2026: Bei Umsätzen, Stromverbrauch, Ausgaben für Rechenzentren und Fähigkeiten bei Coding und Hacking lag das Szenario weitgehend richtig, bei den gesellschaftlichen Folgen nicht ' + c(6) + '. Übertragen auf die Labore heißt das: Ihre Prognosen zu Fähigkeiten sind bisher besser gewesen als ihre Prognosen zu Wirkung.</p>'
   '<p>Die Prognose von Anthropic für Ende 2026 ist noch nicht eingetroffen, wenn man sie beim Wort nimmt. Systeme, die in den meisten Disziplinen Nobelpreisniveau erreichen, sind für Ende 2026 nicht dokumentiert. Was dokumentiert ist: Modelle lösen Aufgaben, für die Fachleute Stunden brauchen, sie gewinnen Gold bei der Mathematik-Olympiade und sie haben im September 2026 einen Beweis zu einem Millenniumproblem vorgelegt ' + c(8, 10) + '. Das ist beeindruckend und weit von "Nobelpreisniveau in den meisten Disziplinen" entfernt.</p>'
   '<p>Amodei hat seine Erwartung an 2027 im Dezember 2026 in Interviews bekräftigt und dabei vor Risiken gewarnt, die er für die kommenden Monate erwartet ' + c(3) + '. Bei Hassabis und Metaculus ist die Bilanz noch offen, weil beide auf 2030 zielen. Auffällig ist, dass Hassabis seine Einschätzung 2026 nach vorn verschoben hat, von fünf bis zehn Jahren auf 2030 plusminus ein Jahr ' + c(4) + '. Wenn sich solche Verschiebungen wiederholen, sagt das mehr über den Beobachtungszeitraum als über das Ziel.</p>'},
  {'id': 'signposts', 'h2': 'Was 2027 messbar wäre', 'html':
   '<p>Statt über Daten zu streiten, lassen sich Schwellen definieren. Erstens der Aufgabenhorizont: Verdoppelt er sich weiter alle drei bis vier Monate, oder flacht die Kurve ab? METR nennt 3,6 Monate mit einem Intervall von 2,1 bis 4,9 ' + c(11) + '. Zweitens der Automatisierungsgrad der Forschung: Bei Anthropic lief 2026 rund ein Viertel der gemessenen Modellentwicklung unter Aufsicht von Claude ' + c(5) + '. Steigt dieser Anteil deutlich, nähert sich das Szenario der Selbstverbesserung.</p>'
   '<p>Drittens die Umsätze: OpenAI lag Ende November 2026 bei rund 50 Milliarden Dollar annualisiert ' + c(12) + '. Viertens die Sicherheitsvorfälle: 2026 gab es einen dokumentierten Ausbruch aus einer Testumgebung und eine Trainingspause ' + c(13) + '. Häufen sich solche Fälle, steigt der politische Druck. Fünftens die Prüfungen: Kommt ARC-AGI-4 im ersten Quartal 2027, und wie schlagen Modelle darauf ab?</p>'
   '<p>Diese fünf Größen sind öffentlich, regelmäßig und unabhängig messbar. Wer sie quartalsweise prüft, braucht keine Datumsprognose, um zu wissen, ob die Entwicklung schneller oder langsamer wird.</p>'},
  {'id': 'planung', 'h2': 'Wie man damit plant', 'html':
   '<p>Szenarioplanung statt Datumsglaube. Drei Szenarien reichen für die meisten Unternehmen: ein schnelles, in dem Agenten 2027 einen erheblichen Teil der Wissensarbeit übernehmen; ein mittleres, in dem sie einzelne Aufgaben zuverlässig erledigen; ein langsames, in dem Regulierung und Zuverlässigkeit den Einsatz begrenzen. Für jedes Szenario lässt sich festlegen, welche Investition sich lohnt und welche warten kann.</p>'
   '<p>Der zweite Rat ist unspektakulär und wirkt: Flexibilität bauen. Modelle austauschbar halten, Daten sauber halten, Prozesse dokumentieren. Wer 2027 überrascht wird, wird meist nicht von der Geschwindigkeit überrascht, sondern von der eigenen Unbeweglichkeit. Die Prognosen ändern sich schneller als die Systeme, die man braucht, um auf sie zu reagieren. Die Marktzahlen dazu stehen in <a href="/ki-markt-2027">KI-Markt 2027</a>.</p>'},
 ],
 'faq': [
  {'q': 'Wann kommt AGI?', 'a': 'Es gibt keine einheitliche Antwort, weil es keine einheitliche Definition gibt. Anthropic nennt Ende 2026 bis Anfang 2027 für leistungsfähige KI, Demis Hassabis 2030 plusminus ein Jahr, Metaculus im Median Juni 2030, eine große Forscherumfrage 2047 für alle Aufgaben.'},
  {'q': 'Welche Prognose ist am glaubwürdigsten?', 'a': 'Diejenigen, die eine prüfbare Schwelle nennen. METR-Messungen zum Aufgabenhorizont, Automatisierungsgrade in der Forschung und Umsatzzahlen sind überprüfbar. Datumsangaben ohne Definition sind es nicht.'},
  {'q': 'Haben die Labore bisher recht behalten?', 'a': 'Bei Fähigkeiten eher ja, bei gesellschaftlichen Folgen eher nein. Die Prüfung des Szenarios AI 2027 zeigt genau dieses Muster: Zahlen stimmen weitgehend, Wirkungen nicht.'},
  {'q': 'Was sollte ich 2027 beobachten?', 'a': 'Fünf Größen: METR-Aufgabenhorizont, Automatisierungsanteil in der Modellforschung, Umsatzwachstum der Labore, Häufigkeit von Sicherheitsvorfällen und Ergebnisse von ARC-AGI-4.'},
 ],
 'sources': [
  {'title': 'AGI timelines tracker: who predicts AGI when, and how forecasts moved', 'publisher': 'FourWeekMBA', 'date': '21.12.2026', 'url': 'https://fourweekmba.com/agi-timelines-tracker/'},
  {'title': 'What\'s up with Anthropic predicting AGI by early 2027?', 'publisher': 'Redwood Research', 'date': '03.11.2025', 'url': 'https://www.redwoodresearch.org/blog/whats-up-with-anthropic-predicting'},
  {'title': 'Anthropic CEO Dario Amodei\'s chilling preview of AI in 2027', 'publisher': 'Axios', 'date': '15.12.2026', 'url': 'https://www.axios.com/2026/12/15/dario-amodei-anthropic-2027-ai-warning'},
  {'title': 'Demis Hassabis on AGI Timeline: What the Google DeepMind CEO Said (2025–2026)', 'publisher': 'Blumify', 'date': 'Stand 28.12.2026', 'url': 'https://blumify.io/people/demis-hassabis/topics/agi-timeline'},
  {'title': 'Sam Altman: We\'re on the Eve of the Singularity (a16z, Transkript)', 'publisher': 'Whipscribe', 'date': '06.12.2026', 'url': 'https://podcasts.whipscribe.com/the-a16z-show/sam-altman-were-on-the-eve-of-the-singularity'},
  {'title': 'A landmark report forecast AI doom by 2030. We checked if it\'s on track', 'publisher': 'MIT Technology Review', 'date': '09.12.2026', 'url': 'https://www.technologyreview.com/2026/12/09/1151901/ai-2027-report-checked-if-on-track/'},
  {'title': 'KI steht vor dem nächsten großen Sprung: 3 Prognosen für 2027', 'publisher': 'Business Insider Deutschland', 'date': 'Dezember 2026', 'url': 'https://www.businessinsider.de/wirtschaft/ki-steht-vor-dem-naechsten-grossen-sprung-3-prognosen-fuer-2027/xs2zw0s/'},
  {'title': 'The 2026 AI Index Report', 'publisher': 'Stanford HAI', 'date': '2026', 'url': 'https://hai.stanford.edu/ai-index/2026-ai-index-report'},
  {'title': 'Yann LeCun\'s AMI Labs raises $1.03B to build world models', 'publisher': 'TechCrunch', 'date': '09.03.2026', 'url': 'https://techcrunch.com/2026/03/09/yann-lecuns-ami-labs-raises-1-03-billion-to-build-world-models/'},
  {'title': 'On the Navier-Stokes Millennium Prize Problem', 'publisher': 'OpenAI', 'date': '08.09.2026', 'url': 'https://openai.com/index/navier-stokes-solution/'},
  {'title': 'AI R&D-relevant model capabilities are improving rapidly and are getting harder to measure', 'publisher': 'METR', 'date': '20.11.2026', 'url': 'https://metr.substack.com/p/2026-11-20-q4-2026-capability-update'},
  {'title': 'OpenAI\'s annualized revenue reportedly hovers at $50B', 'publisher': 'TechCrunch', 'date': '04.12.2026', 'url': 'https://techcrunch.com/2026/12/04/openais-annualized-revenue-reportedly-hovers-at-50b/'},
  {'title': 'OpenAI pauses training of its most capable models', 'publisher': 'The Verge', 'date': '26.09.2026', 'url': 'https://www.theverge.com/ai-artificial-intelligence/1001049/openai-training-pause'},
 ],
 'related': ['ai-2027-szenario', 'ki-forschung-2027', 'ki-modelle-2027', 'was-passiert-2027-mit-ki', 'gartner-ki-trends-2027', 'ki-markt-2027'],
 'card_kind': 'Prognosen',
 'card_title': 'KI-Prognosen 2027',
 'card_text': '2027, 2030, 2047: warum die Spanne so groß ist.',
})
