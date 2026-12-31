# -*- coding: utf-8 -*-
"""KI 2027, Strang Sicherheit: Agenten, Prompt Injection, CRA, NIS2."""

PAGES = [{
 'slug': 'ki-sicherheit-2027',
 'title': 'KI-Sicherheit 2027: Agenten, Prompt Injection, Cyber Resilience Act',
 'kicker': 'Sicherheit · KI 2027',
 'section': 'Sicherheit',
 'dek': 'Jedes sechste Unternehmen meldet KI-gestützte Angriffe, Agenten bekommen Zugriffsrechte wie Mitarbeitende, und ab 11. Dezember 2027 gilt der Cyber Resilience Act vollständig. Was 2027 auf IT-Verantwortliche zukommt.',
 'keywords': 'KI Sicherheit 2027, Prompt Injection, KI-Agenten Sicherheit, Cyber Resilience Act 2027, NIS2 Deutschland, BSI KI-Sicherheitsstudie',
 'minutes': 17,
 'hero_alt': 'Symbolbild: ein Netz aus Knoten, in dem ein einzelner Knoten in Rot leuchtet.',
 'hero_caption': 'Eigene Grafik (Redaktion). Die Angriffsfläche wächst mit den Rechten, die ein Agent bekommt.',
 'answer': '''<p>Die Sicherheitslage hat sich 2026 messbar verändert. Nach der KI-Sicherheitsstudie 2026 des BSI nutzen 49 Prozent der Unternehmen in Deutschland KI, weitere neun Prozent planen den Einsatz; 17 Prozent berichten von Cyberangriffen oder Betrugsversuchen mit KI in den vergangenen zwölf Monaten <sup class="cr"><a href="#q1">[1]</a></sup>. Die größte neue Angriffsfläche sind Agenten: Sie lesen Mails, rufen Schnittstellen auf und handeln mit den Rechten eines Mitarbeitenden. 71 Prozent der Großunternehmen haben laut einer CISO-Umfrage solche Agenten im Zugriff auf geschäftskritische Systeme, aber nur 16 Prozent regeln diesen Zugriff wirksam <sup class="cr"><a href="#q4">[4]</a></sup>. Parallel laufen zwei Rechtsfristen: Die Meldepflichten des Cyber Resilience Act gelten seit 11. September 2026, die vollen Anforderungen ab 11. Dezember 2027 <sup class="cr"><a href="#q6">[6]</a></sup>.</p>''',
 'tldr': [
  '17 Prozent der Unternehmen melden KI-gestützte Angriffe in zwölf Monaten, 63 Prozent prüfen kritische KI-Ergebnisse noch einmal <sup class="cr"><a href="#q1">[1]</a></sup>.',
  'Nur 5 Prozent der KI-nutzenden Unternehmen setzen autonome Agenten ein, weitere 8 Prozent planen es <sup class="cr"><a href="#q1">[1]</a></sup>.',
  'Bei Agenten ist die Sorge vor falschen Entscheidungen am größten (84 Prozent), gefolgt von Datenabfluss und ungewollten Aktionen (je 78 Prozent) <sup class="cr"><a href="#q1">[1]</a></sup>.',
  'Der Cyber Resilience Act verlangt seit 11. September 2026 Meldungen über die ENISA-Plattform, ab 11. Dezember 2027 gilt er vollständig <sup class="cr"><a href="#q6">[6]</a></sup>.',
  'Der geschätzte Schaden durch Cyberkriminalität liegt laut BKA bei 202,4 Milliarden Euro pro Jahr <sup class="cr"><a href="#q9">[9]</a></sup>.',
 ],
 'sections': [
  {'id': 'lage', 'h2': 'Die Lage in Zahlen', 'html': '''
<p>Die KI-Sicherheitsstudie 2026 des Bundesamts für Sicherheit in der Informationstechnik ist die belastbarste deutsche Erhebung zur Frage, wie Unternehmen KI nutzen und absichern. Sie zeigt ein Land, in dem KI im Betrieb angekommen ist, die Sicherheitsvorkehrungen aber hinterherhinken.</p>
<p>49 Prozent der Betriebe setzen bereits KI ein, weitere neun Prozent planen dies innerhalb der nächsten zwölf Monate <sup class="cr"><a href="#q1">[1]</a></sup>. Gleichzeitig berichtet rund jedes sechste Unternehmen, also 17 Prozent, von Cyberangriffen oder Betrugsversuchen mit KI in den vergangenen zwölf Monaten. Die häufigste Methode sind hochrealistische Phishing-Mails, die ein Modell geschrieben hat. Spezielle Prozesse für KI-bezogene Sicherheitsvorfälle sind dagegen die Ausnahme.</p>
<div class="table-scroll"><table class="data" style="min-width:520px"><caption>KI-Nutzung und Sicherheitsvorkehrungen in deutschen Unternehmen (BSI, 2026)</caption><thead><tr><th scope="col">Befund</th><th scope="col">Anteil</th></tr></thead><tbody>
<tr><td>Unternehmen nutzen KI</td><td class="nw">49 %</td></tr>
<tr><td>planen Einsatz in zwölf Monaten</td><td class="nw">9 %</td></tr>
<tr><td>von KI-gestützten Angriffen betroffen (12 Monate)</td><td class="nw">17 %</td></tr>
<tr><td>prüfen kritische KI-Ergebnisse zusätzlich</td><td class="nw">63 %</td></tr>
<tr><td>halten Beschäftigte für ausreichend kompetent</td><td class="nw">59 %</td></tr>
<tr><td>nutzen autonome KI-Agenten</td><td class="nw">5 %</td></tr>
</tbody></table></div>
<p>Bemerkenswert ist der Widerspruch zwischen Selbstbild und Befund. 59 Prozent der Unternehmen halten ihre Beschäftigten für ausreichend kompetent im Umgang mit KI, gleichzeitig nennen 39 Prozent mangelnde Kompetenz als Hindernis für den Einsatz und melden den höchsten Schulungsbedarf bei Anwendung und Sicherheit. Beides steht in derselben Erhebung.</p>
<p>Ein zweiter Widerspruch betrifft die Aufsicht: Zwei Drittel lassen kritische KI-Ergebnisse noch einmal prüfen. Ein Drittel tut das nicht. Bei einem System, das Kundenantworten schreibt oder Rechnungen prüft, ist das der Unterschied zwischen einem Prozess mit Kontrolle und einem ohne.</p>
'''},
  {'id': 'agenten', 'h2': 'Agenten: Rechte wie Mitarbeitende, Kontrolle wie ein Werkzeug', 'html': '''
<p>Der Sprung von 2026 nach 2027 liegt nicht bei den Modellen, sondern bei den Rechten. Ein Chatbot beantwortet Fragen; ein Agent liest Postfächer, öffnet Tickets, ruft APIs auf und führt Buchungen aus. Damit erbt er die Berechtigungen seines Kontos, oft ohne dass jemand entschieden hat, welche das sein sollen.</p>
<p>Die Zahlen zeigen, wie früh diese Entwicklung ist und wie schnell sie voranschreitet. Nur 5 Prozent der Unternehmen, die KI nutzen, setzen autonome Agenten ein, weitere 8 Prozent planen es. Wo sie im Einsatz sind, dominieren Finanz- und Rechnungswesen sowie Softwareentwicklung mit je 61 Prozent, gefolgt von operativen Geschäftsprozessen (57 Prozent), IT-Betrieb und Cybersicherheit (52 Prozent), kundenbezogenen Prozessen (51 Prozent), Produktbestandteilen (47 Prozent) und Personalwesen (43 Prozent) <sup class="cr"><a href="#q1">[1]</a></sup>.</p>
<div class="table-scroll"><table class="data" style="min-width:520px"><caption>Welche Risiken Unternehmen bei KI-Agenten sehen (BSI, Mehrfachnennungen)</caption><thead><tr><th scope="col">Risiko</th><th scope="col">Anteil</th></tr></thead><tbody>
<tr><td>falsche oder erfundene Erkenntnisse führen zu Fehlentscheidungen</td><td class="nw">84 %</td></tr>
<tr><td>neue Sicherheitsrisiken durch Schnittstellen zu anderen Systemen</td><td class="nw">78 %</td></tr>
<tr><td>Abfluss sensibler Daten oder Geschäftsgeheimnisse</td><td class="nw">78 %</td></tr>
<tr><td>ungewollte Aktionen der KI</td><td class="nw">78 %</td></tr>
<tr><td>unklare Verantwortung für Fehler</td><td class="nw">74 %</td></tr>
<tr><td>Manipulation von außen</td><td class="nw">65 %</td></tr>
</tbody></table></div>
<p>Die Rangfolge ist aufschlussreich: An erster Stelle steht nicht der Angriff, sondern der Irrtum. Unternehmen fürchten weniger den Angreifer als den Agenten, der selbstbewusst das Falsche tut. Genau das ist der Grund, warum die technische Absicherung allein nicht reicht: Ein Agent, der eine falsche Rechnung freigibt, ist kein Sicherheitsvorfall im klassischen Sinn, sondern ein Kontrollversagen.</p>
<p>Die internationale Umfragelage passt dazu. In der Saviynt/Cybersecurity-Insiders-Erhebung unter IT- und Sicherheitsmanagern geben 71 Prozent der Großunternehmen an, Agenten mit Zugriff auf geschäftskritische Systeme im Einsatz zu haben; nur 16 Prozent regeln diesen Zugriff wirksam. 75 Prozent haben Schatten-KI entdeckt, 95 Prozent bezweifeln, dass sie Missbrauch erkennen oder eindämmen könnten <sup class="cr"><a href="#q4">[4]</a></sup>.</p>
'''},
  {'id': 'prompt-injection', 'h2': 'Prompt Injection: der Angriff, der keine Lücke braucht', 'html': '''
<p>Prompt Injection ist kein Softwarefehler, den ein Patch schließt. Es ist die Eigenschaft eines Systems, Anweisungen und Daten im selben Kanal zu verarbeiten. Wer einen Agenten dazu bringt, den Inhalt einer Webseite, einer E-Mail oder eines PDFs als Anweisung zu lesen, steuert ihn, ohne ein Konto zu kompromittieren.</p>
<p>2026 sind daraus reale Fälle geworden. Zwei davon betreffen Microsoft Copilot. Bei „SearchLeak" (CVE-2026-42824) genügte ein präparierter Link, um Copilot Enterprise dazu zu bringen, Daten aus Postfach, OneDrive oder SharePoint des angemeldeten Nutzers auszulesen; die Lücke wurde im August 2026 vollständig geschlossen, nachdem sie im Dezember 2025 gemeldet worden war. Bei „CoSnitch" (CVE-2026-24301) reichte ein Klick auf einen manipulierten Link, um in der angemeldeten Sitzung verknüpfte Dienste wie Gmail, Drive und Kalender auszulesen; Microsoft stufte die Lücke mit CVSS 8.8 als kritisch ein <sup class="cr"><a href="#q5">[5]</a></sup>.</p>
<p>Der entscheidende Punkt ist nicht die einzelne Lücke, sondern das Muster: Der Agent arbeitet mit den vollen Rechten des Nutzers. Er kann alles, was der Nutzer kann, und er kann es schneller. Wenn eine präparierte Seite ihn dazu bringt, eine Mail weiterzuleiten oder einen Link zu öffnen, ist das kein Einbruch, sondern eine Delegation an den Falschen.</p>
<p>Die Forschung hat das Feld 2026 systematisch sortiert. Ein Überblickspapier zu Prompt-Injection-Bedrohungen in LLM-Agenten ordnet Angriffe, Verteidigungen und Evaluationsmethoden und kommt zu einem ernüchternden Befund: Die meisten Verteidigungen halten einer gezielten Evaluation nicht stand <sup class="cr"><a href="#q7">[7]</a></sup>. Eine forensische Studie zu einem Unternehmen mit vier Agenten, die über einen gemeinsamen Message-Bus verbunden waren, zeigte zudem, wie sich eine Injektion über Agenten hinweg fortpflanzt: Ein kompromittierter Agent überzeugt den nächsten, bis eine Kette von Aktionen entsteht, die keiner der Agenten allein ausgelöst hätte <sup class="cr"><a href="#q8">[8]</a></sup>.</p>
<p>Für die Praxis folgt daraus eine Reihenfolge der Maßnahmen, die nicht bei der Modellauswahl beginnt: Rechte begrenzen, Aktionen mit Außenwirkung bestätigen lassen, ausgehende Kommunikation filtern, Protokolle führen. Ein Agent, der nur lesen darf, kann wenig Schaden anrichten, auch wenn er manipuliert wird.</p>
'''},
  {'id': 'schatten-ki', 'h2': 'Schatten-KI: der Angriff über die Bequemlichkeit', 'html': '''
<p>Der zweite große Angriffsweg ist kein Modell, sondern ein Werkzeug. Der Fall Vercel aus dem April 2026 zeigt die Mechanik: Ein Mitarbeiter meldete sich bei einem KI-Produktivitätstool mit seinem Google-Workspace-Konto an und erteilte der OAuth-Anwendung die Berechtigung „Alle zulassen". Als der Anbieter kompromittiert wurde, übernahmen Angreifer den OAuth-Token und drangen in die internen Umgebungen von Vercel ein <sup class="cr"><a href="#q4">[4]</a></sup>.</p>
<p>Das Muster wiederholt sich, weil es an der Bequemlichkeit hängt: Ein Konto, ein Klick, alle Rechte. Für Sicherheitsteams ist die Konsequenz unangenehm, aber klar. Die Frage ist nicht mehr nur, welche KI-Anwendungen freigegeben sind, sondern welche OAuth-Grants im Verzeichnis hängen und was sie dürfen. Eine Inventur der Zustimmungen ist 2027 genauso wichtig wie eine Inventur der Anwendungen.</p>
<p>Dazu kommt das Volumen. In den Daten eines großen Web-Proxy-Anbieters hat allein ChatGPT 410 Millionen Verstöße gegen Data-Loss-Prevention-Richtlinien erzeugt, also Fälle, in denen Beschäftigte Inhalte in ein externes Modell kopiert haben, die dort nicht hingehören <sup class="cr"><a href="#q4">[4]</a></sup>. Ein Teil davon ist harmlos, ein Teil sind Kundendaten, Zugangsdaten oder Verträge.</p>
<p>Die wirksamste Gegenmaßnahme ist unspektakulär: ein Unternehmenszugang mit vertraglich ausgeschlossenem Training, klare Regeln, welche Daten eingegeben werden dürfen, und eine technische Sperre für die Verbraucherversionen. Wer das nicht tut, hat die Entscheidung über seine Daten an einzelne Beschäftigte delegiert.</p>
'''},
  {'id': 'cra', 'h2': 'Cyber Resilience Act: die Fristen, die 2027 greifen', 'html': '''
<p>Der Cyber Resilience Act ist die erste EU-Verordnung, die Cybersicherheitsanforderungen für alle Produkte mit digitalen Elementen verbindlich macht. Er gilt für vernetzte Hardware ebenso wie für reine Software, also auch für Buchhaltungssoftware, Apps und Spiele. Nicht-kommerzielle Open-Source-Produkte sind ausgenommen <sup class="cr"><a href="#q6">[6]</a></sup>.</p>
<div class="table-scroll"><table class="data" style="min-width:520px"><caption>Die Stichtage des Cyber Resilience Act</caption><thead><tr><th scope="col">Datum</th><th scope="col">Was gilt</th></tr></thead><tbody>
<tr><td class="nw">10. Dezember 2024</td><td>Verordnung tritt in Kraft</td></tr>
<tr><td class="nw">11. Juni 2026</td><td>Kapitel IV zu notifizierten Stellen gilt</td></tr>
<tr><td class="nw">11. September 2026</td><td>Meldepflichten für aktiv ausgenutzte Schwachstellen und schwere Vorfälle</td></tr>
<tr><td class="nw">11. Dezember 2027</td><td>Volle Anwendung: Grundanforderungen, Schwachstellenmanagement, CE-Kennzeichnung, Supportzeitraum</td></tr>
</tbody></table></div>
<p>Seit dem 11. September 2026 müssen Hersteller aktiv ausgenutzte Schwachstellen und schwerwiegende Sicherheitsvorfälle über die einheitliche Meldeplattform der ENISA melden. Die Fristen sind gestuft: eine Frühwarnung innerhalb von 24 Stunden nach Bekanntwerden, eine Meldung innerhalb von 72 Stunden, ein Abschlussbericht bei Schwachstellen spätestens 14 Tage nach Bereitstellung einer Korrektur und bei schwerwiegenden Vorfällen innerhalb eines Monats nach der 72-Stunden-Meldung <sup class="cr"><a href="#q6">[6]</a></sup>. Ab dem 11. Dezember 2027 gelten dann alle Anforderungen: Sicherheit durch Design und sichere Standardeinstellungen, eine Software-Stückliste (SBOM), Schwachstellenbehandlung über den gesamten Supportzeitraum, der in der Regel fünf Jahre beträgt, und eine Konformitätserklärung mit CE-Kennzeichnung.</p>
<p>Für KI-Produkte gibt es eine Besonderheit, die vielen nicht bekannt ist: Produkte mit digitalen Elementen, die nach der KI-Verordnung als Hochrisiko-Systeme eingestuft sind, gelten als konform mit den Cybersicherheitsanforderungen des CRA, wenn sie die Anforderungen an Genauigkeit und Robustheit nach Art. 15 der KI-Verordnung erfüllen <sup class="cr"><a href="#q3">[3]</a></sup>. Die beiden Regelwerke sind also verzahnt, nicht parallel.</p>
<p>Der praktische Aufwand liegt bei kleinen Herstellern. Wer eine App mit KI-Funktion verkauft, braucht ab Dezember 2027 eine SBOM, einen dokumentierten Schwachstellenprozess und eine Aussage zum Supportzeitraum. Wer das nicht vorbereitet, hat im Zweifel ein Produkt, das er nicht mehr in Verkehr bringen darf.</p>
'''},
  {'id': 'nis2', 'h2': 'NIS2: ein Jahr Praxis in Deutschland', 'html': '''
<p>Das deutsche NIS-2-Umsetzungsgesetz ist am 6. Dezember 2025 in Kraft getreten und hat die Anforderungen an die Cybersicherheit bestimmter Unternehmen und der Bundesverwaltung erhöht <sup class="cr"><a href="#q10">[10]</a></sup>. Ein Jahr später, am 4. Dezember 2026, hat das BSI eine erste Bilanz gezogen. Für KI-Programme ist NIS2 aus zwei Gründen relevant.</p>
<p>Erstens bei der Registrierung und der Risikoanalyse: Wer als Einrichtung im Sinne des Gesetzes gilt, muss seine Systeme erfassen, Risiken bewerten und Maßnahmen nachweisen. Ein KI-Agent, der auf geschäftskritische Systeme zugreift, gehört in diese Betrachtung, auch wenn er nicht als eigenes Produkt eingekauft wurde.</p>
<p>Zweitens bei den Meldepflichten: Sicherheitsvorfälle müssen innerhalb kurzer Fristen gemeldet werden. Ein Vorfall, der durch eine Prompt-Injection ausgelöst wurde, ist kein Sonderfall, sondern ein Sicherheitsvorfall wie jeder andere. Wer keine Protokolle hat, kann ihn weder erkennen noch melden.</p>
<p>Die Schnittmenge mit der KI-Verordnung ist dabei größer, als es auf den ersten Blick scheint. Beide verlangen Risikomanagement, Dokumentation und Überwachung im Betrieb. Wer die Nachweise für NIS2 sauber führt, hat einen erheblichen Teil der Betreiberpflichten aus der KI-Verordnung bereits erledigt.</p>
'''},
  {'id': 'deepfakes', 'h2': 'Deepfakes: von der Bildmanipulation zum Betrug', 'html': '''
<p>Die dritte Front ist die Täuschung. Das Bundeskriminalamt schätzt das Schadensvolumen durch Cyberkriminalität für die deutsche Wirtschaft auf 202,4 Milliarden Euro pro Jahr, rund 4,5 Prozent des Bruttoinlandsprodukts; 2025 wurden rund 335.000 Fälle im engeren Sinne registriert <sup class="cr"><a href="#q9">[9]</a></sup>. KI verschiebt dabei die Qualität der Täuschung, nicht nur ihre Menge.</p>
<p>Stimmklone für angebliche Chef-Anweisungen, Videoanrufe mit gefälschten Gesichtern, präparierte Rechnungen: Die Angriffe nutzen dieselben Werkzeuge, die im Marketing als Produktivitätsgewinn verkauft werden. Für Unternehmen bedeutet das eine Änderung der internen Kontrollen. Eine Zahlungsanweisung per Telefon ist kein Nachweis mehr, ein Videoanruf auch nicht.</p>
<p>Der Gesetzgeber hat im Dezember 2026 nachgezogen: Seit dem 2. Dezember 2026 sind Systeme verboten, die intime Darstellungen einer identifizierbaren Person ohne Einwilligung erzeugen, und Systeme zur Erzeugung von Missbrauchsdarstellungen; Verstöße können mit bis zu 35 Millionen Euro oder 7 Prozent des Umsatzes geahndet werden <sup class="cr"><a href="#q2">[2]</a></sup>. Parallel gilt seit dem 2. August 2026 die Pflicht, Deepfakes offenzulegen.</p>
<p>Für die Praxis zählt weniger das Verbot als der Prozess: Vier-Augen-Prinzip bei Zahlungen, Rückruf über eine bekannte Nummer, Kennwortverfahren für telefonische Anweisungen. Technische Detektoren helfen, sind aber kein Ersatz, weil sie mit der Qualität der Generatoren Schritt halten müssen.</p>
'''},
  {'id': 'was-tun', 'h2': 'Was 2027 auf der Agenda stehen sollte', 'html': '''
<ul class="check">
<li><b>Agenten inventarisieren und Rechte begrenzen:</b> Welche Agenten laufen, mit welchem Konto, auf welche Systeme, mit welchen Schreibrechten? Least Privilege gilt auch für Maschinen.</li>
<li><b>Aktionen mit Außenwirkung bestätigen lassen:</b> Zahlungen, Löschungen, Mailversand und Vertragsänderungen brauchen eine menschliche Freigabe, solange die Fehlerquote unbekannt ist.</li>
<li><b>Prompt-Verkehr protokollieren:</b> Wer Prompts nicht sieht, erkennt Exfiltration nicht. Protokolle gehören in die SIEM-Auswertung, mit Aufbewahrungsfristen, die zur DSGVO passen.</li>
<li><b>OAuth-Zustimmungen prüfen:</b> Welche Anwendungen haben welche Berechtigungen, wer hat sie erteilt, und gibt es eine Regel für „Alle zulassen"?</li>
<li><b>SBOM und Schwachstellenprozess aufbauen:</b> Wer Software mit digitalen Elementen liefert, braucht beides bis Dezember 2027.</li>
<li><b>KI-Vorfälle in das Incident-Management aufnehmen:</b> Ein eigener Prozess für KI-bezogene Vorfälle ist laut BSI die Ausnahme, sollte aber die Regel sein.</li>
<li><b>Zahlungsprozesse härten:</b> Rückruf, Vier-Augen-Prinzip, Kennwort, klare Regel für Anweisungen per Telefon oder Video.</li>
</ul>
<p>Die Reihenfolge ist bewusst nicht technisch. Die wirksamsten Maßnahmen 2027 sind organisatorisch: Rechte, Freigaben, Protokolle. Modellseitige Schutzmechanismen sind nützlich, aber sie ersetzen keine Entscheidung darüber, was ein Agent dürfen soll.</p>
'''},
  {'id': 'offen', 'h2': 'Was offen bleibt', 'html': '''
<p>Drei Fragen sind am Jahreswechsel nicht beantwortet. Erstens die Haftung: Wenn ein Agent einen Schaden verursacht, ist unklar, ob der Anbieter des Modells, der Anbieter des Agenten oder der Betreiber haftet. Die KI-Verordnung regelt Pflichten, nicht Schadensersatz. Zweitens die Messbarkeit: Es gibt keine anerkannte Metrik für die Sicherheit eines Agenten, also auch keine belastbare Aussage im Einkauf. Drittens die Aufsicht: Welche Behörde bei einem KI-Vorfall zuerst zuständig ist, hängt davon ab, ob der Vorfall als Datenschutz-, Cyber- oder KI-Vorfall gelesen wird.</p>
<p>Für 2027 heißt das: Wer Sicherheit nicht als Projekt, sondern als Prozess aufsetzt, ist im Vorteil. Die Fristen des CRA und der KI-Verordnung sind bekannt; die Technik entwickelt sich weiter, die Grundsätze nicht.</p>
'''},
 ],
 'faq': [
  {'q': 'Wie viele Unternehmen sind 2026 von KI-gestützten Angriffen betroffen?', 'a': 'Nach der KI-Sicherheitsstudie 2026 des BSI berichten 17 Prozent der Unternehmen von Cyberangriffen oder Betrugsversuchen mit KI in den vergangenen zwölf Monaten. Häufigste Methode sind hochrealistische Phishing-Mails.'},
  {'q': 'Was ist Prompt Injection?', 'a': 'Prompt Injection ist ein Angriff, bei dem ein Modell oder Agent Inhalte als Anweisung verarbeitet, die eigentlich Daten sind, etwa eine Webseite, eine E-Mail oder ein PDF. Der Angreifer braucht dafür keine Softwarelücke, sondern nur einen Kanal, über den der Agent fremde Inhalte liest.'},
  {'q': 'Ab wann gilt der Cyber Resilience Act vollständig?', 'a': 'Ab dem 11. Dezember 2027. Die Meldepflichten für aktiv ausgenutzte Schwachstellen und schwere Vorfälle gelten bereits seit dem 11. September 2026, die Regeln für notifizierte Stellen seit dem 11. Juni 2026.'},
  {'q': 'Sind KI-Agenten schon weit verbreitet?', 'a': 'Nein. Nur 5 Prozent der Unternehmen, die KI nutzen, setzen autonome Agenten ein, weitere 8 Prozent planen es. In Großunternehmen ist die Verbreitung höher: 71 Prozent haben laut einer CISO-Umfrage Agenten mit Zugriff auf geschäftskritische Systeme, aber nur 16 Prozent regeln diesen Zugriff wirksam.'},
  {'q': 'Was ändert sich durch NIS2 für KI-Anwendungen?', 'a': 'KI-Anwendungen fallen nicht automatisch unter NIS2, aber sie gehören zur Risikoanalyse und zum Incident-Management einer betroffenen Einrichtung. Ein durch Prompt Injection ausgelöster Vorfall ist ein meldepflichtiger Sicherheitsvorfall, wenn die Einrichtung im Anwendungsbereich liegt.'},
  {'q': 'Hilft die KI-Verordnung gegen Deepfakes?', 'a': 'Sie verpflichtet seit dem 2. August 2026 zur Offenlegung von Deepfakes und verbietet seit dem 2. Dezember 2026 Systeme zur Erzeugung nicht einvernehmlicher intimer Darstellungen. Gegen Betrug mit Stimmklonen helfen vor allem organisatorische Kontrollen wie Rückruf und Vier-Augen-Prinzip.'},
 ],
 'sources': [
  {'title': 'KI-Sicherheitsstudie 2026: Wie Unternehmen in Deutschland Künstliche Intelligenz nutzen und absichern', 'publisher': 'BSI', 'date': '2026', 'url': 'https://www.bsi.bund.de/SharedDocs/Downloads/DE/BSI/KI/KI-Sicherheitsstudie-2026.pdf?__blob=publicationFile&v=5'},
  {'title': 'KI-Omnibus: Was seit dem 2. Dezember 2026 für Unternehmen gilt', 'publisher': 'Heuking Kühn Lüer Wojtek', 'date': '9. Dezember 2026', 'url': 'https://www.heuking.de/de/news-events/newsletter-fachbeitraege/artikel/ki-omnibus-was-seit-dem-2-dezember-2026-fuer-unternehmen-gilt-1.html'},
  {'title': 'Verordnung (EU) 2024/2847 (Cyber Resilience Act), Art. 12', 'publisher': 'EUR-Lex', 'date': '2024', 'url': 'https://eur-lex.europa.eu/eli/reg/2024/2847/oj?locale=de'},
  {'title': 'KI-Sicherheit 2026: Sophos AI Security Report', 'publisher': 'Sophos', 'date': '2026', 'url': 'https://assets.sophos.com/X24WTUEQ/at/5mwmbs8krsgg7w93n7zwcqx/sophos-AI-security-report-2026-de.pdf'},
  {'title': 'SearchLeak in Microsoft 365 Copilot: ein Link genügt für den Datenabfluss', 'publisher': 'SecurityToday', 'date': '17. Juni 2026', 'url': 'https://www.securitytoday.de/2026/06/17/searchleak-microsoft-365-copilot-parameter-injection-datenleck/'},
  {'title': 'Cyber Resilience Act: Meldepflicht startet', 'publisher': 'BSI', 'date': '11. September 2026', 'url': 'https://www.bsi.bund.de/DE/Service-Navi/Presse/Pressemitteilungen/Presse2026/260911_CRA_Meldepflicht_Schwachstellen.html'},
  {'title': 'The Landscape of Prompt Injection Threats in LLM Agents: From Taxonomy to Analysis', 'publisher': 'arXiv', 'date': '2026', 'url': 'https://arxiv.org/pdf/2602.10453.pdf'},
  {'title': 'Prompt-Injection Cascades in a Multi-Agent Enterprise: A Forensic Study', 'publisher': 'Zenodo', 'date': 'Juni 2026', 'url': 'https://doi.org/10.5281/zenodo.21428132'},
  {'title': 'Bundeslagebild Cybercrime 2025', 'publisher': 'Bundeskriminalamt', 'date': '15. Mai 2026', 'url': 'https://www.bka.de/SharedDocs/Downloads/DE/Publikationen/JahresberichteUndLagebilder/Cybercrime/cybercrimeBundeslagebild2025.html'},
  {'title': 'Ein Jahr NIS-2-Umsetzung: Meilenstein auf dem Weg zur resilienten Cybernation Deutschland', 'publisher': 'BSI', 'date': '4. Dezember 2026', 'url': 'https://www.bsi.bund.de/DE/Service-Navi/Presse/Pressemitteilungen/Presse2026/261204_NIS2_resiliente-Cybernation.html'},
 ],
 'related': ['eu-ai-act-2027-fahrplan', 'ki-governance-2027', 'ki-betriebsrat-2027', 'ki-datenschutz-2027', 'ki-trends-2027'],
 'card_kind': 'Sicherheit',
 'card_title': 'KI-Sicherheit 2027',
 'card_text': 'Agenten, Prompt Injection, CRA: was 2027 greift.',
}]
