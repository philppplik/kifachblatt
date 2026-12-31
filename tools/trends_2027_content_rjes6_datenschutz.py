# -*- coding: utf-8 -*-
"""KI 2027, Strang Recht: Datenschutz in der KI-Praxis."""

PAGES = [{
 'slug': 'ki-datenschutz-2027',
 'title': 'KI und Datenschutz 2027: Was Aufsichtsbehörden in der Praxis verlangen',
 'kicker': 'Recht · KI 2027',
 'section': 'Recht',
 'dek': 'Die KI-Verordnung lässt die DSGVO unberührt. Was 2027 im Alltag zählt: Rechtsgrundlage, Auftragsverarbeitung, automatisierte Entscheidungen, Datenschutz-Folgenabschätzung, Beschäftigtendaten. Und ein Digital Omnibus, der noch nicht beschlossen ist.',
 'keywords': 'KI Datenschutz 2027, DSGVO KI, Auftragsverarbeitung KI, Art 22 DSGVO KI, Datenschutz-Folgenabschätzung KI, Digital Omnibus DSGVO',
 'minutes': 15,
 'hero_alt': 'Symbolbild: ein Aktenordner mit Schloss, daneben ein Rechenblatt mit Datenfeldern.',
 'hero_caption': 'Eigene Grafik (Redaktion). Die DSGVO gilt für jede KI-Anwendung, auch für die ohne Hochrisiko-Status.',
 'answer': '''<p>Für fast alle Unternehmen ist die DSGVO der wichtigere Rahmen, nicht die KI-Verordnung. Das gilt auch nach dem KI-Omnibus: Die KI-Verordnung lässt das Datenschutzrecht ausdrücklich unberührt, und die meisten KI-Anwendungen im Betrieb sind keine Hochrisiko-Systeme <sup class="cr"><a href="#q1">[1]</a></sup>. Wer 2027 eine KI einführt, braucht deshalb zuerst eine Antwort auf vier Fragen: Welche personenbezogenen Daten gehen in das System, auf welcher Rechtsgrundlage, wer ist Verantwortlicher, und wie werden die Rechte der Betroffenen erfüllt.</p>''',
 'tldr': [
  'Jede Eingabe personenbezogener Daten in ein KI-System ist eine Verarbeitung und braucht Zweck und Rechtsgrundlage <sup class="cr"><a href="#q1">[1]</a></sup>.',
  'Ob der Anbieter Auftragsverarbeiter oder eigener Verantwortlicher ist, entscheidet über die Zulässigkeit der Übermittlung <sup class="cr"><a href="#q1">[1]</a></sup>.',
  'Art. 22 DSGVO verbietet automatisierte Einzelentscheidungen nicht, verlangt aber eine echte menschliche Prüfung <sup class="cr"><a href="#q2">[2]</a></sup>.',
  'Die Datenschutzkonferenz hat 2024 eine Orientierungshilfe zu KI und 2025 eine zu technischen und organisatorischen Maßnahmen veröffentlicht <sup class="cr"><a href="#q3">[3]</a></sup>.',
  'Der Digital Omnibus zur DSGVO ist noch nicht beschlossen: Der Rat hat sein Mandat am 21. Oktober 2026 gebilligt, das Parlament soll im Frühjahr 2027 folgen <sup class="cr"><a href="#q7">[7]</a></sup>.',
 ],
 'sections': [
  {'id': 'rahmen', 'h2': 'Zwei Regelwerke, eine Frage', 'html': '''
<p>Die KI-Verordnung und die DSGVO regeln unterschiedliche Dinge. Die KI-Verordnung regelt Produkte und deren Risiken: Welche Anforderungen ein System erfüllen muss, welche Pflichten Anbieter und Betreiber haben, welche Praktiken verboten sind. Die DSGVO regelt die Verarbeitung personenbezogener Daten: ob man Daten überhaupt verarbeiten darf und wie.</p>
<p>Für die Praxis heißt das: Ein System kann nach der KI-Verordnung völlig unproblematisch sein und trotzdem datenschutzrechtlich unzulässig. Ein Textgenerator ohne Hochrisiko-Einstufung, in den Beschäftigte Kundendaten kopieren, ist kein KI-Problem, sondern ein Datenschutzproblem. Umgekehrt kann ein datenschutzrechtlich sauberes System die Anforderungen der KI-Verordnung verletzen, etwa wenn die Transparenzpflichten nicht erfüllt sind.</p>
<p>Die Datenschutzkonferenz hat dazu zwei Orientierungshilfen veröffentlicht: im Mai 2024 eine zu KI und Datenschutz und im Juni 2025 eine zu technischen und organisatorischen Maßnahmen bei Entwicklung und Betrieb von KI-Systemen <sup class="cr"><a href="#q3">[3]</a></sup>. Beide sind nicht bindend, geben aber die Auffassung der Aufsichtsbehörden wieder und sind damit der praktische Maßstab für Prüfungen.</p>
'''},
  {'id': 'eingaben', 'h2': 'Welche Daten dürfen in ein KI-System', 'html': '''
<p>Die erste Frage im Alltag lautet nicht, welches Modell, sondern welche Daten. Jede Eingabe personenbezogener Daten, sei es im Prompt oder durch das Hochladen eines Dokuments, ist eine Verarbeitung. Sie braucht einen festgelegten Zweck und eine Rechtsgrundlage nach Art. 6 DSGVO <sup class="cr"><a href="#q1">[1]</a></sup>.</p>
<p>Ein berechtigtes Interesse nach Art. 6 Abs. 1 lit. f DSGVO kann tragen, hängt aber vom Einzelfall ab: Welche Daten sind betroffen, wie ist die Anwendung ausgestaltet, welche Erwartungen haben die Betroffenen? Besondere Kategorien wie Gesundheitsdaten oder Angaben zur Gewerkschaftszugehörigkeit dürfen nur unter den engen Voraussetzungen des Art. 9 verarbeitet werden. Für Beschäftigtendaten gilt zusätzlich § 26 BDSG.</p>
<p>Dazu kommt ein Punkt, der nicht im Datenschutzrecht steht, aber genauso teuer wird: Geschäftsgeheimnisse. Ein Vertragsentwurf, eine Kalkulation oder ein Quellcode, der in ein externes Modell kopiert wird, ist nicht nur ein Datenschutzthema, sondern ein Vertraulichkeitsthema. Wo der Zweck auch mit anonymisierten oder pseudonymisierten Daten erreicht werden kann, ist das die vorzugswürdige Variante <sup class="cr"><a href="#q1">[1]</a></sup>.</p>
<p>Praktisch hat sich eine Drei-Klassen-Regel bewährt: Daten, die eingegeben werden dürfen; Daten, die nur in freigegebene Unternehmenssysteme dürfen; Daten, die nirgends eingegeben werden. Diese Regel gehört in die KI-Richtlinie, nicht in eine E-Mail an das Team.</p>
'''},
  {'id': 'anbieter', 'h2': 'Der Anbieter entscheidet über die Zulässigkeit', 'html': '''
<p>Die zweite Frage betrifft den Anbieter. Verarbeitet er die eingegebenen Daten ausschließlich im Auftrag des Unternehmens, ist er Auftragsverarbeiter und es braucht einen Vertrag nach Art. 28 DSGVO. Nutzt er die Daten auch für eigene Zwecke, insbesondere zum Training oder zur Verbesserung seiner Modelle, ist er insoweit selbst Verantwortlicher. Dann braucht die Weitergabe an ihn eine eigene Rechtsgrundlage, die sich in der Praxis nur schwer begründen lässt <sup class="cr"><a href="#q1">[1]</a></sup>.</p>
<p>Daraus folgen drei Prüfpunkte für jede Beschaffung. Erstens: Ist vertraglich ausgeschlossen, dass Eingaben zu Trainingszwecken genutzt werden? Zweitens: Wie lange werden Eingaben gespeichert, und ist die Speicherdauer auf das für die Leistung Erforderliche begrenzt? Drittens: Kann der Anbieter angemessene technische und organisatorische Maßnahmen nach Art. 32 nachweisen, etwa Verschlüsselung, Zugriffsbeschränkungen und Mandantentrennung?</p>
<p>Bei Verarbeitung außerhalb der EU kommen die Anforderungen an Drittlandübermittlungen nach Kapitel V DSGVO hinzu. Frei zugängliche Verbraucherversionen erfüllen diese Anforderungen häufig nicht und sind für die dienstliche Nutzung deshalb regelmäßig ungeeignet <sup class="cr"><a href="#q1">[1]</a></sup>. Die Datenschutzkonferenz empfiehlt zusätzlich, KI nur über dienstliche Konten und Geräte zu nutzen, damit beim Anbieter keine Profile einzelner Beschäftigter entstehen.</p>
'''},
  {'id': 'art22', 'h2': 'Automatisierte Entscheidungen: Art. 22 in der Praxis', 'html': '''
<p>Art. 22 DSGVO ist die Vorschrift, die in KI-Projekten am häufigsten falsch gelesen wird. Sie verbietet automatisierte Einzelentscheidungen nicht. Sie verlangt, dass eine Entscheidung mit rechtlicher oder ähnlich erheblicher Wirkung nicht ausschließlich auf eine automatisierte Verarbeitung gestützt wird, sofern nicht eine der Ausnahmen greift, etwa ausdrückliche Einwilligung oder Vertragserfüllung.</p>
<p>Entscheidend ist die Frage, was eine menschliche Beteiligung ist. Nach Auffassung der Datenschutzkonferenz genügt eine formale Beteiligung nicht, bei der eine Person das Ergebnis ungeprüft übernimmt <sup class="cr"><a href="#q1">[1]</a></sup>. Der Mensch muss die Möglichkeit haben, das Ergebnis zu verstehen, zu hinterfragen und zu ändern. Wer eine KI-Bewertung nur mit einem Klick bestätigt, hat keine menschliche Entscheidung, sondern eine Unterschrift.</p>
<p>Für die Praxis bedeutet das drei Anforderungen an das Systemdesign: Die Gründe für ein Ergebnis müssen sichtbar sein, die Prüfperson muss über die nötigen Informationen verfügen, und die Abweichung muss technisch möglich und dokumentiert sein. Ein Bewerber- oder Kreditscoring, bei dem der Sachbearbeiter nur „genehmigen" klicken kann, ist keine zulässige Konstruktion.</p>
<p>Dazu kommen die Informationspflichten nach Art. 13 und 14 DSGVO. Betroffene müssen über den Einsatz von KI informiert werden, und ihre Rechte auf Auskunft, Berichtigung und Löschung müssen auch bei KI-gestützten Verarbeitungen umsetzbar bleiben. Ein Modell, dessen Ausgaben sich nicht rekonstruieren lassen, macht die Auskunft schwer, nicht unmöglich.</p>
'''},
  {'id': 'dsfa', 'h2': 'Wann eine Datenschutz-Folgenabschätzung nötig ist', 'html': '''
<p>Eine Datenschutz-Folgenabschätzung nach Art. 35 DSGVO ist bei Verarbeitungen mit hohem Risiko für die Rechte und Freiheiten natürlicher Personen erforderlich. Bei KI ist das häufiger der Fall, als viele annehmen: umfangreiche Verarbeitung, Bewertung persönlicher Aspekte, systematische Überwachung, Verarbeitung besonderer Kategorien oder von Daten schutzbedürftiger Personen.</p>
<p>Wer KI im Personalbereich einsetzt, kommt an der Frage kaum vorbei. Auch der Einsatz gegenüber Beschäftigten dürfte regelmäßig eine Folgenabschätzung erforderlich machen <sup class="cr"><a href="#q1">[1]</a></sup>. Für Schulen und Kitas gilt dasselbe mit Kindern als betroffener Gruppe.</p>
<p>Inhaltlich hat die Datenschutzkonferenz mit der Orientierungshilfe zu technischen und organisatorischen Maßnahmen einen Baukasten geliefert: Pseudonymisierung, Verschlüsselung, Zugriffskontrolle, Trennung von Trainings- und Betriebsdaten, Protokollierung, Löschkonzept <sup class="cr"><a href="#q3">[3]</a></sup>. Wichtig ist die Verknüpfung mit der KI-Verordnung: Wer die technische Dokumentation für ein Hochrisiko-System nach Anhang III erstellt, hat weite Teile der Folgenabschätzung bereits vorliegen. Zwei Dokumente, ein Aufwand.</p>
'''},
  {'id': 'beschaeftigte', 'h2': 'Beschäftigte: der politischste Teil', 'html': '''
<p>Beschäftigtendaten sind der Bereich, in dem KI am häufigsten auf Widerstand stößt, und der Bereich, in dem die Rechtslage am unklarsten ist. Ein eigenes Beschäftigtendatenschutzgesetz gibt es weiterhin nicht; die Verarbeitung richtet sich nach DSGVO und § 26 BDSG <sup class="cr"><a href="#q6">[6]</a></sup>. Der Europäische Gerichtshof hat 2023 entschieden, dass eine nationale Vorschrift nur dann spezifischer im Sinne von Art. 88 DSGVO ist, wenn sie mehr regelt als die DSGVO selbst. Das stellt die Reichweite von § 26 BDSG infrage.</p>
<p>Für die Praxis heißt das: Wer KI im Personalbereich einsetzt, sollte nicht nur eine Rechtsgrundlage benennen, sondern die Erforderlichkeit begründen können. Ein System, das Bewerbungen sortiert, muss erklären, warum eine Sortierung nötig ist und warum ein milderes Mittel nicht reicht.</p>
<p>Hinzu kommt die Mitbestimmung. Der Betriebsrat hat bei überwachungsgeeigneten Systemen ein erzwingbares Mitbestimmungsrecht nach § 87 Abs. 1 Nr. 6 BetrVG, und die KI-Verordnung verlangt ab Dezember 2027 zusätzlich die Information der Arbeitnehmervertretung vor Inbetriebnahme eines Hochrisiko-Systems. Datenschutz und Mitbestimmung sind also zwei Verfahren, die parallel laufen und sich gegenseitig informieren sollten.</p>
'''},
  {'id': 'omnibus', 'h2': 'Der Digital Omnibus: was kommt, was noch nicht gilt', 'html': '''
<p>Die Europäische Kommission will die DSGVO an mehreren Stellen ändern. Ein Kernpunkt betrifft KI direkt: Das Training mit personenbezogenen Daten soll ausdrücklich auf das berechtigte Interesse gestützt werden können, also ohne Einwilligung. Weitere Punkte betreffen die Meldung von Datenpannen, Cookies und missbräuchliche Anträge <sup class="cr"><a href="#q7">[7]</a></sup>.</p>
<p>Der Stand am Jahreswechsel: Der Rat hat am 21. Oktober 2026 sein Verhandlungsmandat gebilligt und dabei den Vorschlag der Kommission an wichtigen Stellen geändert. Das Europäische Parlament hat seine Position noch nicht festgelegt; nach dem Fortschrittsbericht der Ratspräsidentschaft vom 11. Dezember 2026 wird sein Verhandlungsmandat im Frühjahr 2027 erwartet. Die Trilog-Verhandlungen haben noch nicht begonnen <sup class="cr"><a href="#q7">[7]</a></sup>.</p>
<p>Für Unternehmen heißt das: Nichts davon ist heute Recht. Wer Prozesse auf die geplante Erleichterung stützt, baut auf eine Verordnung, die es nicht gibt. Sinnvoll ist eine andere Strategie: die heutige Rechtslage sauber erfüllen und die geplante Änderung als Option in der Schublade halten. Wenn der Omnibus kommt, ist die Umstellung ein Dokument, kein Projekt.</p>
'''},
  {'id': 'was-tun', 'h2': 'Was 2027 auf der Datenschutz-Agenda steht', 'html': '''
<ul class="check">
<li><b>Verzeichnis der KI-Anwendungen:</b> Welche Anwendungen sind im Einsatz, welche Daten verarbeiten sie, wer ist Verantwortlicher, gibt es einen Auftragsverarbeitungsvertrag?</li>
<li><b>Drei-Klassen-Regel für Eingaben:</b> erlaubt, nur in Unternehmenssysteme, nie. Schriftlich, mit Beispielen.</li>
<li><b>Anbieterprüfung standardisieren:</b> Training ausgeschlossen, Speicherdauer begrenzt, TOM nach Art. 32, Drittlandübermittlung geklärt.</li>
<li><b>Art. 22 prüfen:</b> Welche Entscheidungen trifft das System vor, und ist die menschliche Prüfung echt oder nur ein Klick?</li>
<li><b>Folgenabschätzung nachholen:</b> Für Anwendungen mit hohem Risiko, besonders im Personalbereich und bei Kindern.</li>
<li><b>Beschäftigte informieren:</b> Welche Werkzeuge sind freigegeben, was passiert mit den Daten, an wen wendet man sich bei Problemen?</li>
<li><b>Dokumentation verknüpfen:</b> Was für die KI-Verordnung entsteht, auch für die DSGVO nutzen, und umgekehrt.</li>
</ul>
<p>Der Aufwand ist überschaubar, wenn er systematisch betrieben wird. Er ist es nicht, wenn jede Abteilung ihr eigenes Werkzeug einführt und die Rechtsabteilung hinterher aufräumt. Genau das ist 2026 in vielen Betrieben passiert, und 2027 wird es teurer.</p>
'''},
  {'id': 'aufsicht', 'h2': 'Wie eine Prüfung abläuft', 'html': '''
<p>Datenschutzaufsicht prüft selten das Modell. Sie prüft den Prozess. In einer typischen Prüfung zu einer KI-Anwendung fragt die Behörde in dieser Reihenfolge:</p>
<ul class="check">
<li><b>Verzeichnis und Zweck:</b> Welche Verarbeitung, welcher Zweck, welche Datenkategorien, welche Betroffenen?</li>
<li><b>Rechtsgrundlage:</b> Art. 6 DSGVO, bei besonderen Kategorien Art. 9, bei Beschäftigten zusätzlich § 26 BDSG.</li>
<li><b>Rollen:</b> Wer ist Verantwortlicher, wer Auftragsverarbeiter, gibt es einen Vertrag nach Art. 28?</li>
<li><b>Drittland:</b> Wo wird verarbeitet, gibt es eine Übermittlung, welche Garantien?</li>
<li><b>Betroffenenrechte:</b> Wie werden Auskunft, Berichtigung und Löschung erfüllt, wie wird über den Einsatz informiert?</li>
<li><b>Risiko:</b> Wurde eine Datenschutz-Folgenabschätzung durchgeführt, welche Maßnahmen wurden daraus abgeleitet?</li>
<li><b>Kontrolle:</b> Wer prüft die Ausgaben, wer darf eingreifen, wird das dokumentiert?</li>
</ul>
<p>Wer diese sieben Punkte für jede Anwendung beantworten kann, hat die Prüfung im Wesentlichen bestanden. Wer sie nur für die Anwendungen beantworten kann, die die IT eingekauft hat, hat ein Problem: Die Schatten-KI taucht in keiner dieser Antworten auf.</p>
<p>Der Bußgeldrahmen nach Art. 83 DSGVO liegt bei bis zu 20 Millionen Euro oder 4 Prozent des weltweiten Jahresumsatzes für Verstöße gegen grundlegende Pflichten. In der Praxis ist die Dokumentation der entscheidende Faktor: Bei vergleichbarem Verstoß unterscheiden sich Bußgelder deutlich danach, ob ein Unternehmen die Anforderungen nachweisbar umgesetzt hat.</p>
'''},
  {'id': 'richtlinie', 'h2': 'Die KI-Richtlinie als Anker', 'html': '''
<p>Fast alle Pflichten aus DSGVO und KI-Verordnung laufen an derselben Stelle zusammen: einer internen Regel, die festhält, was erlaubt ist. Der Nutzen ist nicht die Regel selbst, sondern die Entscheidung, die zu ihr führt.</p>
<p>Eine brauchbare KI-Richtlinie beantwortet fünf Fragen. Welche Anwendungen sind freigegeben, und wer entscheidet über neue? Welche Daten dürfen eingegeben werden, welche nur in Unternehmenssysteme, welche nie? Wie wird gekennzeichnet, was von einem Modell stammt? Wer prüft Ergebnisse, und wie wird das dokumentiert? An wen wendet man sich bei Fehlern oder Bedenken?</p>
<p>Der häufigste Fehler ist eine Richtlinie, die nur Verbote enthält. Sie wird umgangen, weil die Beschäftigten für ihre Arbeit eine Lösung brauchen. Der zweite häufigste Fehler ist eine Richtlinie ohne Anlage: Ohne die Liste der freigegebenen Systeme weiß niemand, ob das Tool, das gerade hilft, erlaubt ist.</p>
<p>Für 2027 kommt ein dritter Punkt hinzu: Die Richtlinie sollte die Pflichten aus der KI-Verordnung nicht wiederholen, sondern auf sie verweisen und die internen Zuständigkeiten festlegen. Wer für die Einstufung zuständig ist, wer für die technische Dokumentation, wer für die Information der Beschäftigten. Eine Richtlinie, die nur Paragrafen zitiert, hilft im Zweifel niemandem.</p>
'''},
  {'id': 'offen', 'h2': 'Was offen bleibt', 'html': '''
<p>Drei Fragen sind ungeklärt. Erstens die Rechtsgrundlage für das Training mit öffentlich zugänglichen Daten: Die Aufsichtsbehörden haben dazu unterschiedliche Positionen, und der Digital Omnibus würde die Frage politisch entscheiden. Zweitens das Beschäftigtendatenschutzgesetz, das seit Jahren angekündigt wird und frühestens 2027 wirksam werden dürfte. Drittens die Frage, wie Auskunftsansprüche bei Modellen erfüllt werden, deren Ausgaben sich nicht im Sinne einer Datenkopie rekonstruieren lassen.</p>
<p>Für die Praxis bleibt es dabei: Die DSGVO ist kein Hindernis für KI, sondern die Frage, die man vorher beantworten muss. Wer sie beantwortet, hat später weniger Streit. Wer sie ignoriert, hat später ein Verfahren.</p>
'''},
 ],
 'faq': [
  {'q': 'Gilt die DSGVO auch für KI-Anwendungen, die nicht unter die KI-Verordnung fallen?', 'a': 'Ja. Die DSGVO gilt für jede Verarbeitung personenbezogener Daten, unabhängig davon, ob das System nach der KI-Verordnung als Hochrisiko eingestuft ist. Für die meisten Anwendungen im Betrieb ist die DSGVO deshalb der wichtigere Rahmen.'},
  {'q': 'Brauche ich für ChatGPT im Unternehmen einen Auftragsverarbeitungsvertrag?', 'a': 'Ja, wenn der Anbieter die Eingaben ausschließlich im Auftrag verarbeitet. Nutzt er sie auch für eigene Zwecke wie Training, ist er insoweit selbst Verantwortlicher, und die Weitergabe braucht eine eigene Rechtsgrundlage. Ein Vertrag, der Training ausschließt, ist deshalb Standardanforderung.'},
  {'q': 'Wann ist eine Datenschutz-Folgenabschätzung bei KI nötig?', 'a': 'Bei hohem Risiko für die Rechte und Freiheiten Betroffener, etwa bei umfangreicher Verarbeitung, Bewertung persönlicher Aspekte, systematischer Überwachung, besonderen Datenkategorien oder betroffenen Kindern. Im Personalbereich ist sie regelmäßig erforderlich.'},
  {'q': 'Was bedeutet Art. 22 DSGVO für KI-Entscheidungen?', 'a': 'Entscheidungen mit rechtlicher oder ähnlich erheblicher Wirkung dürfen nicht ausschließlich automatisiert erfolgen, außer bei eng definierten Ausnahmen. Die menschliche Beteiligung muss echt sein: Die Person muss das Ergebnis verstehen, hinterfragen und ändern können.'},
  {'q': 'Ist der Digital Omnibus schon in Kraft?', 'a': 'Nein. Der Rat hat am 21. Oktober 2026 sein Verhandlungsmandat gebilligt, das Europäische Parlament soll im Frühjahr 2027 folgen. Die Trilog-Verhandlungen haben noch nicht begonnen. Bis dahin gilt die aktuelle DSGVO.'},
  {'q': 'Gibt es 2027 ein Beschäftigtendatenschutzgesetz?', 'a': 'Offen. Ein eigenes Gesetz gibt es bis Dezember 2026 nicht; ein neuer Anlauf läuft, mit einem Inkrafttreten wird frühestens 2027 gerechnet. Bis dahin gelten DSGVO und § 26 BDSG, dessen Reichweite nach dem EuGH-Urteil C-34/21 umstritten ist.'},
 ],
 'sources': [
  {'title': 'KI-Omnibus: Was seit dem 2. Dezember 2026 für Unternehmen gilt', 'publisher': 'Heuking Kühn Lüer Wojtek', 'date': '9. Dezember 2026', 'url': 'https://www.heuking.de/de/news-events/newsletter-fachbeitraege/artikel/ki-omnibus-was-seit-dem-2-dezember-2026-fuer-unternehmen-gilt-1.html'},
  {'title': 'Verordnung (EU) 2016/679 (DSGVO), Art. 22', 'publisher': 'EUR-Lex', 'date': '2016', 'url': 'https://eur-lex.europa.eu/eli/reg/2016/679/oj?locale=DE'},
  {'title': 'Orientierungshilfe: Künstliche Intelligenz und Datenschutz', 'publisher': 'Datenschutzkonferenz', 'date': '6. Mai 2024', 'url': 'https://www.datenschutzkonferenz-online.de/media/oh/20240506_DSK_Orientierungshilfe_KI_und_Datenschutz.pdf'},
  {'title': 'Orientierungshilfe zu technischen und organisatorischen Maßnahmen bei Entwicklung und Betrieb von KI-Systemen', 'publisher': 'Datenschutzkonferenz', 'date': 'Juni 2025', 'url': 'https://www.datenschutzkonferenz-online.de/media/oh/DSK-OH_KI-Systeme.pdf'},
  {'title': 'Orientierungshilfe: Datenschutz bei KI-Projekten in der bayerischen Verwaltung', 'publisher': 'Bayerisches Landesamt für Datenschutzaufsicht', 'date': '1. März 2026', 'url': 'https://datenschutz-bayern.de/ki/OH_KI.pdf'},
  {'title': 'Beschäftigtendatenschutz: Regeln für Arbeitgeber, § 26 BDSG', 'publisher': 'CUPA Advisory', 'date': '17. Dezember 2026', 'url': 'https://www.cupadvisory.de/wissen/beschaeftigtendatenschutz'},
  {'title': 'Digital Omnibus: Verhandlungsmandat des Rates vom 21. Oktober 2026', 'publisher': 'datapacts', 'date': 'Oktober 2026', 'url': 'https://datapacts.com/de/news/omnibus-council-mandate/'},
  {'title': 'KI-Sicherheitsstudie 2026', 'publisher': 'BSI', 'date': '2026', 'url': 'https://www.bsi.bund.de/SharedDocs/Downloads/DE/BSI/KI/KI-Sicherheitsstudie-2026.pdf?__blob=publicationFile&v=5'},
 ],
 'related': ['eu-ai-act-2027-fahrplan', 'ki-betriebsrat-2027', 'ki-richtlinie-vorlage', 'ki-governance-2027', 'ki-datenqualitaet-2027'],
 'card_kind': 'Recht',
 'card_title': 'KI und Datenschutz 2027',
 'card_text': 'Rechtsgrundlage, Art. 22, DSFA: was die Aufsicht verlangt.',
}]
