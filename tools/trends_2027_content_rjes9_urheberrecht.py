# -*- coding: utf-8 -*-
"""KI 2027, Strang Recht: Urheberrecht und Training."""

PAGES = [{
 'slug': 'ki-urheberrecht-2027',
 'title': 'KI und Urheberrecht 2027: Was nach den GEMA-Urteilen gilt',
 'kicker': 'Recht · KI 2027',
 'section': 'Recht',
 'dek': 'Zwei Münchener Urteile gegen OpenAI und SUNO, ein Hamburger Forschungssieg für LAION und ein britisches Nein zu Getty: Wo das Training mit geschützten Werken 2027 steht, was die KI-Verordnung verlangt und was Unternehmen dokumentieren müssen.',
 'keywords': 'KI Urheberrecht 2027, GEMA OpenAI Urteil, GEMA Suno Urteil, Text und Data Mining 44b UrhG, Trainingsdaten Lizenz, AI Act Art 53 Urheberrecht',
 'minutes': 16,
 'hero_alt': 'Symbolbild: ein Stapel Notenblätter, aus dem eine Datenkette in ein Rechenzentrum führt.',
 'hero_caption': 'Eigene Grafik (Redaktion). Die Frage ist nicht mehr, ob trainiert wurde, sondern ob es erlaubt war.',
 'answer': '''<p>Das Landgericht München I hat am 11. November 2025 im Verfahren GEMA gegen OpenAI entschieden, dass die Memorisierung von Liedtexten in einem Sprachmodell eine Vervielfältigung ist und nicht von der Schranke für Text- und Data-Mining gedeckt wird; das Urteil ist nicht rechtskräftig <sup class="cr"><a href="#q1">[1]</a></sup>. Am 31. Juli 2026 hat dieselbe Kammer im Verfahren gegen SUNO entschieden, dass Training, Speicherung und Wiedergabe von GEMA-Werken lizenzpflichtig sind <sup class="cr"><a href="#q2">[2]</a></sup>. Dem steht ein Hamburger Urteil gegenüber, das Trainingskopien für wissenschaftliche Forschung zulässt <sup class="cr"><a href="#q3">[3]</a></sup>, und ein britisches Urteil, das Modellgewichte nicht als Kopie der Trainingsbilder ansieht <sup class="cr"><a href="#q5">[5]</a></sup>. Ein einheitliches KI-Urheberrecht gibt es 2027 nicht, wohl aber klare Pflichten nach der KI-Verordnung.</p>''',
 'tldr': [
  'LG München I: Memorisierung im Modell ist eine Vervielfältigung, § 44b UrhG deckt sie nicht, Outputs sind dem Anbieter zuzurechnen (11.11.2025, nicht rechtskräftig) <sup class="cr"><a href="#q1">[1]</a></sup>.',
  'LG München I: Training, Speicherung und Wiedergabe von GEMA-Werken durch SUNO sind lizenzpflichtig (31.7.2026) <sup class="cr"><a href="#q2">[2]</a></sup>.',
  'LG Hamburg und OLG Hamburg: Trainingskopien für wissenschaftliche Forschung sind nach § 60d UrhG zulässig <sup class="cr"><a href="#q3">[3]</a></sup>.',
  'High Court London: Modellgewichte sind keine Kopie der Trainingsbilder; die Trainingsfrage blieb dort unentschieden <sup class="cr"><a href="#q5">[5]</a></sup>.',
  'KI-Verordnung: Anbieter von Basismodellen brauchen eine Urheberrechtspolitik und müssen die Trainingsinhalte nach dem verbindlichen Muster zusammenfassen (Art. 53 Abs. 1 lit. c und d) <sup class="cr"><a href="#q6">[6]</a></sup>.',
 ],
 'sections': [
  {'id': 'lage', 'h2': 'Wo die Rechtslage am Jahreswechsel steht', 'html': '''
<p>Die Frage, ob das Training generativer Modelle mit geschützten Werken erlaubt ist, wird seit Jahren prozessiert. 2026 hat sie erstmals belastbare Konturen bekommen, allerdings uneinheitliche. Vier Verfahren bestimmen das Bild.</p>
<div class="table-scroll"><table class="data" style="min-width:560px"><caption>Vier Entscheidungen, vier Aussagen</caption><thead><tr><th scope="col">Entscheidung</th><th scope="col">Kern</th><th scope="col">Status</th></tr></thead><tbody>
<tr><td>LG München I, 11.11.2025, 42 O 14139/24 (GEMA/OpenAI)</td><td>Memorisierung ist Vervielfältigung; TDM-Schranke greift nicht; Outputs dem Anbieter zuzurechnen</td><td>nicht rechtskräftig, Berufung OLG München</td></tr>
<tr><td>LG München I, 31.7.2026, 42 O 763/25 (GEMA/SUNO)</td><td>Training, Speicherung und Wiedergabe lizenzpflichtig</td><td>Berufung möglich, noch nicht rechtskräftig</td></tr>
<tr><td>LG Hamburg, 27.9.2024, 310 O 227/23; OLG Hamburg 10.12.2025</td><td>Trainingskopien für wissenschaftliche Forschung nach § 60d UrhG zulässig</td><td>Berufung zurückgewiesen</td></tr>
<tr><td>High Court London, 4.11.2025, [2025] EWHC 2863 (Ch)</td><td>Modellgewichte sind keine Kopie der Trainingsbilder</td><td>Berufung zugelassen</td></tr>
</tbody></table></div>
<p>Die Aussagen widersprechen sich nicht in jedem Punkt, aber sie beantworten unterschiedliche Fragen. München fragt, ob im Modell ein Werk verkörpert ist und ob der Output zurechenbar ist. Hamburg fragt, ob die Kopie für Forschung nötig war. London fragt, ob die Gewichtsdatei selbst eine Kopie ist. Wer aus einem der Urteile eine allgemeine Regel ableitet, überdehnt es.</p>
<p>Für die Praxis ist wichtig: Die Entscheidungen sind zivilrechtlich, sie gelten zwischen den Parteien, und keine von ihnen ist rechtskräftig. Was gilt, hängt 2027 weiterhin vom Einzelfall ab, vom Werk, vom Modell, vom Nachweis der Memorisierung und vom Verwendungszweck.</p>
'''},
  {'id': 'muenchen', 'h2': 'München I: Memorisierung als Vervielfältigung', 'html': '''
<p>Das Urteil vom 11. November 2025 ist der wichtigste deutsche Beitrag zur Debatte. Die GEMA klagte als Verwertungsgesellschaft für neun Liedtexte, darunter bekannte deutsche Schlager und Kinderlieder. Sie trug vor, die Texte seien in den Modellen GPT-4 und GPT-4o memorisiert und würden auf einfache Anfragen hin in weiten Teilen originalgetreu ausgegeben <sup class="cr"><a href="#q1">[1]</a></sup>.</p>
<p>Die 42. Zivilkammer folgte dieser Linie in mehreren Schritten. Erstens: Eine Memorisierung liegt vor, wenn das Modell nicht nur Informationen aus den Trainingsdaten entnimmt, sondern sich in den Parametern eine vollständige Übernahme des Werks findet. Das Gericht stellte das durch einen Abgleich zwischen Originaltext und Output bei einfach gehaltenen Prompts fest und schloss Zufall wegen Länge und Komplexität der Texte aus.</p>
<p>Zweitens: Diese Speicherung ist eine Vervielfältigung nach § 16 UrhG und Art. 2 der InfoSoc-Richtlinie. Dass das Werk nur in Wahrscheinlichkeitswerten festgelegt ist, sei unerheblich; eine mittelbare Wahrnehmbarkeit mit technischen Hilfsmitteln genüge.</p>
<p>Drittens: Die Schranke für Text- und Data-Mining nach § 44b UrhG greift nicht. Sie deckt nach Auffassung der Kammer die vorbereitenden Kopien beim Zusammenstellen des Datenkorpus, nicht aber den Fall, dass Werke im Modell vervielfältigt werden. Die Prämisse der Schranke, dass nur Informationen ausgewertet werden und keine Verwertungsinteressen berührt sind, trage hier nicht. Eine analoge Anwendung lehnte das Gericht ab, weil das Risiko der Memorisierung allein aus der Sphäre des Anbieters stamme.</p>
<p>Viertens: Auch die Wiedergabe in den Outputs ist eine Vervielfältigung und ein öffentliches Zugänglichmachen, und sie ist dem Anbieter zuzurechnen, nicht dem Nutzer. Die Beklagten betrieben die Modelle, hätten die Trainingsdaten ausgewählt und die Architektur verantwortet; bei einfachen Prompts werde der konkrete Inhalt vom Modell generiert <sup class="cr"><a href="#q1">[1]</a></sup>.</p>
<p>Die Kammer hat den Ansprüchen auf Unterlassung, Auskunft und Schadensersatz im Wesentlichen stattgegeben und nur die Ansprüche wegen Verletzung des allgemeinen Persönlichkeitsrechts abgewiesen. Das Urteil ist nicht rechtskräftig; OpenAI hat Berufung zum Oberlandesgericht München eingelegt <sup class="cr"><a href="#q4">[4]</a></sup>. Bis zu einer Entscheidung dort ist die Rechtslage in Deutschland offen, aber die Argumentationslinie ist klar: Wer Werke so trainiert, dass sie reproduzierbar bleiben, braucht eine Lizenz oder eine tragfähige Schranke.</p>
'''},
  {'id': 'suno', 'h2': 'München II: SUNO und die Lizenzpflicht', 'html': '''
<p>Am 31. Juli 2026 hat dieselbe Kammer im Verfahren gegen SUNO entschieden, dass das Training mit Songs aus dem GEMA-Repertoire sowie deren Speicherung und Wiedergabe in Europa gegen deutsches und amerikanisches Urheberrecht verstoßen. SUNO hatte nach Angaben der GEMA eingeräumt, mit den Werken trainiert zu haben, aber eine Vergütungspflicht bestritten <sup class="cr"><a href="#q2">[2]</a></sup>.</p>
<p>Für die Praxis ist das Urteil aus zwei Gründen bedeutsam. Erstens beim Beweismaß: Die GEMA konnte dokumentieren, dass das System Inhalte speichert und ausgibt, die in Melodie, Harmonie und Rhythmus weitgehend mit den Originalen übereinstimmen. Das ist derselbe Ansatz wie im OpenAI-Verfahren, nur auf Audio übertragen.</p>
<p>Zweitens bei der Reichweite: Das Gericht hat die Lizenzpflicht nicht auf den Output beschränkt, sondern auf Training und Speicherung erstreckt. Damit wird die Musik-KI zum ersten Bereich, in dem ein deutsches Gericht die zentrale Frage der Branche bejaht hat, nämlich dass Training mit geschützten Werken vergütungspflichtig ist.</p>
<p>Ob das Urteil hält, ist offen. SUNO hat angekündigt, alle Optionen zu prüfen, einschließlich Rechtsmitteln <sup class="cr"><a href="#q2">[2]</a></sup>. Für 2027 heißt das: Wer ein Modell mit Musik, Text oder Bildern trainiert, sollte die Lizenzfrage nicht mehr als offene Rechtsfrage behandeln, sondern als Kostenfaktor, der eingeplant werden muss.</p>
'''},
  {'id': 'forschung', 'h2': 'Hamburg: die Forschungsausnahme', 'html': '''
<p>Dem Münchener Linie steht ein Hamburger Urteil gegenüber, das oft falsch zitiert wird. Das Landgericht Hamburg hat am 27. September 2024 im Verfahren eines Fotografen gegen den Verein LAION entschieden, dass die Vervielfältigung von Werken für Text- und Data-Mining zu wissenschaftlichen Zwecken durch eine nicht kommerzielle Forschungsorganisation nach § 60d UrhG zulässig ist <sup class="cr"><a href="#q3">[3]</a></sup>. Das Hanseatische Oberlandesgericht hat die Berufung am 10. Dezember 2025 zurückgewiesen <sup class="cr"><a href="#q3">[3]</a></sup>.</p>
<p>Die Entscheidung sagt damit nicht, dass kommerzielles Training erlaubt ist. Sie sagt, dass Forschung mit geschützten Werken unter den Voraussetzungen der Wissenschaftsschranke arbeiten darf. Der Unterschied ist für Unternehmen zentral: Wer ein Produkt entwickelt, ist keine Forschungsorganisation im Sinne der Norm, auch wenn er Forschung betreibt.</p>
<p>Für die Praxis der Schranken ist außerdem der Opt-out wichtig. § 44b Abs. 3 UrhG verlangt, dass Rechteinhaber die Nutzung für Text- und Data-Mining vorab in maschinenlesbarer Form vorbehalten. Wie dieser Vorbehalt rechtssicher erklärt wird, ist seit Jahren umstritten; das Bundesjustizministerium hat angekündigt, hier Klarheit zu schaffen <sup class="cr"><a href="#q7">[7]</a></sup>. Für Rechteinhaber ist das die praktischste Frage überhaupt: Ein Opt-out, der nicht gefunden wird, wirkt nicht.</p>
'''},
  {'id': 'london', 'h2': 'London: Modellgewichte sind keine Kopie', 'html': '''
<p>Der High Court in London hat am 4. November 2025 im Verfahren Getty Images gegen Stability AI entschieden, dass die Gewichte eines trainierten Modells keine Vervielfältigung der Trainingsfotografien darstellen. Beide Sachverständigenseiten stimmten darin überein, dass die Gewichtsdateien selbst keine Kopien der Bilder enthalten; ein Werk müsse zu irgendeinem Zeitpunkt tatsächlich kopiert, gespeichert oder verkörpert sein <sup class="cr"><a href="#q5">[5]</a></sup>.</p>
<p>Wichtig für die Einordnung ist der Verfahrensverlauf. Getty hatte die Ansprüche zum eigentlichen Trainingsprozess und zu den outputbezogenen Urheberrechts- und Datenbankrechtsansprüchen vor dem Urteil fallen gelassen, aus prozesstaktischen Gründen. Übrig blieben die sekundäre Verletzung durch die Bereitstellung der Gewichte und markenrechtliche Ansprüche wegen Wasserzeichen. Beim Markenrecht war Getty in sehr begrenztem Umfang erfolgreich: Das Gericht fand drei belegte Fälle in älteren Modellversionen. Die zentrale Frage, ob das Training selbst eine Verletzung ist, wurde in London nicht entschieden.</p>
<p>Für deutsche Unternehmen ist das Urteil deshalb nur begrenzt übertragbar. Es beruht auf einer anderen Rechtsordnung, einer anderen Prozesslage und auf der Annahme, dass das Training außerhalb des Vereinigten Königreichs stattfand. Es zeigt aber, wie unterschiedlich Gerichte dieselbe Technik bewerten, je nachdem, welche Frage sie gestellt bekommen.</p>
'''},
  {'id': 'aiact', 'h2': 'Was die KI-Verordnung verlangt', 'html': '''
<p>Unabhängig von den Urteilen hat der Gesetzgeber Pflichten geschaffen, die seit dem 2. August 2025 gelten. Anbieter von KI-Modellen mit allgemeinem Verwendungszweck müssen nach Art. 53 Abs. 1 lit. c eine Politik zur Einhaltung des Urheberrechts und verwandter Schutzrechte erstellen und aktuell halten, einschließlich der Beachtung von Vorbehalten nach § 44b Abs. 3 UrhG und Art. 4 der DSM-Richtlinie.</p>
<p>Praktisch bedeutsamer ist lit. d: Anbieter müssen eine hinreichend detaillierte Zusammenfassung der für das Training verwendeten Inhalte veröffentlichen, und zwar nach dem Muster, das die Kommission bereitgestellt hat. Die Nutzung dieses Musters ist verbindlich, nicht freiwillig <sup class="cr"><a href="#q6">[6]</a></sup>. Damit entsteht erstmals ein öffentlich prüfbarer Anhaltspunkt, welche Daten in ein Basismodell geflossen sind, auch wenn die Zusammenfassung keine vollständige Datenliste ist.</p>
<p>Für Betreiber, also für Unternehmen, die fremde Modelle nutzen, ist das ein Beschaffungsargument. Wer ein Modell einkauft, kann nach der Zusammenfassung und der Urheberrechtspolitik fragen. Fehlt beides, ist das ein Risikosignal, auch wenn das Unternehmen selbst nicht trainiert. Die Durchsetzung liegt bei der Kommission und dem AI Office, dessen Befugnisse für Basismodelle seit dem 2. August 2026 gelten.</p>
'''},
  {'id': 'lizenzmarkt', 'h2': 'Der Lizenzmarkt entsteht gerade', 'html': '''
<p>Die zweite Antwort auf die Rechtsunsicherheit ist der Markt. Verwertungsgesellschaften, Verlage und Bildagenturen verhandeln seit 2024 Lizenzen für Trainingsdaten, und die GEMA-Prozesse sind der Versuch, diese Verhandlungsposition gerichtlich zu festigen. Auf europäischer Ebene prüft die Kommission eine Reform der Urheberrechtsrichtlinie von 2019; das Europäische Parlament hat im Februar 2026 einen Bericht zum Urheberrecht und generativer KI verabschiedet, der einen kohärenten Lizenzierungsrahmen fordert <sup class="cr"><a href="#q8">[8]</a></sup>.</p>
<p>Für 2027 ist nicht mit einem fertigen europäischen Rahmen zu rechnen. Realistisch sind drei Entwicklungen: erstens mehr Einzellizenzen zwischen Anbietern und Rechteinhabern, zweitens eine Präzisierung des Opt-out durch den deutschen Gesetzgeber, drittens weitere Gerichtsverfahren, deren Ausgang die Verhandlungspreise bestimmt.</p>
<p>Für Rechteinhaber, also Verlage, Fotografen, Musiker und Redaktionen, folgt daraus eine unangenehme, aber klare Aufgabe: Wer nicht widerspricht, wird trainiert. Der Opt-out muss dokumentiert, maschinenlesbar und auffindbar sein, und er muss regelmäßig überprüft werden, weil Modelle und Datensätze sich ändern.</p>
'''},
  {'id': 'unternehmen', 'h2': 'Was Unternehmen 2027 beachten müssen', 'html': '''
<p>Die meisten Unternehmen trainieren kein Basismodell. Sie nutzen fremde Modelle, passen sie an oder bauen Anwendungen darauf. Auch dort entstehen urheberrechtliche Risiken, und zwar an vier Stellen.</p>
<ul class="check">
<li><b>Eigenes Training und Fine-Tuning:</b> Wer ein Modell mit eigenen oder fremden Werken nachtrainiert, braucht für die Kopien eine Rechtsgrundlage. Die Forschungsausnahme hilft nur Forschungsorganisationen, nicht Produktentwicklern.</li>
<li><b>Retrieval und RAG:</b> Das Einlesen geschützter Inhalte in eine Wissensdatenbank ist eine Vervielfältigung. Bei eigenen Inhalten unproblematisch, bei fremden Inhalten eine Lizenzfrage.</li>
<li><b>Bild- und Musikgenerierung:</b> Der Output kann Werke wiedergeben, wenn das Modell sie memoriert hat. Für Marken und bekannte Figuren kommt das Markenrecht hinzu.</li>
<li><b>Kommerzielle Nutzung von Outputs:</b> Die Nutzungsbedingungen der Anbieter regeln das Verhältnis zum Anbieter, nicht zu Dritten. Eine Freistellung (Indemnity) ist Verhandlungssache und selten umfassend.</li>
</ul>
<p>Für die Beschaffung heißt das: Die Urheberrechtspolitik und die Trainingszusammenfassung des Anbieters gehören in die Unterlagen, ebenso eine Klausel zur Freistellung bei Rechteverletzungen. Für die eigene Praxis heißt es: Wer fremde Werke in Prompt, Datenbank oder Trainingssatz bringt, sollte das dokumentieren und im Zweifel lizenzieren.</p>
'''},
  {'id': 'was-tun', 'h2': 'Was 2027 auf der Agenda steht', 'html': '''
<ul class="check">
<li><b>Bestandsaufnahme:</b> Wo kommen fremde Werke ins System, beim Training, beim Retrieval, im Prompt, im Output?</li>
<li><b>Anbieterprüfung:</b> Urheberrechtspolitik und Trainingszusammenfassung nach Art. 53 verlangen, Freistellungsklausel prüfen.</li>
<li><b>Opt-out ernst nehmen:</b> Wer eigene Inhalte schützt, sollte den Vorbehalt maschinenlesbar und auffindbar erklären und dokumentieren.</li>
<li><b>Memorisierung testen:</b> Bei eigenen Modellen mit Stichproben prüfen, ob bekannte Werke reproduzierbar sind.</li>
<li><b>Lizenzwege klären:</b> Für Musik, Bilder und Texte gibt es Verwertungsgesellschaften und Agenturen; ein Lizenzvertrag ist billiger als ein Unterlassungsverfahren.</li>
<li><b>Verfahren beobachten:</b> Die Berufungen in München und London können 2027 zu Leitentscheidungen werden.</li>
</ul>
<p>Der rote Faden ist derselbe wie in der Datenschutzdebatte: Es geht nicht um die Technik, sondern um die Herkunft der Daten und die Nachweisbarkeit. Wer belegen kann, woher die Inhalte kommen und unter welcher Lizenz sie stehen, hat den Streitfall halb gewonnen.</p>
'''},
  {'id': 'offen', 'h2': 'Was offen bleibt', 'html': '''
<p>Drei Fragen sind am Jahreswechsel ungeklärt. Erstens die Rechtskraft: Sowohl das OpenAI- als auch das SUNO-Urteil können in der Berufung kippen; bis dahin ist die deutsche Rechtslage eine Prognose mit guter Begründung. Zweitens die Reichweite der Schranken: Ob und wie der Gesetzgeber den Opt-out präzisiert, entscheidet darüber, ob Rechteinhaber ihren Willen überhaupt wirksam erklären können. Drittens die internationale Divergenz: London und München kommen bei ähnlicher Technik zu unterschiedlichen Ergebnissen, und ein einheitlicher europäischer Rahmen ist 2027 nicht in Sicht.</p>
<p>Für Unternehmen heißt das: nicht auf ein Grundsatzurteil warten, sondern die eigene Datenherkunft ordnen. Das ist unabhängig vom Ausgang der Verfahren nützlich, und es ist der einzige Teil der Frage, den ein einzelnes Unternehmen selbst beantworten kann.</p>
'''},
 ],
 'faq': [
  {'q': 'Ist das Training von KI-Modellen mit geschützten Werken in Deutschland erlaubt?', 'a': 'Nicht abschließend geklärt. Das LG München I hat 2025 entschieden, dass die Memorisierung von Werken im Modell eine Vervielfältigung ist und die TDM-Schranke nicht greift; 2026 hat es für Musik-KI eine Lizenzpflicht bejaht. Beide Urteile sind nicht rechtskräftig.'},
  {'q': 'Was bedeutet die TDM-Schranke nach § 44b UrhG?', 'a': 'Sie erlaubt Vervielfältigungen für Text- und Data-Mining, sofern Rechteinhaber keine Nutzungsvorbehalte in maschinenlesbarer Form erklärt haben. Nach dem Münchener Urteil deckt sie vorbereitende Kopien, nicht aber die dauerhafte Vervielfältigung eines Werks im Modell.'},
  {'q': 'Gilt die Forschungsausnahme auch für Unternehmen?', 'a': 'Nein. § 60d UrhG erlaubt Trainingskopien für wissenschaftliche Forschung durch nicht kommerzielle Forschungsorganisationen. Das LG Hamburg hat das für LAION bestätigt, das OLG Hamburg die Berufung zurückgewiesen. Produktentwicklung fällt nicht darunter.'},
  {'q': 'Was verlangt die KI-Verordnung zum Urheberrecht?', 'a': 'Anbieter von Basismodellen müssen eine Urheberrechtspolitik führen (Art. 53 Abs. 1 lit. c) und eine hinreichend detaillierte Zusammenfassung der Trainingsinhalte veröffentlichen (lit. d). Für die Zusammenfassung ist das Muster der Kommission verbindlich.'},
  {'q': 'Sind Modellgewichte eine Kopie der Trainingsdaten?', 'a': 'Der High Court in London hat das für den Fall Getty gegen Stability AI verneint. Die Frage, ob das Training selbst eine Verletzung ist, wurde dort nicht entschieden, weil Getty diese Ansprüche vor dem Urteil fallen ließ.'},
  {'q': 'Was können Rechteinhaber tun?', 'a': 'Sie können der Nutzung für Text- und Data-Mining in maschinenlesbarer Form widersprechen, Lizenzen verhandeln und bei nachweisbarer Memorisierung Rechte geltend machen. Wichtig ist, den Widerspruch auffindbar und dokumentiert zu erklären.'},
 ],
 'sources': [
  {'title': 'Pressemitteilung 11/2025: Urteil GEMA gegen OpenAI (LG München I, 42 O 14139/24)', 'publisher': 'Bayerisches Staatsministerium der Justiz', 'date': '11. November 2025', 'url': 'https://www.justiz.bayern.de/gerichte-und-behoerden/landgericht/muenchen-1/presse/2025/11.php'},
  {'title': 'Gericht entscheidet pro Musikschaffende: GEMA setzt sich gegen SUNO durch', 'publisher': 'GEMA', 'date': '31. Juli 2026', 'url': 'https://www.gema.de/de/w/suno-entscheidung-2026'},
  {'title': 'LG Hamburg 310 O 227/23: KI-Trainingsdatensatz und § 60d UrhG; OLG Hamburg weist Berufung zurück', 'publisher': 'Gesetze.co / Justiz-Portal Hamburg', 'date': '27. September 2024 / 10. Dezember 2025', 'url': 'https://justiz.hamburg.de/gerichte/oberlandesgericht/gerichtspressestelle/ki-und-urheberrecht-hanseatisches-oberlandesgericht-weist-berufung-zurueck-1126528'},
  {'title': 'GEMA gegen OpenAI 2026: Berufung beim OLG München (Az. 6 U 3662/25)', 'publisher': 'HUFELD PartGmbB', 'date': '2026', 'url': 'https://www.hufeld.com/blog/gema-openai-ki-urheberrecht-trainingsdaten-2026'},
  {'title': 'Getty Images (US) Inc & Ors v Stability AI Ltd, [2025] EWHC 2863 (Ch)', 'publisher': 'High Court of Justice England and Wales', 'date': '4. November 2025', 'url': 'https://www.judiciary.uk/wp-content/uploads/2025/11/Getty-Images-v-Stability-AI.pdf'},
  {'title': 'Vorlage für Anbieter von KI-Modellen mit allgemeinem Verwendungszweck zur Zusammenfassung ihrer Schulungsinhalte', 'publisher': 'Europäische Kommission, Digital Strategy', 'date': '2026', 'url': 'https://digital-strategy.ec.europa.eu/de/faqs/template-general-purpose-ai-model-providers-summarise-their-training-content'},
  {'title': 'Countdown zur Copyright-Reform', 'publisher': 'Fieldfisher', 'date': '2026', 'url': 'https://www.fieldfisher.com/de-de/locations/germany/insights/countdown-zur-copyright-reform'},
  {'title': 'Bericht über das Urheberrecht und generative künstliche Intelligenz (A10-0019/2026)', 'publisher': 'Europäisches Parlament, Rechtsausschuss', 'date': '9. Februar 2026', 'url': 'https://www.europarl.europa.eu/doceo/document/A-10-2026-0019_DE.html'},
  {'title': 'Verordnung (EU) 2024/1689, Art. 53 (Pflichten für Anbieter von KI-Modellen mit allgemeinem Verwendungszweck)', 'publisher': 'EUR-Lex', 'date': 'Stand 27. Juli 2026', 'url': 'https://eur-lex.europa.eu/eli/reg/2024/1689/oj?locale=DE'},
  {'title': '§ 44b UrhG: Text und Data Mining', 'publisher': 'gesetze-im-internet.de', 'date': '2026', 'url': 'https://www.gesetze-im-internet.de/urhg/__44b.html'},
 ],
 'related': ['eu-ai-act-2027-fahrplan', 'ki-datenschutz-2027', 'deepfakes-2027', 'ki-kompetenz-2027', 'ki-governance-2027'],
 'card_kind': 'Recht',
 'card_title': 'KI und Urheberrecht 2027',
 'card_text': 'GEMA-Urteile, TDM-Schranke, Art. 53: was jetzt gilt.',
}]
