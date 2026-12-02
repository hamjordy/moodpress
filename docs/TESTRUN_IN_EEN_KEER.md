# MoodPress — complete testrun Android + Windows

Dit is één doorlopende acceptatietest voor de volledige testbuild. Voer de stappen uit met fictieve gegevens. Een groene GitHub-build is geen vervanging voor deze praktijktest. Noteer per platform appversie, apparaat/Windows-versie en elke afwijking.

## Voorbereiding
- [ ] Download de APK en Windows ZIP uit dezelfde geslaagde GitHub Actions-run.
- [ ] Verwijder een eerdere testinstallatie alleen als bestaande testgegevens niet nodig zijn.
- [ ] Installeer de APK op Android en pak de volledige Windows ZIP uit op Windows 10/11.
- [ ] Start beide apps, doorloop het welkom en herstart beide apps.
- [ ] Controleer dat de app zonder internet start en dat er geen account of begeleidersportaal nodig is.

## Eén complete functieronde
Voer op Android én Windows uit waar de functie beschikbaar is. Markeer een stap pas als die op het betreffende apparaat echt is uitgevoerd.

### 1. Vandaag en planning
- [ ] Voeg fictieve activiteiten toe met begin- en eindtijd in 24-uursnotatie.
- [ ] Maak een activiteit met stappen, vink stappen aan en maak ze weer ongedaan.
- [ ] Zoek op titel, locatie en notitie; controleer dat juiste resultaten verschijnen.
- [ ] Kopieer en verplaats een activiteit naar een andere datum.
- [ ] Maak een herhaling voor geselecteerde weekdagen en controleer dat andere dagen leeg blijven.
- [ ] Bewaar een dag als sjabloon, stel een vast weekritme in en pas dit toe op lege dagen.
- [ ] Sluit de app, start opnieuw en controleer dat planning en voortgang bewaard zijn.

### 2. Voortgangsrapportages en prikkelmeter
- [ ] Maak meerdere fictieve prikkelmetingen met verschillende niveaus en energiewaarden.
- [ ] Open week-, maand- en jaaroverzicht en controleer grafiek, gemiddelden en periodevergelijking.
- [ ] Open een week uit de trendgrafiek en controleer de bijbehorende metingen.
- [ ] Zoek en filter de geschiedenis; wijzig één meting en verwijder een andere.
- [ ] Exporteer de metingen naar CSV en controleer of datum, niveau, energie en notitie kloppen.
- [ ] Voeg activiteiten toe op verschillende dagen en rond een deel af.
- [ ] Controleer op Vandaag het weekoverzicht: dagen met activiteiten, totaal en afgerond aantal.
- [ ] Controleer dat percentages en gemiddelden bij lege perioden geen fout of misleidende score tonen.

### 3. Dagboek, rustplan en signaleringsplan
- [ ] Maak, wijzig en verwijder een fictieve dagboeknotitie.
- [ ] Voeg rustplanactiviteiten toe in verschillende categorieën; wijzig en verwijder er één.
- [ ] Vul het signaleringsplan op groen, oranje en rood in en controleer dat de tekst na herstart blijft staan.
- [ ] Controleer dat rustoefeningen vrijwillig zijn en direct kunnen worden afgesloten.

### 4. Mijn steun en noodsituatie
- [ ] Vul een fictieve vertrouwde contactpersoon en telefoonnummer in.
- [ ] Controleer op Android dat bellen van de contactpersoon de telefoon-app opent.
- [ ] Open de noodoproepknop en controleer de waarschuwing en bevestigingsvraag.
- [ ] Kies Annuleren en controleer dat er geen oproep wordt gestart.
- [ ] Test de bevestigde route uitsluitend op een testmoment en alleen wanneer dit veilig kan; bevestigen opent de telefoon-app met 112. Start nooit een echte noodoproep als test.
- [ ] Controleer op Windows dat duidelijk wordt gemeld wanneer bellen niet wordt ondersteund.
- [ ] Controleer dat MoodPress nergens beweert een alarmcentrale of crisisdienst te zijn.

### 5. Herinneringen en medicatieherinneringen
- [ ] Controleer dat herinneringen standaard uit staan.
- [ ] Schakel een testherinnering bewust in en geef Android-toestemmingen.
- [ ] Plan een testactiviteit enkele minuten vooruit en controleer melding op tijdstip en tekst.
- [ ] Plan een fictieve medicatieherinnering op een geselecteerde weekdag en controleer de melding.
- [ ] Herstart Android en controleer dat geplande meldingen blijven werken.
- [ ] Zet herinneringen uit en controleer dat nieuwe meldingen niet meer worden ingepland.
- [ ] Controleer meldingsgedrag bij vergrendeld scherm en na opnieuw opstarten van het toestel.

### 6. Overige onderdelen
- [ ] Voeg boodschappen toe, vink af, wijzig en verwijder.
- [ ] Voeg huishoudtaken toe, vink af, wijzig en verwijder.
- [ ] Voeg maaltijden toe voor ontbijt, lunch en avondeten en wijzig ze.
- [ ] Voeg fictieve inkomsten en uitgaven toe; controleer maandoverzicht en spaardoel.
- [ ] Test voorlezen, tekstgrootte, rustige weergave en terugnavigatie.
- [ ] Test op Windows alle hoofdonderdelen met muis en toetsenbord en Ctrl+1 t/m Ctrl+7.

### 7. Back-up, herstel en privacy
- [ ] Maak een wachtwoord-beveiligde back-up met alle testgegevens.
- [ ] Verwijder of wijzig een deel van de testgegevens en herstel de back-up met het juiste wachtwoord.
- [ ] Controleer dat planning, prikkelmetingen, dagboek, rustplan, signaleringsplan en overige onderdelen zijn hersteld.
- [ ] Probeer een verkeerd wachtwoord en controleer dat de back-up niet wordt teruggezet.
- [ ] Controleer dat persoonlijke gegevens lokaal blijven en dat geen cloudaccount nodig is.
- [ ] Verwijder alle lokale testgegevens en controleer de bevestigingsvraag.

## Platformcontrole
### Android
- [ ] Installatie en starten op de beoogde Android-versie.
- [ ] Meldingen op echt toestel, inclusief na herstart en met vergrendeld scherm.
- [ ] Terugknop, schermrotatie, grotere systeemtekst en TalkBack.
- [ ] Geen vastlopers, onbedoelde oproepen of verlies van opgeslagen gegevens.

### Windows
- [ ] Start op een schone Windows 10/11-installatie vanuit de volledige ZIP.
- [ ] Controleer alle runtimebestanden en dat de app niet afhankelijk is van de ontwikkelomgeving.
- [ ] Schaal 100%, 125%, 150% en 200%; test Narrator of NVDA.
- [ ] Controleer toetsenbordfocus, vensters, dialoogvensters en sneltoetsen.

## Uitslag
- Android: [ ] geslaagd [ ] niet geslaagd — apparaat/versie:
- Windows: [ ] geslaagd [ ] niet geslaagd — versie:
- GitHub Actions-run en commit:
- Openstaande fouten:
- Tester en datum:

**Releasebesluit:** MoodPress is pas praktijktest-goedgekeurd wanneer beide platformrondes zijn uitgevoerd, alle blokkerende fouten zijn opgelost en een nieuwe build van de definitieve commit groen is. Gebruik voor tests uitsluitend fictieve gegevens.
