# -*- coding: utf-8 -*-
"""KI 2027, Strang Gesellschaft: Deepfakes, Desinformation, Beweiskraft."""

PAGES = [{
 'slug': 'deepfakes-2027',
 'title': 'Deepfakes 2027: Erkennung, Recht, Beweiskraft',
 'kicker': 'Gesellschaft · KI 2027',
 'section': 'Gesellschaft',
 'dek': 'Menschen erkennen moderne Deepfakes mit 52,6 Prozent Trefferquote, Detektoren liegen nahe am Zufall, und vor Gericht entscheidet nicht der Detektor, sondern die Beweiswürdigung. Was 2027 für Medien, Unternehmen und Justiz folgt.',
 'keywords': 'Deepfakes 2027, Deepfake Erkennung, Content Credentials C2PA, Deepfake Beweis Gericht, Desinformation KI, Kennzeichnung KI-Inhalte',
 'minutes': 16,
 'hero_alt': 'Symbolbild: ein Gesicht als Rastergrafik, das zur Hälfte in Pixel zerfällt.',
 'hero_caption': 'Eigene Grafik (Redaktion). Die Frage ist nicht mehr, ob ein Video gefälscht ist, sondern ob es sich beweisen lässt.',
 'answer': '''<p>Die Erkennung von Deepfakes ist 2026 an eine Grenze gestoßen. Im Benchmark DF26 erkannten Menschen vollständig synthetische Videos aus aktuellen Text-zu-Video-Modellen mit 52,6 Prozent Trefferquote, also kaum besser als Zufall; etablierte Detektoren schnitten in der aktuellen Evaluationsumgebung nahe am Zufallsniveau ab <sup class="cr"><a href="#q2">[2]</a></sup>. Gleichzeitig ist die Kennzeichnungspflicht für KI-generierte Inhalte seit dem 2. Dezember 2026 vollständig in Kraft <sup class="cr"><a href="#q4">[4]</a></sup>. Der belastbare Weg führt deshalb nicht über die Erkennung, sondern über Herkunftsnachweise und Beweiswürdigung: Die Europäische Kommission für die Wirksamkeit der Justiz hat am 8. Dezember 2026 Leitlinien für KI-beeinflusste Beweismittel verabschiedet <sup class="cr"><a href="#q6">[6]</a></sup>.</p>''',
 'tldr': [
  'Menschen liegen bei modernen Deepfake-Videos bei 52,6 Prozent, Detektoren nahe am Zufall <sup class="cr"><a href="#q2">[2]</a></sup>.',
  'Das Vertrauen in Nachrichten liegt global bei 37 Prozent, dem niedrigsten Wert seit Beginn der Messung; in Deutschland bei 46 Prozent <sup class="cr"><a href="#q1">[1]</a></sup>.',
  'Seit 2. Dezember 2026 müssen auch Bestandssysteme KI-generierte Inhalte maschinenlesbar kennzeichnen <sup class="cr"><a href="#q4">[4]</a></sup>.',
  'Ein eigenes Deepfake-Beweisrecht gibt es nicht; Gerichte entscheiden nach § 286 ZPO und § 261 StPO <sup class="cr"><a href="#q5">[5]</a></sup>.',
  'Das LAG Düsseldorf hat 2026 einen Screenshot trotz KI-Fälschungseinwand als echt behandelt, weil Zeugen und Begleitkommunikation die Darstellung stützten <sup class="cr"><a href="#q7">[7]</a></sup>.',
 ],
 'sections': [
  {'id': 'lage', 'h2': 'Das Vertrauen als erste Baustelle', 'html': '''
<p>Deepfakes sind kein technisches Problem allein. Sie wirken auf eine Öffentlichkeit, deren Vertrauen ohnehin sinkt. Der Digital News Report 2026 des Reuters Institute, eine der breitesten Erhebungen zur Nachrichtennutzung, misst ein Vertrauen in Nachrichten von 37 Prozent über alle 48 untersuchten Märkte, den niedrigsten Wert seit Beginn der Messung 2015. In Deutschland liegt der Wert bei 46 Prozent <sup class="cr"><a href="#q1">[1]</a></sup>.</p>
<p>Für KI sind die Zahlen noch niedriger. Das Vertrauen in Nachrichten, die über soziale Medien verbreitet werden, liegt global bei 22 Prozent, das Vertrauen in Antworten von KI-Chatbots auf Nachrichtenfragen bei 20 Prozent. Die wöchentliche Nutzung von KI-Chatbots für Nachrichten ist im selben Zeitraum von 7 auf 10 Prozent gestiegen <sup class="cr"><a href="#q1">[1]</a></sup>.</p>
<p>Diese Zahlen beschreiben ein Dilemma, das in der Rechtswissenschaft einen eigenen Namen hat: die Lügnerdividende. Wer weiß, dass Fälschungen möglich sind, kann auch echte Beweise als Fälschung abtun. Die CEPEJ-Leitlinien des Europarates nennen das ausdrücklich als Risiko, das Gerichte neben der Fälschung selbst adressieren müssen <sup class="cr"><a href="#q6">[6]</a></sup>. Für 2027 ist das die eigentliche gesellschaftliche Frage: nicht nur, ob man Fälschungen erkennt, sondern ob man echten Inhalten noch glaubt.</p>
'''},
  {'id': 'erkennen', 'h2': 'Erkennung: warum Detektoren 2026 scheitern', 'html': '''
<p>Der Benchmark DF26 ist die klarste Momentaufnahme. Er enthält 2.691 Videos: 271 echte und 2.420 synthetische, erzeugt von sieben modernen Modellen, in drei Szenarien, die für Desinformation typisch sind, nämlich direkte Ansprache in die Kamera, offizielle Statements und Studiointerviews <sup class="cr"><a href="#q2">[2]</a></sup>.</p>
<div class="table-scroll"><table class="data" style="min-width:520px"><caption>DF26: Trefferquoten bei modernen synthetischen Videos</caption><thead><tr><th scope="col">Prüfer</th><th scope="col">Ergebnis</th></tr></thead><tbody>
<tr><td>Menschen bei DF26-Fälschungen</td><td class="nw">52,6 %</td></tr>
<tr><td>Menschen bei echten Videos</td><td class="nw">76,0 %</td></tr>
<tr><td>Detektor DFD-FCG, offene Modelle (AUROC)</td><td class="nw">57,4</td></tr>
<tr><td>Detektor DFD-FCG, kommerzielle Modelle (AUROC)</td><td class="nw">34,5</td></tr>
<tr><td>Detektor PwTF-DVD, offene Modelle (AUROC)</td><td class="nw">70,5</td></tr>
<tr><td>Detektor PwTF-DVD, kommerzielle Modelle (AUROC)</td><td class="nw">48,3</td></tr>
</tbody></table></div>
<p>Ein AUROC von 50 entspricht dem Zufall. Der Wert 34,5 liegt darunter, das heißt: Der Detektor sortiert die Fälschungen schlechter als ein Münzwurf. Die Autoren erklären das nicht mit einem Fehler der Detektoren, sondern mit einem Strukturproblem: Modelle, die auf Gesichtstausch und ältere Datensätze trainiert wurden, erkennen vollständig generierte Szenen nicht, weil die Artefakte andere sind <sup class="cr"><a href="#q2">[2]</a></sup>.</p>
<p>Eine zweite Studie untersucht, warum Detektoren in der Praxis scheitern, obwohl sie im Labor hohe Werte erreichen: Die Testdaten sind zu sauber. In der Wirklichkeit kommen Kompression, Screenshots, Umkodierung und Ausschnitte dazu, und genau diese Schritte zerstören die Spuren, auf die ein Detektor trainiert ist <sup class="cr"><a href="#q3">[3]</a></sup>. Für die Praxis folgt daraus ein Satz, der unbequem ist: Ein Detektor-Ergebnis ist ein Indiz, kein Beweis. Wer darauf eine Entscheidung stützt, stützt sie auf eine Wahrscheinlichkeit, deren Fehlerrate niemand kennt.</p>
'''},
  {'id': 'herkunft', 'h2': 'Herkunft statt Erkennung: Content Credentials', 'html': '''
<p>Der Gegenentwurf zur Erkennung ist die Herkunft. Statt zu prüfen, ob ein Inhalt echt aussieht, dokumentiert man, woher er kommt. Der offene Standard dafür sind Content Credentials der Coalition for Content Provenance and Authenticity (C2PA), kryptografisch gebundene Metadaten, die festhalten, wer ein Medium erstellt, mit welchem Gerät, mit welcher Software und ob es nachträglich bearbeitet wurde.</p>
<p>2026 ist der Standard aus der Nische gekommen. Nach Angaben der Organisation nutzen mehr als 6.000 Mitglieder und Partner Content Credentials in produktiven Anwendungen; mit dem Google Pixel 10 kam die Technik in einem Massenmarktgerät an <sup class="cr"><a href="#q9">[9]</a></sup>. Für Redaktionen und Unternehmen ist das relevant, weil sich damit eine Kette belegen lässt: Kamera oder Werkzeug, Bearbeitungsschritte, Signatur.</p>
<p>Die Grenzen sind ebenso klar. Metadaten lassen sich entfernen, gehen bei Uploads und Downloads verloren und überleben Formatwechsel, Größenänderungen und Screenshots oft nicht. C2PA dokumentiert Herkunft und Bearbeitung, nicht Wahrheit: Ein signiertes Foto kann echt sein und trotzdem einen falschen Sachverhalt zeigen.</p>
<p>Parallel dazu greift die Pflicht aus der KI-Verordnung. Seit dem 2. August 2026 müssen Anbieter generative Systeme so gestalten, dass Inhalte als KI-generiert erkennbar sind; seit dem 2. Dezember 2026 gilt die maschinenlesbare Kennzeichnung auch für Systeme, die vor diesem Datum in Verkehr gebracht wurden <sup class="cr"><a href="#q4">[4]</a></sup>. Der Verhaltenskodex der Kommission setzt auf eine Kombination aus signierten Metadaten und Wasserzeichen, also genau die Kombination, die C2PA und Markierungsverfahren abbilden.</p>
'''},
  {'id': 'recht', 'h2': 'Was das Recht 2027 verlangt', 'html': '''
<p>Drei Regelwerke greifen ineinander, ohne dass eines eine umfassende Deepfake-Regel wäre.</p>
<p><b>Die KI-Verordnung</b> verlangt Transparenz: Wer Deepfakes veröffentlicht, muss sie als solche offenlegen. Seit dem 2. Dezember 2026 sind zusätzlich zwei Verbote in Kraft, die intime Darstellungen ohne Einwilligung und Missbrauchsdarstellungen betreffen; Verstöße können mit bis zu 35 Millionen Euro oder 7 Prozent des weltweiten Umsatzes geahndet werden <sup class="cr"><a href="#q4">[4]</a></sup>.</p>
<p><b>Der Digital Services Act</b> enthält keine eigene Deepfake-Norm. Er erfasst das Problem mittelbar: Sehr große Online-Plattformen müssen systemische Risiken für gesellschaftliche Debatten bewerten und mindern, und sie müssen ein Melde- und Abhilfeverfahren bereitstellen <sup class="cr"><a href="#q8">[8]</a></sup>. Für Nutzer heißt das: Der Meldeweg führt über die Plattform, nicht über eine Deepfake-Behörde.</p>
<p><b>Das Straf- und Zivilrecht</b> greift bei konkreten Rechtsverletzungen: Persönlichkeitsrecht, Urheberrecht, Betrug, gegebenenfalls Verbreitung von Missbrauchsdarstellungen. Ein eigenes Delikt „Deepfake" gibt es nicht, und das ist für die Praxis wichtig: Wer sich wehrt, argumentiert über die Rechte, die verletzt sind, nicht über die Technik.</p>
<p>Für Unternehmen folgt daraus eine Doppelstrategie. Nach außen braucht es einen Prozess für die eigene Kommunikation: Wann wird gekennzeichnet, wer gibt frei, wie wird dokumentiert? Nach innen braucht es einen Prozess für den Fall, dass das eigene Gesicht oder die eigene Stimme in einem gefälschten Video auftaucht: Ansprechpartner, Beweissicherung, Meldewege bei Plattformen, gegebenenfalls einstweilige Verfügung.</p>
'''},
  {'id': 'beweis', 'h2': 'Beweiskraft: was vor Gericht zählt', 'html': '''
<p>Vor Gericht ist die Frage nicht, ob ein Video gefälscht sein könnte, sondern ob das Gericht vom Gegenteil überzeugt ist. Das Zivilprozessrecht lässt elektronische Dateien als Augenscheinbeweis zu (§ 371 ZPO) und verlangt freie Beweiswürdigung (§ 286 ZPO). Im Strafprozess gilt der Grundsatz der freien richterlichen Beweiswürdigung nach § 261 StPO <sup class="cr"><a href="#q5">[5]</a></sup>. Ein eigenes Beweisrecht für Deepfakes existiert nicht.</p>
<p>Die CEPEJ-Leitlinien des Europarates, am 8. Dezember 2026 verabschiedet, setzen dafür vier Prinzipien: Ein Beweismittel darf nicht allein deshalb verworfen werden, weil es mit KI erstellt oder verarbeitet wurde. Das Gericht bleibt für die Tatsachenfeststellung verantwortlich. Die Anfechtung der Echtheit muss fair und kontradiktorisch erfolgen. Und die Gerichte müssen die Lügnerdividende beachten, also das Risiko, dass echte Beweise durch übertriebenes Misstrauen entwertet werden <sup class="cr"><a href="#q6">[6]</a></sup>.</p>
<p>Wie das in der Praxis aussieht, zeigt ein Fall des Landesarbeitsgerichts Düsseldorf aus dem Jahr 2026. Ein Arbeitnehmer wehrte sich gegen eine Abmahnung mit dem Argument, die vorgelegten Screenshots eines Social-Media-Beitrags seien KI-Fälschungen. Das Gericht folgte ihm nicht: Zwei Beschäftigte hatten den Beitrag gesehen und eigene Aufnahmen vorgelegt, zusätzlich existierte eine Chat-Kommunikation über die Screenshots. Die Kammer hielt die Darstellung für glaubhaft; der Arbeitnehmer nahm die Berufung zurück <sup class="cr"><a href="#q7">[7]</a></sup>.</p>
<p>Drei Lehren lassen sich daraus ziehen. Erstens: Beweiskraft entsteht durch mehrere, unabhängige Spuren, nicht durch ein einzelnes Artefakt. Zweitens: Wer einen Screenshot vorlegt, sollte die Entstehung dokumentieren, solange der Originalinhalt noch existiert. Drittens: Ein pauschaler Fälschungseinwand genügt nicht, er muss konkret und prüfbar sein. Für Kanzleien und Unternehmen heißt das, Beweissicherung früh zu organisieren, nicht erst, wenn der Beitrag gelöscht ist.</p>
'''},
  {'id': 'betrug', 'h2': 'Die andere Front: Betrug in großem Stil', 'html': '''
<p>Während die Öffentlichkeit über politische Desinformation diskutiert, verdienen Kriminelle mit Deepfakes vor allem Geld. Der Internet Organised Crime Threat Assessment 2026 von Europol beschreibt Betrug als am schnellsten wachsendes Feld organisierter Kriminalität. Stimmklone werden eingesetzt, um Führungskräfte oder Angehörige nachzuahmen; Deepfakes dienen dazu, Identitätsdokumente und Verifizierungsmaterial zu erzeugen, das automatisierte Prüfungen täuscht <sup class="cr"><a href="#q10">[10]</a></sup>.</p>
<p>Die deutschen Zahlen sind seit Jahren hoch. Das Bundeskriminalamt schätzt den Schaden durch Cyberkriminalität für die deutsche Wirtschaft auf 202,4 Milliarden Euro pro Jahr, rund 4,5 Prozent des Bruttoinlandsprodukts <sup class="cr"><a href="#q11">[11]</a></sup>. KI verändert dabei nicht die Grundstruktur des Betrugs, sondern die Qualität der Täuschung: Ein Anruf in der Stimme des Geschäftsführers ist überzeugender als eine gefälschte E-Mail.</p>
<p>Für Unternehmen folgt daraus eine Rückkehr zu alten Tugenden. Zahlungen brauchen ein Vier-Augen-Prinzip, Anweisungen per Telefon oder Video brauchen eine Gegenprüfung über einen zweiten Kanal, und die Regel sollte ausdrücklich für Führungskräfte gelten, weil deren Stimme die wirksamste Waffe ist. Technische Detektoren helfen, aber sie sind zu langsam und zu unzuverlässig, um einen Prozess zu ersetzen.</p>
'''},
  {'id': 'medien', 'h2': 'Medien, Schulen und die Frage der Kennzeichnung', 'html': '''
<p>Für Redaktionen ist die Lage doppelt. Sie müssen eigene Inhalte schützen und fremde Inhalte prüfen. In der Praxis haben sich drei Routinen durchgesetzt: die Herkunftsprüfung über mehrere Quellen, die Sicherung von Originaldateien statt Screenshots und die Kennzeichnung bearbeiteter oder generierter Anteile.</p>
<p>In der Bildung ist die Antwort seit Oktober 2026 explizit. Der KMK-Kompetenzrahmen verlangt, dass Schülerinnen und Schüler KI-generierte Inhalte kritisch bewerten und den Umgang mit Deepfakes und KI-verstärkter Desinformation lernen <sup class="cr"><a href="#q12">[12]</a></sup>. Das ist bemerkenswert, weil damit eine Fähigkeit zum Pflichtstoff wird, die Erwachsene laut den DF26-Zahlen selbst nicht zuverlässig beherrschen.</p>
<p>Für Unternehmen, die selbst veröffentlichen, ist die Kennzeichnungsfrage die praktischste. Die Regel sollte drei Fälle unterscheiden: Inhalte, die vollständig generiert sind; Inhalte, die bearbeitet wurden, ohne dass der Sachverhalt sich ändert; und Inhalte, bei denen eine Bearbeitung den Eindruck erweckt, es sei ein reales Ereignis. Der dritte Fall ist der heikle, und er ist der Grund, warum die Offenlegungspflicht nach Art. 50 der KI-Verordnung nicht auf das Wort „Deepfake" beschränkt ist.</p>
'''},
  {'id': 'was-tun', 'h2': 'Was 2027 zu tun ist', 'html': '''
<ul class="check">
<li><b>Zwei Spuren statt einer:</b> Wer einen Screenshot oder ein Video als Beweis sichern will, sichert auch die Entstehung, die Originaldatei und die Begleitkommunikation.</li>
<li><b>Herkunft dokumentieren:</b> Content Credentials einsetzen, wo sie verfügbar sind, und Metadaten nicht durch Weiterleitung und Umkodierung zerstören.</li>
<li><b>Detektoren als Indiz behandeln:</b> Kein Vorwurf, keine Kündigung, keine Veröffentlichung allein auf ein Detektor-Ergebnis stützen.</li>
<li><b>Kennzeichnungsregel schreiben:</b> Welche Inhalte werden gekennzeichnet, wer entscheidet, wie wird dokumentiert?</li>
<li><b>Zahlungsprozesse härten:</b> Vier-Augen-Prinzip, Rückruf über bekannte Nummer, Kennwort für telefonische Anweisungen.</li>
<li><b>Meldewege vorbereiten:</b> Ansprechpartner bei gefälschten Inhalten über die eigene Organisation, Meldewege bei Plattformen, Beweissicherung, rechtliche Schritte.</li>
<li><b>Im Team üben:</b> Ein Deepfake-Fall im Krisenstab durchspielen ist billiger als der erste echte.</li>
</ul>
<p>Der gemeinsame Nenner ist unromantisch: Beweise sichern, Herkunft dokumentieren, Prozesse schreiben. Die Technik wird sich weiter verändern, die Grundsätze nicht.</p>
'''},
  {'id': 'offen', 'h2': 'Was offen bleibt', 'html': '''
<p>Drei Fragen sind am Jahreswechsel ungelöst. Erstens das Wettrennen zwischen Generatoren und Detektoren: DF26 zeigt, dass Detektoren auf neue Modellgenerationen nicht übertragen, und es gibt keinen Grund anzunehmen, dass sich das 2027 ändert <sup class="cr"><a href="#q2">[2]</a></sup>. Zweitens die Verbreitung von Herkunftsnachweisen: Solange nur ein Teil der Geräte und Plattformen Content Credentials unterstützt, bleibt die Abwesenheit eines Nachweises mehrdeutig. Drittens die Haftung: Wer haftet, wenn eine Plattform ein Deepfake verbreitet, ein Unternehmen es teilt oder ein Medium es aufgreift, ist nicht abschließend geklärt.</p>
<p>Für die Praxis bleibt ein Satz, der sich durch alle Quellen zieht: Die Frage ist nicht, ob man einem Video noch trauen kann, sondern ob man belegen kann, woher es kommt. Wer das belegen kann, braucht die Erkennung nur als Zusatz.</p>
'''},
 ],
 'faq': [
  {'q': 'Können Menschen Deepfakes erkennen?', 'a': 'Kaum. Im Benchmark DF26 erkannten Menschen vollständig synthetische Videos moderner Text-zu-Video-Modelle mit 52,6 Prozent Trefferquote, also nahe am Zufall. Echte Videos erkannten sie zu 76 Prozent.'},
  {'q': 'Sind Deepfake-Detektoren zuverlässig?', 'a': 'Nicht für moderne generierte Videos. In DF26 lagen etablierte Detektoren nahe am Zufall; bei kommerziellen Modellen fiel die Trennschärfe (AUROC) auf 34,5 bis 48,3. Ein Detektor-Ergebnis ist ein Indiz, kein Beweis.'},
  {'q': 'Was sind Content Credentials?', 'a': 'Content Credentials sind ein offener Standard der C2PA für kryptografisch gebundene Herkunftsmetadaten. Sie dokumentieren, wer ein Medium erstellt und wie es bearbeitet wurde. Sie lassen sich entfernen und sagen nichts über den Wahrheitsgehalt eines Inhalts.'},
  {'q': 'Müssen KI-generierte Inhalte in der EU gekennzeichnet werden?', 'a': 'Ja. Seit dem 2. August 2026 gelten die Transparenzpflichten nach Art. 50 der KI-Verordnung, seit dem 2. Dezember 2026 auch die maschinenlesbare Kennzeichnung für Systeme, die vorher in Verkehr gebracht wurden.'},
  {'q': 'Gibt es ein eigenes Deepfake-Beweisrecht?', 'a': 'Nein. Gerichte entscheiden nach § 371 und § 286 ZPO beziehungsweise § 261 StPO. Die CEPEJ-Leitlinien des Europarates von Dezember 2026 geben den Rahmen vor, sind aber nicht bindend.'},
  {'q': 'Was hilft gegen Deepfake-Betrug im Unternehmen?', 'a': 'Prozesse, nicht Technik: Vier-Augen-Prinzip bei Zahlungen, Rückruf über eine bekannte Nummer, Kennwortverfahren für telefonische Anweisungen und eine Regel, die auch für Führungskräfte gilt.'},
 ],
 'sources': [
  {'title': 'Digital News Report 2026: Overview and key findings', 'publisher': 'Reuters Institute for the Study of Journalism', 'date': '16. Juni 2026', 'url': 'https://reutersinstitute.politics.ox.ac.uk/digital-news-report/2026/dnr-executive-summary'},
  {'title': 'DF26: We Cannot Tell Fake From Real Anymore', 'publisher': 'arXiv', 'date': 'November 2026', 'url': 'https://arxiv.org/abs/2609.07369'},
  {'title': 'Why Does Deepfake Detection Fail in the Real World? A Comprehensive Study and Dataset', 'publisher': 'arXiv', 'date': '2026', 'url': 'https://arxiv.org/html/2611.35896v1'},
  {'title': 'KI-Omnibus: Was seit dem 2. Dezember 2026 für Unternehmen gilt', 'publisher': 'Heuking Kühn Lüer Wojtek', 'date': '9. Dezember 2026', 'url': 'https://www.heuking.de/de/news-events/newsletter-fachbeitraege/artikel/ki-omnibus-was-seit-dem-2-dezember-2026-fuer-unternehmen-gilt-1.html'},
  {'title': 'Deepfakes, Screenshots und Chatverläufe: Was zählt vor Gericht als Beweis?', 'publisher': 'Kanzlei Kampik', 'date': '2026', 'url': 'https://kanzlei-kampik.de/blog/deepfakes-screenshots-und-chatverlaufe-was-zahlt-vor-gericht-als-beweis/'},
  {'title': 'Leitlinien für KI-beeinflusste Beweismittel einschließlich Deepfakes in Gerichtsverfahren', 'publisher': 'Europarat, CEPEJ', 'date': '8. Dezember 2026', 'url': 'https://www.coe.int/de/web/portal/-/guidelines-on-ai-influenced-evidence-including-deepfakes-in-judicial-proceedings'},
  {'title': 'LAG Düsseldorf hält Facebook-Post trotz KI-Fälschungseinwand für echt (Az. 6 SLa 56/26)', 'publisher': 'beyer.law', 'date': '7. November 2026', 'url': 'https://www.beyer.law/2026/11/07/lag-duesseldorf-facebook-post-ki-faelschung/'},
  {'title': 'KI-Inhalte auf Plattformen: DSA und KI-VO', 'publisher': 'Anwaltskanzlei horak.', 'date': '2026', 'url': 'https://anwaltskanzlei-ki.de/plattformen-ki-inhalte/'},
  {'title': 'The State of Content Authenticity in 2026', 'publisher': 'Content Authenticity Initiative', 'date': '2026', 'url': 'https://contentauthenticity.org/blog/the-state-of-content-authenticity-in-2026'},
  {'title': 'Internet Organised Crime Threat Assessment (IOCTA) 2026', 'publisher': 'Europol', 'date': '2026', 'url': 'https://www.europol.europa.eu/cms/sites/default/files/documents/IOCTA-2026.pdf'},
  {'title': 'Bundeslagebild Cybercrime 2025', 'publisher': 'Bundeskriminalamt', 'date': '15. Mai 2026', 'url': 'https://www.bka.de/SharedDocs/Downloads/DE/Publikationen/JahresberichteUndLagebilder/Cybercrime/cybercrimeBundeslagebild2025.html'},
  {'title': 'KMK-Kompetenzrahmen „Bildung in der digitalen Welt": Aktualisierung im Kontext Künstlicher Intelligenz', 'publisher': 'Bildungsministerkonferenz', 'date': '16. Oktober 2026', 'url': 'https://www.kmk.org/fileadmin/Dateien/veroeffentlichungen_beschluesse/2026/2026_10_16-KI-Kompetenzrahmen.pdf'},
 ],
 'related': ['ki-sicherheit-2027', 'ki-schule-pruefungen-2027', 'eu-ai-act-2027-fahrplan', 'ki-trends-2027'],
 'card_kind': 'Gesellschaft',
 'card_title': 'Deepfakes 2027',
 'card_text': 'Erkennung scheitert, Herkunft und Beweiswürdigung tragen.',
}]
