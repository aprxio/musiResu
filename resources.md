# Nuottinokkaeläin – resurssihakemisto

Päivitetty 10.12.2026 · 133 lähdettä · 10 aihealuetta

## Datasetit

### [OpenEWLD](<https://github.com/00sapo/OpenEWLD>)

Valmiita yksiäänisiä lead sheetejä, sointumerkit ja metatietokanta. Tärkein ensimmäinen MusicXML-importteri.

- **Genret** Jazz, pop, folk, standardit
- **Formaatit** MusicXML, MXL, SQLite, TXT, CSV
- **Sisältö** Melodia, Soinnut, Metadata, sanoitus
- **Saatavuus** Massalataus · EWLD:n PD-osajoukko
- **Käyttöehdot** Käyttöehdoin · Nuotit ja sanat tarkoitettu public domain -aineistoksi; osa metadataa CC BY-NC 3.0, osa CC0, muu MIT. Tarkista teoskohtaisesti.
- **Prioriteetti** P1
- **Tarkistustila** Tarkistettu 9.12.2026
- **Käyttötavat** Harjoittelu, Yhteissoitto, Analyysi, Kehitys
- **Resurssityypit** Aineisto, Lead sheet -kokoelma
- **Aiheet** Soinnut, Ohjelmisto
- [Dokumentaatio / ehdot](<https://github.com/00sapo/OpenEWLD#licenses>)

### [EWLD (Enhanced Wikifonia Leadsheet Dataset)](<https://zenodo.org/records/1476555>)

Laajempi tutkimusaineisto, josta OpenEWLD on erotettu. Hyvä metatieto- ja nuottimallin vertailukohta.

- **Genret** Jazz, pop, folk, standardit
- **Formaatit** MusicXML, Metadata
- **Sisältö** Melodia, Soinnut, Metadata, sanoitus
- **Saatavuus** Hakemus · Yli 5 000 nuottia
- **Käyttöehdot** Rajoitettu · Pääsy hakemuksella; ei kaupallista käyttöä. Älä oleta oikeutta jakaa edelleen.
- **Prioriteetti** P2
- **Tarkistustila** Tarkistettu 9.12.2026
- [Dokumentaatio / ehdot](<https://github.com/00sapo/OpenEWLD>)

### [ChoCo – Chord Corpus](<https://zenodo.org/records/7706751>)

Yhtenäistetty harmoninen aineisto 18 lähteestä; sopii progressiohakuun, sointugeneraattorin tilastoihin ja harmonia-analyysiin. Ei kattava melodiakorpus. Aineisto sisältää eri lähteistä muunnettuja annotaatioita. Aikayksikkö on ääniteaineistossa sekunti ja symbolisessa aineistossa tahti/isku.

- **Genret** Jazz, pop, rock, klassinen, muut
- **Formaatit** JAMS, RDF, CSV
- **Sisältö** Soinnut, Metadata, rakenne
- **Saatavuus** Massalataus · 20 086 JAMS-tiedostoa (v1.0)
- **Käyttöehdot** Käyttöehdoin · Valtaosa CC BY 4.0; JAAH, CASD ja Mozart Piano Sonata CC BY-NC-SA 4.0. Säilytä alikokoelman lisenssi.
- **Prioriteetti** P1
- **Tarkistustila** Tarkistettu 9.12.2026
- **Käyttötavat** Analyysi, Kehitys
- **Resurssityypit** Aineisto
- **Aiheet** Annotointi, Harmonia, Soinnut
- [Dokumentaatio / ehdot](<https://github.com/smashub/choco>)
- **Lukija** [jams](<https://github.com/marl/jams>) · Dokumentoitu 9.12.2026. Projektin dokumentoima jams.load-esimerkki. Audioannotaation sekunteja ja nuottiaineiston tahti-/isku-aikoja ei saa tulkita samaksi aikayksiköksi. · [Lähde](<https://github.com/smashub/choco>)

### [Nottingham Music Database](<https://abc.sourceforge.net/NMD/>)

ABC-käännös vanhasta Nottingham-kokoelmasta. Monissa sävelmissä sointumerkit; tarkista parserin tulokset.

- **Genret** Folk, tanssimusiikki
- **Formaatit** ABC, ZIP
- **Sisältö** Melodia, Soinnut
- **Saatavuus** Massalataus · Yli 1 000 sävelmää
- **Käyttöehdot** Tarkistettava · Ladattavissa, mutta tarkkaa nykyistä uudelleenkäyttölisenssiä ei varmistettu.
- **Prioriteetti** P1
- **Tarkistustila** Tarkistettu 9.12.2026

### [Lakh MIDI Dataset](<https://colinraffel.com/projects/lmd/>)

Suurikokoinen MIDI-korpus; sisältää virheellisiä tiedostoja, epävarmoja nimiä ja versioita. Melodia- ja sointuerottelu tarpeen. Slakh2100 hyödyntää Lakh MIDI v0.1:n raitoja synteettisen äänen lähteenä.

- **Genret** Pop, rock, jazz, sekalaiset
- **Formaatit** MIDI, JSON, HDF5
- **Sisältö** Melodia, säestys, Metadata
- **Saatavuus** Massalataus · 176 581 MIDIä; 45 129 kohdistettua
- **Käyttöehdot** Käyttöehdoin · Kokoelma CC BY 4.0; yksittäisten transkriptioiden ja sävellysten oikeudet eivät automaattisesti selviä sillä.
- **Prioriteetti** P2
- **Tarkistustila** Tarkistettu 9.12.2026
- **Käyttötavat** Analyysi, Kehitys
- **Resurssityypit** Aineisto
- **Aiheet** Kohdistus
- [Slakh-projektisivu](<https://www.slakh.com/>)
- **Johdannaisaineisto** [Slakh2100 / Slakh2100-redux](<https://zenodo.org/records/4599666>) · aineistoversio Lakh MIDI v0.1 · Dokumentoitu 9.12.2026. Slakhin yksittäiset MIDI-raidat on syntetisoitu Lakh MIDI Dataset v0.1:stä. Johdannaisaineistoa ei lasketa alkuperäisestä riippumattomaksi korpukseksi. · [Lähde](<https://zenodo.org/records/4599666>)

### [POP909](<https://github.com/music-x-lab/POP909-Dataset>)

Erilliset laulumelodia-, instrumenttimelodia- ja pianosäestysraidat sekä analysoitua harmoniaa ja rytmitietoa. Erinomainen sovitustutkimukseen.

- **Genret** Pop, kiinalainen pop
- **Formaatit** MIDI, TXT
- **Sisältö** Melodia, Soinnut, säestys, Metadata
- **Saatavuus** Massalataus · 909 kappaletta
- **Käyttöehdot** Tarkistettava · Tutkimusaineisto; tarkista repo ja kappaleiden oikeudet ennen muuta käyttöä. Artikkeli varmennettu.
- **Prioriteetti** P2
- **Tarkistustila** Tarkistettu 9.12.2026
- [Dokumentaatio / ehdot](<https://zenodo.org/records/4245366>)

### [Weimar Jazz Database](<https://jazzomat.hfm-weimar.de/download/download.html>)

Jazzsoolojen fraasit, ajoitus ja harmoniakonteksti. Ei ensisijaisesti teemojen nuottikirja.

- **Genret** Jazz, bebop, swing, fusion
- **Formaatit** SQLite, MIDI
- **Sisältö** Soolo, Soinnut, Metadata
- **Saatavuus** Massalataus · 456 soolotranskriptiota (v2.1)
- **Käyttöehdot** Käyttöehdoin · Tietokanta ODbL; huomioi attribuutio ja johdettujen tietokantojen ehdot sekä teosoikeudet.
- **Prioriteetti** P2
- **Tarkistustila** Tarkistettu 9.12.2026
- **Käyttötavat** Analyysi, Kehitys
- **Resurssityypit** Aineisto, Transkriptiokokoelma
- **Aiheet** Transkriptio, Improvisaatio
- [Dokumentaatio / ehdot](<https://jazzomat.hfm-weimar.de/dbformat/dboverview.html>)

### [EsAC Folk Song Database](<https://jazzomat.hfm-weimar.de/download/download.html>)

Eurooppalainen yksiääninen kansanlauluaineisto, hyvä melodisen samankaltaisuuden tutkimiseen.

- **Genret** Eurooppalainen folk
- **Formaatit** SQLite
- **Sisältö** Melodia, Metadata
- **Saatavuus** Massalataus · 7 821 laulua (Jazzomat-versio)
- **Käyttöehdot** Tarkistettava · Jakelu tekijän luvalla; jatkokäytön ehdot tarkistettava.
- **Prioriteetti** P2
- **Tarkistustila** Tarkistettu 9.12.2026

### [Essen Folk Song Collection (MusPy)](<https://salu133445.github.io/muspy/datasets.html>)

Kansanlaulujen melodiset motiivit, intervallit ja variaatiot. Vertaa EsAC-aineiston päällekkäisyyksiin.

- **Genret** Folk, kansanlaulu
- **Formaatit** ABC, rakenteinen data
- **Sisältö** Melodia, Metadata
- **Saatavuus** Massalataus · Tuhansia sävelmiä
- **Käyttöehdot** Tarkistettava · Tarkista alkuperäisen aineiston ja version lisenssi.
- **Prioriteetti** P2
- **Tarkistustila** Tarkistettava linkki
- [Dokumentaatio / ehdot](<https://github.com/salu133445/muspy>)

### [Lead-Sheet-Dataset](<https://github.com/bearpelican/Lead-Sheet-Dataset>)

TheoryTab-pohjainen tutkimusprojekti ja muunnoskoodi; käyttökelpoisuus ja ulkoisen latauksen toimivuus selvitettävä.

- **Genret** Pop, sekalaiset
- **Formaatit** Piano roll, tapahtumadata
- **Sisältö** Melodia, Soinnut
- **Saatavuus** Hakemus · 11 380 kappaletta ilmoitettu
- **Käyttöehdot** Rajoitettu · Repo ilmoittaa akateemisen käyttötarkoituksen. Ei vapaasti julkaistava nuottikokoelma.
- **Prioriteetti** P3
- **Tarkistustila** Tarkistettu 9.12.2026

### [When in Rome](<https://github.com/MarkGotham/When-in-Rome>)

Roomalaisnumeroin analysoitua tonaalista musiikkia; hyvä funktionaalisen analyysin vertailuaineisto.

- **Genret** Klassinen, taidemusiikki
- **Formaatit** RomanText, Metadata
- **Sisältö** Soinnut, Metadata
- **Saatavuus** Massalataus · Useita harmonia-alikorpuksia
- **Käyttöehdot** Käyttöehdoin · Tarkista kunkin osakorpuksen lisenssi.
- **Prioriteetti** P2
- **Tarkistustila** Tarkistettava linkki
- **Käyttötavat** Analyysi, Kehitys
- **Resurssityypit** Aineisto
- **Aiheet** Harmonia

### [Jazz Standards Library – chord dataset](<https://jazzstandardslibrary.com/data/>)

Weimar Jazz Database -johdannainen; valmis tahtikohtainen harmoniadata ilman nuottimelodiaa.

- **Genret** Jazz
- **Formaatit** CSV, JSON
- **Sisältö** Soinnut, rakenne, Metadata
- **Saatavuus** Massalataus · 93 sointukarttaa
- **Käyttöehdot** Käyttöehdoin · ODbL 1.0; attribuutio ja share-alike tietokannalle.
- **Prioriteetti** P2
- **Tarkistustila** Tarkistettu 9.12.2026

### [Jazz Chord Progressions Corpus](<https://github.com/carey-bunks/Jazz-Chord-Progressions-Corpus>)

Tahtikohtaiset symboliset soinnut, sävellaji, tahtilaji ja säveltäjä. Mukana harmonisen samankaltaisuuden tutkimuskoodia. Tekstimuotoinen sointudata, ei kitaratabulatuuria eikä melodiaa.

- **Genret** Jazz, standardit
- **Formaatit** TXT, ZIP, rakenteinen data
- **Sisältö** Soinnut, Metadata, rakenne, analyysi
- **Saatavuus** Massalataus · Noin 2 600 jazzkappaletta
- **Käyttöehdot** Tarkistettava · Julkinen GitHub-repositorio; selkeää yleistä avointa lisenssiä ei varmistettu. Tarkista oikeudet ennen aineiston kopiointia tai jakamista.
- **Prioriteetti** P1
- **Tarkistustila** Tarkistettu 9.12.2026
- [Dokumentaatio / ehdot](<https://github.com/carey-bunks/Jazz-Chord-Progressions-Corpus#readme>)

### [Choro Songbook Corpus](<https://github.com/DCMLab/choro>)

Brasilialaisen choron sointumerkit, kestot, paikalliset sävellajit, fraasit ja kappaleosat. Sopii sointukulkujen ja muodon analyysiin.

- **Genret** brasilialainen, choro
- **Formaatit** CSV, ZIP
- **Sisältö** Soinnut, rakenne, analyysi
- **Saatavuus** Massalataus · Koottu CSV ja kappalekohtaiset transkriptiot
- **Käyttöehdot** Käyttöehdoin · Linkitetty Zenodo-versio v1.3.3 on CC BY-NC-SA 4.0. Alkuperäisen Zenodo-tietueen 8229125 lisenssimerkintä on CC BY-SA 4.0. Tarkista ehdot käytettävästä versiosta.
- **Prioriteetti** P1
- **Tarkistustila** Tarkistettu 9.12.2026
- **Käyttötavat** Analyysi, Kehitys
- **Resurssityypit** Aineisto
- **Aiheet** Harmonia, Soinnut
- [Dokumentaatio / ehdot](<https://zenodo.org/records/21219604>)
- [Raakadata](<https://zenodo.org/records/21219604/files/DCMLab/choro-v1.3.3.zip?download=1>)
- [Choro Songbook Corpus – alkuperäinen Zenodo-julkaisu](<https://zenodo.org/records/8229125>)

### [Jazz Harmony Treebank](<https://github.com/DCMLab/JazzHarmonyTreebank>)

Jazzstandardien soinnut sekä niiden tahti- ja iskupaikat. JSON-tiedostossa on asiantuntijoiden laatimia harmonia- ja fraasipuita, joita iReal Pro -foorumin sointukartoissa ei sellaisenaan ole.

- **Genret** Jazz, standardit
- **Formaatit** JSON
- **Sisältö** Soinnut, rakenne, analyysi
- **Saatavuus** Massalataus · iReal Pro -sointujaksot ja hierarkkiset harmoniapuut
- **Käyttöehdot** Käyttöehdoin · GitHubin aineistolisenssi on CC BY-NC-SA 4.0. Zenodon artikkeli (tietue 4245406) on erikseen CC BY 4.0.
- **Prioriteetti** P1
- **Tarkistustila** Tarkistettu 9.12.2026
- **Käyttötavat** Analyysi, Kehitys
- **Resurssityypit** Aineisto
- **Aiheet** Harmonia, Soinnut
- [Dokumentaatio / ehdot](<https://github.com/DCMLab/JazzHarmonyTreebank/blob/master/LICENSE.md>)
- [Raakadata](<https://raw.githubusercontent.com/DCMLab/JazzHarmonyTreebank/master/treebank.json>)

### [Groove MIDI Dataset](<https://magenta.withgoogle.com/datasets/groove>)

Ihmisen soittamia rumpugrooveja ja fillejä MIDI-muodossa. CSV-metadatassa on tyyli, tempo ja esitystyyppi. Tarjolla on pieni MIDI-paketti sekä erillinen paketti, joka sisältää MIDI-esityksiin kohdistetun synteettisen WAV-rumpuäänen.

- **Genret** funk, soul, jazz, afrobeat
- **Formaatit** MIDI, CSV, ZIP, ääni, WAV
- **Sisältö** soitin, säestys, Metadata
- **Saatavuus** Massalataus · 1 150 MIDI-tiedostoa, noin 13,6 tuntia
- **Käyttöehdot** Käyttöehdoin · Google julkaisee aineiston CC BY 4.0 -lisenssillä. Nimeä lähde jatkokäytössä.
- **Prioriteetti** P1
- **Tarkistustila** Tarkistettu 9.12.2026
- **Käyttötavat** Analyysi, Kehitys, Harjoittelu
- **Soittimet** Rummut
- **Resurssityypit** Aineisto
- **Aiheet** Rytmi, Groove
- **Aineiston alkuperä** Ihmisen soittama MIDI on tallennettu sähkörummuilla. Paketin vastaava ääni on syntetisoitu.
- [Dokumentaatio / ehdot](<https://magenta.withgoogle.com/datasets/groove#license>)
- [Raakadata](<https://storage.googleapis.com/magentadata/datasets/groove/groove-v1.0.0-midionly.zip>)
- **Lukija** [mirdata](<https://github.com/mir-dataset-loaders/mirdata>) · lukija groove\_midi · aineistoversio 1.0.0 · Dokumentoitu 9.12.2026. Ihmisen soittama MIDI ja siihen liittyvä syntetisoitu kit-ääni erotetaan sisällön alkuperää kuvailtaessa. · [Lähde](<https://mirdata.readthedocs.io/en/stable/_modules/mirdata/datasets/groove_midi.html>)
- **Johdannaisaineisto** [MEI-GMD](<https://github.com/florento/MEI-GMD>) · aineistoversio 1.0.0-midionly · Dokumentoitu 10.12.2026. README nimeää lähdepaketin ja kuvaa MIDI-tiedostojen automaattisen muunnoksen MEI-nuotinnoksiksi. · [Lähde](<https://github.com/florento/MEI-GMD#readme>)

### [Lucerne Groove Library](<https://osf.io/sfwcg/>)

Aineistoon kuuluu 13 MIDI-pohjaista rakennemittaria, äänianalyysimittareita ja kuulijoiden arvioita muun muassa halusta liikkua musiikin mukana. Tutkijoiden esimerkkijaossa mikroajoitus oli tiukka (&lt; 10 ms) 42 kuviossa, keskitasoa (10–20 ms) 347 kuviossa ja väljä (&gt; 20 ms) 55 kuviossa. Jakauma antaa vertailukohdan Groovesaukon mikroajoitussäätimelle.

- **Genret** pop, rock, funk
- **Formaatit** MIDI, WAV, RPP
- **Sisältö** soitin, Metadata, analyysi
- **Saatavuus** Tarkistettava · 444 kahdeksan tahdin basso- ja rumpukuviota sekä mittaus- ja kuunteluaineisto
- **Käyttöehdot** Tarkistettava · Tutkimusartikkelin lisenssi on CC BY 4.0. OSF-aineiston lisenssiä ei pystytty varmistamaan.
- **Prioriteetti** P1
- **Tarkistustila** Tarkistettu 10.12.2026
- **Käyttötavat** Analyysi, Kehitys
- **Soittimet** Sähköbasso, Rummut
- **Resurssityypit** Aineisto
- **Aiheet** Rytmi, Groove, Synkopointi, Arviointimittarit
- **Pääsyehdot** Artikkeli ilmoittaa MIDI-, WAV- ja REAPER-projektitiedostot (RPP) saataville OSF:ssä. OSF-projektin tiedostot ja mahdolliset pääsyehdot jäivät tarkistamatta.
- **Aineiston alkuperä** Bechtold ym. rekonstruoivat basson ja rumpujen yhteissoiton levytetyistä populaarimusiikkikatkelmista. Kuuntelukokeet tehtiin rekonstruoiduilla ääninäytteillä. Tutkimusartikkeli julkaistiin 5.5.2026.
- [Dokumentaatio / ehdot](<https://link.springer.com/article/10.3758/s13428-026-02989-z>)
- **Tarkistuksen laajuus** 10.12.2026 · Lähdesivu luettu kyllä, näyte avattu ei, käyttötesti tehty ei. Artikkelin menetelmät, mikroajoitusjakauma ja artikkelin lisenssi tarkistettiin. Menetelmäosio kuvaa 10 MIR Toolboxilla mitattua äänipiirrettä, ja tulososio raportoi 11 äänimittaria. OSF-sivu ei avautunut, joten tiedostoja, aineistoversiota ja aineiston lisenssiä ei tarkistettu. [Tarkistuksen lähde](<https://link.springer.com/article/10.3758/s13428-026-02989-z>)

### [MEI-GMD](<https://github.com/florento/MEI-GMD>)

Rumpukuvioiden ja fillien automaattiset nuotinnokset soveltuvat rytmirakenteen tarkasteluun ja selainnuotinnoksen kokeiluun Veroviolla. Projekti merkitsee epäonnistuneen tahdin punaisella koko tahdin tauolla.

- **Formaatit** MEI, MIDI, PDF
- **Sisältö** soitin, rakenne
- **Saatavuus** Massalataus · Groove MIDI Datasetin 1.0.0-midionly-paketista nuotinnettu rumpuaineisto
- **Käyttöehdot** Käyttöehdoin · MEI-GMD-repositoriossa on CC0 1.0 -merkintä. Alkuperäisen Groove MIDI Datasetin CC BY 4.0 -attribuutio on huomioitava jatkokäytössä.
- **Prioriteetti** P1
- **Tarkistustila** Tarkistettu 10.12.2026
- **Käyttötavat** Harjoittelu, Analyysi, Kehitys
- **Soittimet** Rummut
- **Resurssityypit** Aineisto, Transkriptiokokoelma
- **Aiheet** Rytmi, Groove, Nuotinnus, Transkriptio
- **Pääsyehdot** GitHubin main-haarassa on nuotinnoksia ja niitä vastaavia lähde-MIDI-tiedostoja. Tarkistettu nuottiesimerkki ilmoittaa formaattiversioksi MEI 5.0+basic.
- **Aineiston alkuperä** Ihmisen soittamien GMD-rumpuraitojen MIDI muunnettiin nuotinnoksiksi qparse/TSM-työkalulla. Alkuperäiset MIDI-tapahtumat tarjoavat vertailukohdan esityksen ajoitukselle.
- [Dokumentaatio / ehdot](<https://github.com/florento/MEI-GMD#readme>)
- [Jazz-swing-kuvio MIDI-, MEI- ja PDF-muodossa](<https://github.com/florento/MEI-GMD/tree/main/D10S1_001>)
- [Lähdeaineiston CC BY 4.0 -lisenssi](<https://magenta.withgoogle.com/datasets/groove#license>)
- **Tarkistuksen laajuus** 10.12.2026 · Lähdesivu luettu kyllä, näyte avattu kyllä, käyttötesti tehty ei. README, repositorion lisenssimerkintä, lähdeaineiston lisenssi ja yksittäinen Agostini-nuotinnoksen MEI-tiedosto tarkistettiin. Muunnosta tai Verovio-renderöintiä ei ajettu. [Tarkistuksen lähde](<https://github.com/florento/MEI-GMD#readme>)
- **Lähdeaineisto** [Groove MIDI Dataset](<https://magenta.withgoogle.com/datasets/groove>) · aineistoversio 1.0.0-midionly · Dokumentoitu 10.12.2026. README nimeää lähdepaketin ja kuvaa MIDI-tiedostojen automaattisen muunnoksen MEI-nuotinnoksiksi. · [Lähde](<https://github.com/florento/MEI-GMD#readme>)

### [MAST Rhythm Dataset](<https://zenodo.org/records/7243752>)

Kokelaiden rytmisuorituksia ja raadin vertailusuorituksia automaattisen arvioinnin kehittämiseen. Versio 1.0 sisältää äänitteet ja tiedostonimiin kirjatut hyväksytty–hylätty-arviot. Versio 1.1 lisää kolmen arvioijan neliportaiset arviot erillisinä tekstitiedostoina.

- **Formaatit** M4A, ZIP, TXT
- **Sisältö** Metadata, analyysi
- **Saatavuus** Massalataus · 3 721 äänitiedostoa, 40 rytmikuviota, vertailusuorituksia ja arvioita
- **Käyttöehdot** Käyttöehdoin · Zenodo merkitsee sekä äänitteet (v1.0) että annotaatiot (v1.1) CC BY 4.0 -lisenssillä. Nimeä lähde jatkokäytössä.
- **Prioriteetti** P2
- **Tarkistustila** Tarkistettu 10.12.2026
- **Käyttötavat** Analyysi, Kehitys
- **Soittimet** Soittimesta riippumaton
- **Resurssityypit** Aineisto
- **Aiheet** Rytmi, Annotointi, Arviointimittarit
- **Pääsyehdot** Zenodo v1.1 (24.10.2022) sisältää annotaatiot. Äänitteiden M4A-paketti on Zenodossa versiossa 1.0 (1.4.2019).
- **Aineiston alkuperä** Baysalin ja Bozkurtin aineiston äänitteet on poimittu Turkin konservatorioiden pääsykokeista vuosilta 2015–2016. Kokeissa kokelaat toistivat raadin soittamia rytmikuvioita.
- [Dokumentaatio / ehdot](<https://zenodo.org/records/7243752#rights>)
- [Raakadata](<https://zenodo.org/records/2620357/files/MAST_rhy_m4a.zip?download=1>)
- [Versio 1.0 – äänitteet ja alkuperäiset julkaisutiedot](<https://zenodo.org/records/2620357>)
- [Versio 1.1 – arviointitiedoston esikatselu](<https://zenodo.org/records/7243752/preview/annotator1.txt?include_deleted=0>)
- **Tarkistuksen laajuus** 10.12.2026 · Lähdesivu luettu kyllä, näyte avattu kyllä, käyttötesti tehty ei. Molemmat Zenodon versiot ja niiden lisenssimerkinnät tarkistettiin. Yhden annotaatiotiedoston esikatselu avattiin. Äänitepakettia ei ladattu eikä arviointimenetelmää testattu. [Tarkistuksen lähde](<https://zenodo.org/records/7243752>)

### [GuitarSet](<https://zenodo.org/records/3371780>)

JAMS-annotaatioissa on aikakohdistettuja sävelkorkeuksia, kieliä ja nauhoja, sointuja, iskuja ja tahtien aloituksia. Annotaatio-ZIP on ladattavissa erillään äänitteistä. Sointuannotaatiot erottelevat soittajille annetut ohjesoinnut ja esityksestä johdetut soinnut.

- **Genret** jazz, funk, rock, bossa nova
- **Formaatit** JAMS, ZIP, ääni
- **Sisältö** soitin, Melodia, Soinnut, Metadata
- **Saatavuus** Massalataus · Akustisen kitaran äänitykset ja erillinen annotaatiopaketti
- **Käyttöehdot** Käyttöehdoin · Zenodon aineistoversion 1.1.0 lisenssi on CC BY 4.0. Tietue luettelee myös tunnettuja annotaatiovirheitä.
- **Prioriteetti** P1
- **Tarkistustila** Tarkistettu 9.12.2026
- **Käyttötavat** Analyysi, Kehitys
- **Soittimet** Kitara
- **Resurssityypit** Aineisto
- **Aiheet** Annotointi, Kohdistus, Soinnut, Soittotekniikka
- **Aineiston alkuperä** Ihmisen soittamaa akustista kitaraa ja siihen ajallisesti kohdistettuja JAMS-annotaatioita.
- [Dokumentaatio / ehdot](<https://zenodo.org/records/3371780#rights>)
- [Raakadata](<https://zenodo.org/records/3371780/files/annotation.zip?download=1>)
- **Lukija** [mirdata](<https://github.com/mir-dataset-loaders/mirdata>) · lukija guitarset · aineistoversio 1.1.0 · Dokumentoitu 9.12.2026. GuitarSetin JAMS-annotaatioita lukeva moduuli. Dokumentaation oletusaineistoversio on 1.1.0; ladattavat osat ovat valittavissa erikseen. · [Lähde](<https://mirdata.readthedocs.io/en/stable/_modules/mirdata/datasets/guitarset.html>)

### [PiJAMA](<https://zenodo.org/records/8354955>)

Soolojazzpianon automaattiset MIDI-transkriptiot kahdella transkriptiomallilla. Nuotintunnistus voi tuottaa virhenootteja tai jättää nuotteja tunnistamatta.

- **Genret** Jazz
- **Formaatit** MIDI, ZIP, transkriptio
- **Sisältö** soitin, Soolo
- **Saatavuus** Massalataus · 2 777 soolojazzpianoesitystä, kaksi MIDI-pakettia
- **Käyttöehdot** Käyttöehdoin · Zenodon MIDI-aineisto on CC BY-NC 4.0. Lähtöäänitteiden ja sävellysten oikeudet tarkistetaan erikseen.
- **Prioriteetti** P2
- **Tarkistustila** Tarkistettu 9.12.2026
- **Käyttötavat** Analyysi, Kehitys
- **Soittimet** Piano
- **Resurssityypit** Aineisto
- **Aiheet** Transkriptio
- [Dokumentaatio / ehdot](<https://zenodo.org/records/8354955#rights>)
- [Raakadata](<https://zenodo.org/records/8354955/files/midi_hawthorne.zip?download=1>)

### [DadaGP](<https://github.com/dada-bots/dadaGP>)

Guitar Pro -tabulatuurien ja tokenijonojen kaksisuuntainen muunnin. Repossa on Guitar Pro- ja tokeniesimerkkejä. Pääsy varsinaiseen aineistoon pyydetään tekijöiltä tutkimuskäyttöä varten. Projekti dokumentoi muuntimelle PyGuitarPron version 0.6.

- **Genret** rock, metalli, muut
- **Formaatit** TXT, rakenteinen data
- **Sisältö** soitin, Partituuri
- **Saatavuus** Hakemus · 26 181 tokenisoitua Guitar Pro -kappaletta
- **Käyttöehdot** Rajoitettu · Muuntimen ohjelmakoodilla on MIT-lisenssi. Varsinaisen aineiston käyttöehdot selvitetään pääsyä pyydettäessä.
- **Prioriteetti** P2
- **Tarkistustila** Tarkistettu 9.12.2026
- **Käyttötavat** Analyysi, Kehitys
- **Soittimet** Kitara
- **Resurssityypit** Aineisto, Sovellus
- **Aiheet** Nuotinnus, Transkriptio
- [Dokumentaatio / ehdot](<https://github.com/dada-bots/dadaGP#readme>)
- **Ohjelmistoriippuvuus** [PyGuitarPro](<https://github.com/Perlence/PyGuitarPro>) · kirjastoversio ==0.6 · Dokumentoitu 9.12.2026. DadaGP:n encoder/decoder-ohje vaatii PyGuitarPro-version 0.6. PyGuitarPron nykyversiota ei ole testattu yhteensopivaksi tässä kartoituksessa. · [Lähde](<https://github.com/dada-bots/dadaGP>)

### [BabySlakh](<https://zenodo.org/records/4603870>)

Slakh2100-aineiston ensimmäiset 20 kappaletta: erilliset synteettiset soitinraidat, miksaukset ja kohdistettu MIDI. WAV-äänet ovat 16 kHz:n muodossa.

- **Formaatit** MIDI, WAV, TAR.GZ
- **Sisältö** soitin, Metadata
- **Saatavuus** Massalataus · 20 kappaletta, audio 16 kHz
- **Käyttöehdot** Käyttöehdoin · Zenodon julkaisema aineisto: CC BY 4.0. Nimeä lähde.
- **Prioriteetti** P1
- **Tarkistustila** Tarkistettu 9.12.2026
- **Käyttötavat** Analyysi, Kehitys
- **Soittimet** Basso (tarkentamaton), Rummut, Elektroniset soittimet, Kitara, Piano
- **Resurssityypit** Aineisto
- **Aiheet** Kohdistus, Soitinerottelu, Transkriptio
- **Pääsyehdot** Zenodossa on 882,8 megatavun latauspaketti.
- **Aineiston alkuperä** Äänet on syntetisoitu Slakh2100:n alkuperäisen MIDI-aineiston ensimmäisestä 20 kappaleesta.
- [Dokumentaatio / ehdot](<https://mirdata.readthedocs.io/en/stable/_modules/mirdata/datasets/slakh.html>)
- [Raakadata](<https://zenodo.org/records/4603870/files/babyslakh_16k.tar.gz?download=1>)
- **Tarkistuksen laajuus** 9.12.2026 · Lähdesivu luettu kyllä, näyte avattu ei, käyttötesti tehty ei. Julkaisusivu ja mirdata-lukijan dokumentaatio tarkistettu; pakettia ei ladattu. Synteettisen äänen tuloksia ei voi sellaisenaan yleistää oikeisiin bändiäänityksiin. BabySlakh on Slakhin osajoukko. [Tarkistuksen lähde](<https://zenodo.org/records/4603870>)
- **Lukija** [mirdata](<https://github.com/mir-dataset-loaders/mirdata>) · lukija slakh · aineistoversio baby · Dokumentoitu 9.12.2026. Alustus: mirdata.initialize("slakh", version="baby"). Version-arvo valitsee aineistoversion, ei mirdata-kirjaston versiota. · [Lähde](<https://mirdata.readthedocs.io/en/stable/_modules/mirdata/datasets/slakh.html>)
- **Pääkokoelma** [Slakh2100 / Slakh2100-redux](<https://zenodo.org/records/4599666>) · aineistoversio Slakh2100 original · Dokumentoitu 9.12.2026. BabySlakh sisältää alkuperäisen Slakh2100:n ensimmäiset 20 kappaletta. Slakh-kortti kattaa aineistoperheen; mirdata-suhteessa ilmoitetaan erikseen tuettu redux-versio. · [Lähde](<https://zenodo.org/records/4603870>)

### [Slakh2100 / Slakh2100-redux](<https://zenodo.org/records/4599666>)

Lakh MIDI v0.1:stä tuotettu moniraitainen synteettinen audio- ja MIDI-aineisto. mirdata tukee duplikaateista puhdistettua 2100-redux-versiota.

- **Formaatit** MIDI, FLAC, TAR.GZ
- **Sisältö** soitin, Metadata
- **Saatavuus** Massalataus · 2 100 alkuperäistä kappaletta, reduxissa 1 710 käytettävää kappaletta
- **Käyttöehdot** Käyttöehdoin · Aineisto: CC BY 4.0.
- **Prioriteetti** P2
- **Tarkistustila** Tarkistettu 9.12.2026
- **Käyttötavat** Analyysi, Kehitys
- **Soittimet** Basso (tarkentamaton), Rummut, Elektroniset soittimet, Kitara, Piano
- **Resurssityypit** Aineisto
- **Aiheet** Kohdistus, Soitinerottelu, Transkriptio
- **Pääsyehdot** Zenodossa jaetaan 104,3 gigatavun Slakh2100-redux-paketti. Duplikaatit on siirretty omitted-hakemistoon. BabySlakh on pienempi erillinen lataus.
- **Aineiston alkuperä** Näytepohjaisilla virtuaalisoittimilla syntetisoidut raidat ja miksaukset pohjautuvat Lakh MIDI v0.1:een.
- [Dokumentaatio / ehdot](<https://www.slakh.com/>)
- [Raakadata](<https://zenodo.org/records/4599666/files/slakh2100_flac_redux.tar.gz?download=1>)
- **Tarkistuksen laajuus** 9.12.2026 · Lähdesivu luettu kyllä, näyte avattu ei, käyttötesti tehty ei. Julkaisutiedot ja lukijan dokumentaatio tarkistettiin. Paketteja ei ladattu. Redux sisältää erillisen omitted-jaon duplikaateille. [Tarkistuksen lähde](<https://zenodo.org/records/4599666>)
- **Osajoukko** [BabySlakh](<https://zenodo.org/records/4603870>) · aineistoversio Slakh2100 original · Dokumentoitu 9.12.2026. BabySlakh sisältää alkuperäisen Slakh2100:n ensimmäiset 20 kappaletta. Slakh-kortti kattaa aineistoperheen; mirdata-suhteessa ilmoitetaan erikseen tuettu redux-versio. · [Lähde](<https://zenodo.org/records/4603870>)
- **Lukija** [mirdata](<https://github.com/mir-dataset-loaders/mirdata>) · lukija slakh · aineistoversio 2100-redux · Dokumentoitu 9.12.2026. Lukijan oletusversio on 2100-redux. Erotettava alkuperäisestä Slakh2100-julkaisusta ja BabySlakhista. · [Lähde](<https://mirdata.readthedocs.io/en/stable/_modules/mirdata/datasets/slakh.html>)
- **Lähdeaineisto** [Lakh MIDI Dataset](<https://colinraffel.com/projects/lmd/>) · aineistoversio Lakh MIDI v0.1 · Dokumentoitu 9.12.2026. Slakhin yksittäiset MIDI-raidat on syntetisoitu Lakh MIDI Dataset v0.1:stä. Johdannaisaineistoa ei lasketa alkuperäisestä riippumattomaksi korpukseksi. · [Lähde](<https://zenodo.org/records/4599666>)

### [Freesound Loop Dataset](<https://zenodo.org/records/3967852>)

9 455 WAV-looppia sekä tempo-, sävellaji-, genre- ja soitinnustietoja. Noin 3 000 loopista on ihmisten annotaatioita; muu tieto sisältää myös algoritmista analyysia ja tekstimetadatasta johdettuja tietoja.

- **Formaatit** WAV, JSON, ZIP
- **Sisältö** soitin, Metadata, analyysi
- **Saatavuus** Massalataus · 9 455 looppia ja erillinen annotaatiopaketti
- **Käyttöehdot** Käyttöehdoin · Zenodon julkaisutietueessa on CC BY 4.0 -merkintä. Äänitteiden Creative Commons -lisenssit ovat loop-kohtaisia ja ne on kirjattu FSL10K-paketin metadata.json-tiedostoon.
- **Prioriteetti** P1
- **Tarkistustila** Tarkistettu 9.12.2026
- **Käyttötavat** Analyysi, Kehitys
- **Soittimet** Basso (tarkentamaton), Rummut, Elektroniset soittimet, Kitara
- **Resurssityypit** Aineisto
- **Aiheet** Rytmi, Groove, Annotointi
- **Pääsyehdot** Zenodossa erillinen annotations.zip (1,6 MB) ja FSL10K.zip (8,8 GB).
- **Aineiston alkuperä** Freesound-looppeja sekä ihmisannotaatioita, koneellista analyysia ja tekstimetadatasta johdettuja tietoja.
- [Dokumentaatio / ehdot](<https://zenodo.org/records/3967852>)
- [Raakadata](<https://zenodo.org/records/3967852/files/annotations.zip?download=1>)
- [Annotointi- ja analyysikoodi](<https://github.com/aframires/freesound-loop-annotator>)
- **Tarkistuksen laajuus** 9.12.2026 · Lähdesivu luettu kyllä, näyte avattu ei, käyttötesti tehty ei. Julkaisusivu tarkistettu, ZIP-tiedostoja ei avattu. Pieni annotaatiopaketti ei yksin korvaa loop-kohtaista lisenssimetadataa. Tarkistetussa mirdata-lukijaluettelossa ei ollut tämän aineiston lukijaa. [Tarkistuksen lähde](<https://zenodo.org/records/3967852>)
- **Aineiston työkalu** [Freesound Loop Annotator](<https://github.com/aframires/freesound-loop-annotator>) · Dokumentoitu 9.12.2026. Alkuperäinen annotointityökalu ja aineiston analyysi-/benchmark-koodi. Julkisen palvelun ylläpito on päättynyt; yhteys tarkoittaa saatavilla olevaa koodia. · [Lähde](<https://github.com/aframires/freesound-loop-annotator>)

### [IDMT-SMT-Bass-Single-Track](<https://www.idmt.fraunhofer.de/en/publications/datasets/bass_lines.html>)

17 bassolinjaa eri tyyleistä. Nuoteille on onset-, offset-, pitch-, kieli- ja nauhatiedot sekä näppäily- ja ilmaisutekniikoiden merkintöjä.

- **Formaatit** ZIP, ääni
- **Sisältö** soitin, Metadata, analyysi
- **Saatavuus** Massalataus · 17 bassolinjaa ja nuottikohtaiset annotaatiot
- **Käyttöehdot** Rajoitettu · Aineisto on CC BY-NC-ND 4.0: nimeäminen, ei-kaupallisuus ja muunnelmien jakamisrajoitus.
- **Prioriteetti** P2
- **Tarkistustila** Tarkistettu 9.12.2026
- **Käyttötavat** Analyysi, Kehitys
- **Soittimet** Sähköbasso
- **Resurssityypit** Aineisto
- **Aiheet** Soittotekniikka, Annotointi, Transkriptio
- **Pääsyehdot** Virallisen sivun kautta ladattava aineisto Zenodossa.
- **Aineiston alkuperä** Esitetyt bassolinjat, joihin on liitetty nuotti- ja soittotekniikka-annotaatioita.
- [Dokumentaatio / ehdot](<https://zenodo.org/records/7544099>)
- [Raakadata](<https://zenodo.org/records/7544099/files/IDMT-SMT-BASS-SINGLE-TRACKS.zip?download=1>)
- **Tarkistuksen laajuus** 9.12.2026 · Lähdesivu luettu kyllä, näyte avattu ei, käyttötesti tehty ei. Fraunhoferin sisältö- ja lisenssitiedot tarkistettu; arkistoa ei ladattu. Zenodon avainsanojen perusteella ei oleteta kaikkien mainittujen formaattien sisältyvän pakettiin. [Tarkistuksen lähde](<https://www.idmt.fraunhofer.de/en/publications/datasets/bass_lines.html>)

### [FiloBass](<https://aim-qmul.github.io/FiloBass/>)

Jazzbassolinjojen tutkimusaineisto, jossa on esitykseen kohdistettuja nuotinnoksia ja Soundslice-esikatseluja. Projektin mukaan kokonaisuus vastaa noin viittä tuntia ääntä.

- **Genret** Jazz
- **Formaatit** ZIP, Verkko
- **Sisältö** soitin, analyysi
- **Saatavuus** Massalataus · Noin viisi tuntia jazzbassolinjoja
- **Käyttöehdot** Rajoitettu · Omat rajatut ehdot: vain ei-kaupallinen tutkimus, henkilö- ja tutkimusryhmäkohtainen ei-siirrettävä lupa. Aineistoa tai sen toisintamisen mahdollistavaa dataa ei saa julkaista tai jakaa kolmansille ilman kirjallista lupaa. Zenodo-tietueessa on lisäksi CC BY 4.0 -merkintä. Julkaisijan ilmoittamat ehdot ovat ristiriidassa, joten varmista käyttöoikeus aineiston ylläpitäjältä.
- **Prioriteetti** P2
- **Tarkistustila** Tarkistettu 9.12.2026
- **Käyttötavat** Analyysi, Kehitys
- **Soittimet** Basso (tarkentamaton)
- **Resurssityypit** Aineisto
- **Aiheet** Kohdistus, Transkriptio
- **Pääsyehdot** Projektisivu ohjaa esikatseluihin ja aineistolataukseen. Käyttö on rajattu projektin tutkimusehdoissa.
- **Aineiston alkuperä** Nuotinnokset on kohdistettu jazzbasson esitysäänitteisiin.
- [Dokumentaatio / ehdot](<https://zenodo.org/records/10069709>)
- **Tarkistuksen laajuus** 9.12.2026 · Lähdesivu luettu kyllä, näyte avattu ei, käyttötesti tehty ei. Projektisivu ja sen käyttöehdot tarkistettu; aineistoarkistoa tai Soundslice-esimerkkejä ei avattu. Ei avoin CC-aineisto eikä oletusarvoinen vapaasti jaettavien harjoitusten lähde. [Tarkistuksen lähde](<https://aim-qmul.github.io/FiloBass/>)

## Jazz &amp; fakebook

### [OpenJazzBook](<https://openjazzbook.com/>)

Jazzteemojen, soolojen ja vaihtoehtoisten nuottien yhteisöarkisto. Hyvä kappaleiden vertailuun.

- **Genret** Jazz, latin, fusion
- **Formaatit** Verkkonuotti, transkriptio
- **Sisältö** Melodia, Soinnut, Soolo
- **Saatavuus** Verkkokäyttö · Tuhansia standardeja
- **Käyttöehdot** Tarkistettava · Ilmainen opetuskäyttöön tarkoitettu arkisto; ei osoitus uudelleenjulkaisuluvasta.
- **Prioriteetti** P2
- **Tarkistustila** Tarkistettu 9.12.2026
- **Käyttötavat** Harjoittelu, Yhteissoitto
- **Resurssityypit** Lead sheet -kokoelma
- **Aiheet** Ohjelmisto

### [Modern Jazz Fake Book](<https://effendi.me/jazz/>)

Modernien ja vanhojen jazzteemojen nuotit. MusicXML-käännöksissä voi olla taittovirheitä.

- **Genret** Jazz, modern jazz, fusion
- **Formaatit** PDF, MusicXML
- **Sisältö** Melodia, Soinnut
- **Saatavuus** Yksittäislataus · Yli 400 kappaletta
- **Käyttöehdot** Tarkistettava · Sivusto jakaa ilmaiseksi, mutta modernien teosten oikeuksia ei ole selvitetty. Ei automaattiseen julkiseen julkaisuun.
- **Prioriteetti** P1
- **Tarkistustila** Tarkistettu 9.12.2026

### [JazzLeadSheet.com](<https://jazzleadsheet.com/>)

Ilmaisia standardeja, selaimessa transponointi, kuuntelu ja kuvana tallentaminen.

- **Genret** Jazz, latin, fusion
- **Formaatit** Verkkonuotti, JPG, MIDI
- **Sisältö** Melodia, Soinnut, soitin
- **Saatavuus** Verkkokäyttö · Kasvava kokoelma
- **Käyttöehdot** Tarkistettava · Palvelun ilmainen käyttö ei anna yleistä bulk- tai uudelleenjakeluoikeutta.
- **Prioriteetti** P2
- **Tarkistustila** Tarkistettu 9.12.2026
- **Käyttötavat** Harjoittelu, Yhteissoitto
- **Resurssityypit** Lead sheet -kokoelma
- **Aiheet** Ohjelmisto

### [Freed Jazz](<https://freedjazz.org/>)

Varhaisia jazzstandardeja ja uusia lead sheet -nuotinnoksia; hyvä PD-lähtöaineisto.

- **Genret** Jazz, swing, Tin Pan Alley
- **Formaatit** Lead sheet
- **Sisältö** Melodia, Soinnut
- **Saatavuus** Yksittäislataus · 52 kappaletta tarkistushetkellä
- **Käyttöehdot** Käyttöehdoin · Public domain Yhdysvalloissa; Suomen/EU:n suoja-aika voi olla eri. Tarkista tekijät ja sovitus.
- **Prioriteetti** P1
- **Tarkistustila** Tarkistettu 9.12.2026

### [Public Domain Christmas Jazz Fakebook](<https://gigbooks.freemusiced.org/>)

Perinteisten joululaulujen jazzharmonisointeja C-, Bb-, Eb- ja bassoavaimelle. Myös lähdetiedostoja.

- **Genret** Jazz, joulu, laulumusiikki
- **Formaatit** PDF, MuseScore, ZIP
- **Sisältö** Melodia, Soinnut
- **Saatavuus** Massalataus · Kokonainen fakebook
- **Käyttöehdot** Käyttöehdoin · Sovituskokoelma CC BY-NC-SA 4.0; tarkista sävellysoikeudet Suomessa.
- **Prioriteetti** P1
- **Tarkistustila** Tarkistettu 9.12.2026

### [JazzStandards.com](<https://www.jazzstandards.com/>)

Kappaleiden historia, säveltäjät, teoria, musiikilliset kuvaukset ja levytyssuosituksia. Ei varsinainen ladattava nuottikokoelma.

- **Genret** Jazz, standardit
- **Formaatit** Verkko, Metadata
- **Sisältö** Metadata, analyysi
- **Saatavuus** Verkkokäyttö · Jazzstandardien viite- ja historiatietoa
- **Käyttöehdot** Rajoitettu · Sivusto ilmoittaa kaikki oikeudet pidätetyiksi. Käytä viitelähteenä; kopiointiin ja uudelleenjakeluun tarvitaan erillinen oikeus.
- **Prioriteetti** P2
- **Tarkistustila** Tarkistettu 9.12.2026
- [Dokumentaatio / ehdot](<https://www.jazzstandards.com/>)

### [Real Book ADEIDJ Vol. 1](<https://toskyrecords.com/2026/11/23/real-book-adeidj-vol-1-free-download/>)

Italialaisten jazzartistien originaalisävellysten lead sheetit, joissa on teema, sointumerkit ja kappalemuoto. Julkaisija tarjoaa kirjan maksuttomana PDF-latauksena.

- **Genret** Jazz, italialainen
- **Formaatit** PDF, Lead sheet
- **Sisältö** Melodia, Soinnut, rakenne
- **Saatavuus** Yksittäislataus · 80 italialaista jazzsävellystä yhtenä PDF-kirjana
- **Käyttöehdot** Tarkistettava · ADEIDJ:n kirja on maksuton ladata. Julkaisusivun mukaan kustantajat omistavat sävellysten oikeudet ja teokset on otettu kirjaan luvalla. Yleistä uudelleenkäyttölisenssiä ei ilmoiteta.
- **Prioriteetti** P1
- **Tarkistustila** Tarkistettu 9.12.2026
- **Käyttötavat** Harjoittelu, Yhteissoitto
- **Resurssityypit** Lead sheet -kokoelma
- **Aiheet** Ohjelmisto
- **Pääsyehdot** Kirja on ladattavissa maksutta ilman sähköpostiosoitetta.
- [Dokumentaatio / ehdot](<https://toskyrecords.com/2026/11/23/real-book-adeidj-vol-1-free-download/>)
- [Raakadata](<https://tosky-edu.s3.us-east-1.amazonaws.com/ADEIDJ_Real_Book_Vol1.pdf>)
- [Toskyn ajoitusharjoitus ja moniraitasessio](<https://toskyrecords.com/educational-resources/>)

### [The Contrafact Book](<https://contrafact.altervista.org/info.php>)

Uusia melodioita jazzstandardien harmonioiden pohjalta. Julkaisijan indeksoidusta aineistosta löytyi PDF-näyte All the Stings You Are. Lähetysohje pyytää MusicXML-tiedostoa, mutta yleisölle tarkoitettua MusicXML-latausta ei varmistettu.

- **Genret** Jazz, standardit
- **Formaatit** PDF, Lead sheet
- **Sisältö** Melodia, Soinnut
- **Saatavuus** Yksittäislataus · Teoskohtaisia jazz-lead sheetejä
- **Käyttöehdot** Käyttöehdoin · Teokset lisensoidaan tekijäkohtaisesti. Esimerkki-PDF:n merkintä on CC BY-SA 4.0. Info-sivun erillinen CC BY-SA 4.0 -merkintä koskee sivuston omaa sisältöä.
- **Prioriteetti** P2
- **Tarkistustila** Tarkistettu 9.12.2026
- **Käyttötavat** Harjoittelu, Yhteissoitto
- **Resurssityypit** Lead sheet -kokoelma
- **Aiheet** Harmonia, Ohjelmisto
- [Dokumentaatio / ehdot](<https://contrafact.altervista.org/info.php>)
- [Raakadata](<https://contrafact.altervista.org/tune/006-ALL_THE_STINGS_YOU_ARE/ALL_THE_STINGS_YOU_ARE.pdf>)

### [University of North Texas Jazz Studies Chart Library](<https://digital.library.unt.edu/explore/collections/UNTJCL/>)

UNT:n Jazz Studies -yhtyeiden käyttämiä partituureja ja stemmoja 1960-luvun lopulta alkaen. Kokoelmaa selataan kohteittain. Esimerkkikohteessa on IIIF-manifesti sivukuville.

- **Genret** Jazz, big band
- **Formaatit** Kuva, IIIF
- **Sisältö** Partituuri, soitin, sovitus
- **Saatavuus** Verkkokäyttö · Big band -partituuri- ja stemmaskannauksia
- **Käyttöehdot** Tarkistettava · Katso käyttöehdot ja oikeudet kunkin kohteen omista tiedoista. Kokoelman kattavaa uudelleenkäyttölupaa tai yhteistä PDF-latausta ei varmistettu.
- **Prioriteetti** P2
- **Tarkistustila** Tarkistettu 9.12.2026
- **Käyttötavat** Yhteissoitto, Analyysi
- **Soittimet** Big band
- **Resurssityypit** Partituurit ja stemmat
- **Aiheet** Ohjelmisto
- [Dokumentaatio / ehdot](<https://digital.library.unt.edu/ark:/67531/metadc2588895/>)

### [Fredrik Lundin – Lead Sheets &amp; Scores](<https://fredriklundin.com/lead-sheets-scores-for-download>)

Säveltäjän oma kokoelma lead sheetejä, partituureja, stemmoja ja kuunteluesimerkkejä. Montmartre on lead sheet; No Need to Cry on laulun, baritonisaksofonin, kitaran, basson ja rumpujen partituuri. Sopii modernin jazzin, bluesin ja pohjoismaisen repertuaarin bändiharjoitteluun.

- **Genret** Jazz, blues
- **Formaatit** PDF, Lead sheet, ääni
- **Sisältö** Melodia, Soinnut, Partituuri, soitin
- **Saatavuus** Yksittäislataus · Sävellykset ja yhtyenootit kappaleittain
- **Käyttöehdot** Käyttöehdoin · Tekijä sallii musiikkinsa maksuttoman käytön ja pyytää esitykset ilmoitettavaksi käyttäjän tekijänoikeusjärjestölle. Yleistä avointa uudelleenjakelu- tai muokkauslisenssiä ei varmistettu.
- **Prioriteetti** P1
- **Tarkistustila** Tarkistettu 9.12.2026
- **Käyttötavat** Yhteissoitto, Harjoittelu, Analyysi
- **Soittimet** Basso (tarkentamaton), Rummut, Kitara, Piano, Saksofoni, Pasuuna, Trumpetti, Laulu
- **Resurssityypit** Lead sheet -kokoelma, Partituurit ja stemmat
- **Aiheet** Ohjelmisto, Yhtyeharjoittelu
- **Pääsyehdot** Maksuttomat nuottilinkit ja kuunteluesimerkit. Sivulla on kappalekohtaisia PDF-latauslinkkejä.
- **Tarkistuksen laajuus** 9.12.2026 · Lähdesivu luettu kyllä, näyte avattu ei, käyttötesti tehty ei. Pääsivu, käyttöohje ja esimerkkikappaleiden kuvaukset tarkistettiin. Montmartre- ja No Need to Cry -PDF-linkit löytyivät, mutta niiden avaaminen epäonnistui web-työkalussa. PDF-sisältöjä ei tarkastettu. [Tarkistuksen lähde](<https://fredriklundin.com/lead-sheets-scores-for-download>)

### [jazzleadsheets.com – Second Floor Music](<https://jazzleadsheets.com/>)

Don Sicklerin palvelu tarjoaa jazzin lead sheetejä, transkriptioita, sovituksia ja Minus You -harjoitustaustoja. Visitation on esimerkki C-, B♭-, E♭- ja bassoavainversioista sekä Paul Chambersin bassosoolotranskriptiosta.

- **Genret** Jazz
- **Formaatit** PDF, Lead sheet, ääni
- **Sisältö** Melodia, Soinnut, Soolo, säestys
- **Saatavuus** Osin ilmainen · Julkisia ääninäytteitä ja maksullisia jazznuotteja
- **Käyttöehdot** Rajoitettu · Julkaisijan kaupallista nuotti- ja äänisisältöä. Yleistä avointa lisenssiä tai uudelleenjakeluoikeutta ei varmistettu.
- **Prioriteetti** P1
- **Tarkistustila** Tarkistettu 9.12.2026
- **Käyttötavat** Yhteissoitto, Harjoittelu, Analyysi
- **Soittimet** Basso (tarkentamaton), Rummut, Kitara, Piano, Saksofoni, Trumpetti, Laulu
- **Resurssityypit** Lead sheet -kokoelma, Transkriptiokokoelma, Harjoitustaustat
- **Aiheet** Ohjelmisto, Transkriptio
- **Pääsyehdot** Maksulliset lataukset oston jälkeen; julkisia kuvauksia ja ääninäytteitä.
- [Dokumentaatio / ehdot](<https://jazzleadsheets.com/visitation.html>)
- **Tarkistuksen laajuus** 9.12.2026 · Lähdesivu luettu kyllä, näyte avattu ei, käyttötesti tehty ei. Visitation-tuotesivun sisältö, versiot ja ostamisen jälkeinen saatavuus tarkistettiin. Materiaalia ei ostettu, nuottitiedostoja ei avattu eikä harjoitustaustojen toistoa testattu. [Tarkistuksen lähde](<https://jazzleadsheets.com/visitation.html>)

### [Learn2PlayJazz – Free Band Charts](<https://www.learn2playjazz.com/freebandcharts>)

Buster Birchin kahdeksan originaalisävellyksen joustavat bändisovitukset. Tarjolla partituuri, eri soittimille tehty melodia- ja harmoniastemma, kokonaan nuotinnettu rytmisektio sekä kuunteluesimerkkejä. Esimerkkejä ovat Funky Fourteen, Major General Mambo ja Sunny Honeymoon.

- **Genret** Jazz, funk, latin
- **Formaatit** PDF, ääni
- **Sisältö** Partituuri, Melodia, soitin, sovitus
- **Saatavuus** Yksittäislataus · Kahdeksan joustavaa bändisovitusta
- **Käyttöehdot** Tarkistettava · Tekijä tarjoaa sovitukset maksutta kirjautuneille. Yleistä avointa uudelleenjakelu- tai aineistolisenssiä ei varmistettu.
- **Prioriteetti** P1
- **Tarkistustila** Tarkistettu 9.12.2026
- **Käyttötavat** Yhteissoitto, Harjoittelu
- **Soittimet** Sekakokoonpano, Rytmisektio
- **Resurssityypit** Partituurit ja stemmat
- **Aiheet** Yhtyeharjoittelu, Ohjelmisto
- **Pääsyehdot** Ilmainen käyttäjätili vaaditaan score- ja parts-PDF:ien lataamiseen; maksullista VIP-jäsenyyttä ei vaadita. PDF:t A4- ja Letter-koossa. Oppikirjat ovat erillisiä maksullisia tuotteita.
- **Tarkistuksen laajuus** 9.12.2026 · Lähdesivu luettu kyllä, näyte avattu ei, käyttötesti tehty ei. Alkuperäinen sivu vahvistaa kahdeksan sovitusta, formaatit, joustavat stemmat ja kirjautumisvaatimuksen. Kirjautumista ei tehty, tiedostoja ei ladattu eikä äänisoitinta testattu. [Tarkistuksen lähde](<https://www.learn2playjazz.com/freebandcharts>)

### [Reginald Chapman – Charts &amp; Scores](<https://www.reginaldchapman.com/charts>)

Tekijän omia combo-, lead sheet- ja suurempia sovituksia. Starting Now tarjoaa C-, B♭- ja bassoavainversiot. BBish Combo on trumpetille, pasuunalle, tenorisaksofonille, pianolle, bassolle ja rummuille. Hakemisto ilmoittaa PDF- ja muokattavia MusicXML-versioita valikoiduista sovituksista.

- **Genret** Jazz
- **Formaatit** PDF, Lead sheet
- **Sisältö** Melodia, Soinnut, Partituuri, soitin
- **Saatavuus** Osin ilmainen · Lead sheetit, combo- ja suuremmat sovitukset
- **Käyttöehdot** Tarkistettava · Tekijän julkaisema nuottikatalogi. Maksuttomuudesta tai muokattavasta tiedostomuodosta ei päätellä avointa lisenssiä; yleistä uudelleenjakelulupaa ei varmistettu.
- **Prioriteetti** P2
- **Tarkistustila** Tarkistettu 9.12.2026
- **Käyttötavat** Yhteissoitto, Harjoittelu, Analyysi
- **Soittimet** Basso (tarkentamaton), Rummut, Kitara, Piano, Saksofoni, Pasuuna, Trumpetti
- **Resurssityypit** Lead sheet -kokoelma, Partituurit ja stemmat
- **Aiheet** Yhtyeharjoittelu, Ohjelmisto
- **Pääsyehdot** Luettelossa on maksuttomia ja maksullisia nuotteja. Starting Now ja BBish Combo oli merkitty maksuttomiksi. Hakemisto mainitsee MusicXML-versiot, mutta yksittäisiä tiedostoja ei avattu.
- [Dokumentaatio / ehdot](<https://www.reginaldchapman.com/shop/starting-now-lead-sheet>)
- [BBish Combo](<https://www.reginaldchapman.com/shop/bbish-combo>)
- **Tarkistuksen laajuus** 9.12.2026 · Lähdesivu luettu kyllä, näyte avattu ei, käyttötesti tehty ei. Yleissivu sekä Starting Now- ja BBish Combo -tuotesivut tarkistettiin. MusicXML-versioista saatiin yleissivun ja alkuperäissivun hakutuloksen näyttö, mutta suoria tiedostoja ei avattu. Kassatoimitusta ei testattu. [Tarkistuksen lähde](<https://www.reginaldchapman.com/charts>)

### [Steve Coleman / M-Base – Scores ja sävellysanalyysit](<https://m-base.com/scores/>)

Cross-Fade- ja Neutral Zone -teosten sivut yhdistävät säveltäjän oman harmonisen ja rytmisen ajattelun yhteissoiton ohjeisiin. Cross-Faden sum-ajattelu kuvaa säveltasojen symmetrioita. Tekijän mukaan melodian voi soittaa millä tahansa kahdella soittimella kahden saksofonin sijaan.

- **Genret** Jazz
- **Formaatit** Verkko
- **Sisältö** analyysi, rakenne, sovitus
- **Saatavuus** Verkkokäyttö · Säveltäjän teoskohtaiset analyysit ja soitto-ohjeet
- **Käyttöehdot** Tarkistettava · Tekijän julkaisemaa opetuksellista sisältöä. Yleistä avointa lisenssiä ei varmistettu.
- **Prioriteetti** P2
- **Tarkistustila** Tarkistettu 9.12.2026
- **Käyttötavat** Yhteissoitto, Analyysi
- **Soittimet** Basso (tarkentamaton), Rummut, Sekakokoonpano, Saksofoni
- **Resurssityypit** Tietolähde
- **Aiheet** Rytmi, Harmonia, Yhtyeharjoittelu
- **Pääsyehdot** Julkiset verkkosivut ja analyysitekstit. Nuottikuvien nykyinen toimivuus jäi osittain varmistamatta; valmista PDF-pakettia ei varmennettu.
- [Dokumentaatio / ehdot](<https://m-base.com/scores/cross-fade/>)
- [Neutral Zone -analyysi](<https://m-base.com/scores/neutral-zone/>)
- **Tarkistuksen laajuus** 9.12.2026 · Lähdesivu luettu kyllä, näyte avattu ei, käyttötesti tehty ei. Teoshakemisto ja esimerkkianalyysejä avattiin. Rumpunotaation GIF-kuva jäi avaamatta. [Tarkistuksen lähde](<https://m-base.com/scores/>)

## Säestys &amp; harjoittelu

### [Impro-Visor](<https://github.com/Impro-Visor/Impro-Visor>)

Lead sheet -pohjainen improvisaatio ja tyylisäestys. Repo sisältää esimerkkejä ja parserin lähtökohdan.

- **Genret** Jazz, blues, latin
- **Formaatit** LS, MIDI
- **Sisältö** Melodia, Soinnut, säestys
- **Saatavuus** Massalataus · Ohjelma ja esimerkkikokoelma
- **Käyttöehdot** Käyttöehdoin · Ohjelman lisenssi ja kappale-esimerkkien oikeudet erikseen.
- **Prioriteetti** P1
- **Tarkistustila** Tarkistettava linkki
- **Käyttötavat** Harjoittelu, Analyysi, Kehitys
- **Resurssityypit** Sovellus
- **Aiheet** Improvisaatio, Harmonia
- [Dokumentaatio / ehdot](<https://www.cs.hmc.edu/~keller/jazz/improvisor/>)

### [iReal Pro Forums](<https://www.irealpro.com/learn/get-songs-from-the-forums/>)

Essential Playlists tuo satoja kappaleita kerralla. Ei nuottimelodiaa. iReal-sovellus itsessään maksullinen.

- **Genret** Jazz, brasilialainen, latin, blues, pop, country
- **Formaatit** iReal, HTML
- **Sisältö** Soinnut, rakenne, säestys
- **Saatavuus** Massalataus · Tuhansia sointukarttoja
- **Käyttöehdot** Tarkistettava · Ilmaiset käyttäjäjaot; lisenssiä bulk-jatkokäytölle ei oleteta.
- **Prioriteetti** P1
- **Tarkistustila** Tarkistettu 9.12.2026
- **Käyttötavat** Harjoittelu, Yhteissoitto
- **Resurssityypit** Tietolähde
- **Aiheet** Komppaus, Soinnut
- [Dokumentaatio / ehdot](<https://www.irealpro.com/forums>)

### [JJazzLab – song collections](<https://www.jjazzlab.org/en/resources/>)

Valmiita iReal-pohjaisia kappalekokoelmia sekä artistikohtaisia settejä. Hyvä nopeaan säestysprototyyppiin.

- **Genret** Jazz, pop, brasilialainen, funk
- **Formaatit** SNG, ZIP
- **Sisältö** Soinnut, rakenne, säestys
- **Saatavuus** Massalataus · Jazz 1460, pop 400, brasilialainen 220
- **Käyttöehdot** Tarkistettava · Ohjelmiston avoimuus ei koske automaattisesti jaettujen kappaleiden oikeuksia.
- **Prioriteetti** P1
- **Tarkistustila** Tarkistettu 9.12.2026
- **Käyttötavat** Harjoittelu, Yhteissoitto
- **Resurssityypit** Harjoitustaustat
- **Aiheet** Komppaus
- [Dokumentaatio / ehdot](<https://www.jjazzlab.org/>)

### [PG Music Forums](<https://www.pgmusic.com/forums/>)

Etsi luvallisesti jaettuja BIAB-tiedostoja. M-alkuiset kappaletiedostot sisältävät yleensä melodian; S-alkuiset eivät.

- **Genret** Jazz, country, pop, blues, latin
- **Formaatit** MGU, SGU, BIAB
- **Sisältö** Soinnut, rakenne, säestys, Melodia
- **Saatavuus** Yhteisö · Käyttäjien kappaleita
- **Käyttöehdot** Tarkistettava · BIAB maksullinen; tiedostojen saatavuus, käyttäjäehdot ja oikeudet tarkistettava.
- **Prioriteetti** P2
- **Tarkistustila** Tarkistettava linkki
- [Dokumentaatio / ehdot](<https://www.pgmusic.com/techfaq14.htm>)

### [Band-in-a-Box Groups.io](<https://band-in-a-box.groups.io/g/main>)

Yhteisö- ja arkistoehdokas. Pääsy voi edellyttää jäsenyyttä; tiedostoja ei tässä tarkistettu.

- **Genret** Jazz, pop, country, blues
- **Formaatit** MGU, SGU, BIAB
- **Sisältö** Soinnut, rakenne, säestys, Melodia
- **Saatavuus** Yhteisö · Mahdolliset käyttäjäarkistot
- **Käyttöehdot** Tarkistettava · Tarkista ryhmän säännöt, käyttöoikeudet ja tiedostojen saatavuus.
- **Prioriteetti** P3
- **Tarkistustila** Tarkistettava linkki

### [Southern California Recorder Society – Play At Home](<https://www.socalrecorders.com/play-at-home>)

Nokkahuiluyhtyeen partituureja ja stemmoja sekä synteettisiä Sibelius-harjoitusäänitteitä. Moniin teoksiin on erillinen hidas MP3. Baroque-kokoelmassa esimerkiksi Buxtehuden Fugue in G Major (ATB) ja Corellin sonaattiosia.

- **Genret** klassinen, vanha musiikki
- **Formaatit** Nuotti, MP3
- **Sisältö** Partituuri, soitin, säestys
- **Saatavuus** Yksittäislataus · Nuotit ja Sibelius-taustat teoksittain
- **Käyttöehdot** Käyttöehdoin · Sivuston mukaan teokset ovat tekijänoikeuden ulkopuolella tai mukana elävien säveltäjien luvalla. Tarkista kunkin edition oikeudet käyttötarkoituksesi ja maasi mukaan.
- **Prioriteetti** P1
- **Tarkistustila** Tarkistettu 9.12.2026
- **Käyttötavat** Harjoittelu, Yhteissoitto
- **Soittimet** Nokkahuilu, Alttonokkahuilu, Bassonokkahuilu, Sopraanonokkahuilu, Tenorinokkahuilu
- **Resurssityypit** Partituurit ja stemmat, Harjoitustaustat
- **Aiheet** Yhtyeharjoittelu, Ohjelmisto
- **Pääsyehdot** Materiaalit tarjotaan maksutta. Latauslinkkejä muun muassa Google Driveen.
- **Aineiston alkuperä** Harjoitustaustat on tuotettu Sibelius-ohjelmalla.
- [Dokumentaatio / ehdot](<https://www.socalrecorders.com/play-at-home-baroque>)
- **Tarkistuksen laajuus** 9.12.2026 · Lähdesivu luettu kyllä, näyte avattu ei, käyttötesti tehty ei. Pääsivu ja Baroque-kokoelman lataus- ja MP3-linkit tarkistettiin. Google Drive -paketteja ei avattu eikä ääniä kuunneltu. Ihmisesityksen mikroajoituksesta ei voi päätellä mitään synteettisen harjoitusäänen perusteella. [Tarkistuksen lähde](<https://www.socalrecorders.com/play-at-home>)

### [RecorderDots](<https://recorderdots.com/>)

Nokkahuilukonsortin nuotteja ja selainmikseri oman stemman mykistämiseen. Sivusto ilmoittaa myös 60 ja 80 prosentin harjoittelutempot. Ilmaisena esimerkkinä Susaton Dansereye-katkelmat.

- **Genret** klassinen, vanha musiikki
- **Formaatit** PDF, Verkko, ääni
- **Sisältö** Partituuri, soitin, säestys
- **Saatavuus** Osin ilmainen · Konsorttinuotit ja kappalekohtainen mikseri
- **Käyttöehdot** Tarkistettava · Avointa uudelleenkäyttölisenssiä ei vahvistettu. Maksuton esimerkki ei tarkoita lupaa nuottien uudelleenjulkaisuun tai dataset-käyttöön.
- **Prioriteetti** P1
- **Tarkistustila** Tarkistettu 9.12.2026
- **Käyttötavat** Harjoittelu, Yhteissoitto
- **Soittimet** Nokkahuilu
- **Resurssityypit** Partituurit ja stemmat, Harjoitustaustat
- **Aiheet** Yhtyeharjoittelu, Prima vista
- **Pääsyehdot** Osa esimerkeistä maksuttomia; täysi sisältö jäsenyydellä.
- [Dokumentaatio / ehdot](<https://recorderdots.com/susato-dansereye-complete-for-recorders-part-1/>)
- [Susaton maksuton nuotti- ja mikseriesimerkki](<https://recorderdots.com/susato-dansereye-complete-for-recorders-part-1/>)
- **Tarkistuksen laajuus** 9.12.2026 · Lähdesivu luettu kyllä, näyte avattu kyllä, käyttötesti tehty ei. Pääsivu ja Susato-esimerkkisivu avattiin. Ensimmäinen nuotti-PDF avautui kaksisivuisena. Mikserin mykistys- ja tempotoimintoja ei käyttötestattu eikä ääniä kuunneltu. [Tarkistuksen lähde](<https://recorderdots.com/>)

### [Tom Gettys – MIDI Files for Early Music Players](<https://tpgettys.weebly.com/>)

Vanhan musiikin MIDI-harjoitustiedostoja ja nuottilinkkejä. Alton konkreettinen esimerkki on Loeillet'n Sonatas for Alto Recorder Op. 2, mukana nro 2 g-molli. MIDI soveltuu tempon säätöön ja stemmojen hallintaan käyttäjän omassa ohjelmistossa.

- **Genret** vanha musiikki, barokki
- **Formaatit** MIDI, Linkit
- **Sisältö** soitin, säestys
- **Saatavuus** Yksittäislataus · Vanhan musiikin MIDI-tiedostot teoksittain
- **Käyttöehdot** Tarkistettava · Kokoelman avointa lisenssiä ei vahvistettu. MIDI-tiedostojen ja erikseen linkitettyjen nuottieditioiden oikeudet on tarkistettava erikseen.
- **Prioriteetti** P1
- **Tarkistustila** Tarkistettu 9.12.2026
- **Käyttötavat** Harjoittelu, Yhteissoitto
- **Soittimet** Nokkahuilu, Alttonokkahuilu, Viola da gamba
- **Resurssityypit** Harjoitustaustat
- **Aiheet** Yhtyeharjoittelu, Ohjelmisto
- **Pääsyehdot** MIDI-tiedostot tarjotaan maksutta; nuotit löytyvät usein erillisistä IMSLP-linkeistä. Sivusto huomauttaa, ettei kaikkiin teoksiin ole maksutonta nuottia.
- [Dokumentaatio / ehdot](<https://tpgettys.weebly.com/jean-baptiste-loeillet-midifiles.html>)
- **Tarkistuksen laajuus** 9.12.2026 · Lähdesivu luettu kyllä, näyte avattu ei, käyttötesti tehty ei. Pääsivu ja Loeillet'n MIDI-tiedostolista avattiin. Tiedostolinkit ja nuottikokoelman linkki havaittiin, mutta MIDI-binaareja ei avattu, soitettu tai analysoitu. [Tarkistuksen lähde](<https://tpgettys.weebly.com/>)

### [American Recorder Society – Downloadable Music Libraries](<https://mms.americanrecorder.org/members/compositions/composition_index.php>)

Nokkahuilun PDF-nuotit ja stemmat, vaikeustasot, kokoonpanot sekä play-along-versiot, joista oma stemma puuttuu. Sopii yksin tehtävään yhtyeharjoitteluun ja kamarimusiikkiohjelmiston etsimiseen.

- **Genret** klassinen, vanha musiikki
- **Formaatit** PDF, ääni
- **Sisältö** Partituuri, soitin, säestys
- **Saatavuus** Osin ilmainen · Julkisia otteita ja jäsenille tarkoitettu nuottikirjasto
- **Käyttöehdot** Rajoitettu · Jäsenyys antaa sivun ilmoittaman käyttömahdollisuuden, mutta avointa lisenssiä tai lupaa aineiston uudelleenjakamiseen ei vahvistettu.
- **Prioriteetti** P2
- **Tarkistustila** Tarkistettu 9.12.2026
- **Käyttötavat** Harjoittelu, Yhteissoitto
- **Soittimet** Nokkahuilu, Alttonokkahuilu, Bassonokkahuilu, Sopraanonokkahuilu, Tenorinokkahuilu
- **Resurssityypit** Nuottikirjasto, Harjoitustaustat
- **Aiheet** Yhtyeharjoittelu, Ohjelmisto
- **Pääsyehdot** Täydet nuotit ja äänitteet kirjautuneille jäsenille. Julkisesti näkyvät luettelot, pikkukuvat ja ääniotteet. ARS:n ilmaiset opetussivut ovat eri kokonaisuus kuin jäsenille rajattu kirjasto.
- [Dokumentaatio / ehdot](<https://americanrecorder.org/learning_resources_for_recorde.php>)
- **Tarkistuksen laajuus** 9.12.2026 · Lähdesivu luettu kyllä, näyte avattu ei, käyttötesti tehty ei. Julkinen musiikkikirjaston indeksi ja sen pääsyoikeuskuvaus avattiin. Jäsenmateriaaleja ei ladattu, kirjautumista ei tehty eikä ääniä kuunneltu. [Tarkistuksen lähde](<https://mms.americanrecorder.org/members/compositions/composition_index.php>)

### [JazzGuitar.be – Jazz Funk Guitar](<https://www.jazzguitar.be/blog/jazz-funk-guitar/>)

Käytännön jazz-funk-komppausta: synkopoituja rytmejä, kolmisävelisiä voicingeja, mykistyksiä, liukuja ja yksittäisiä riffejä. Verkkotunnilla on nuotti- ja sointuesimerkkejä sekä kuuntelu- ja backing-harjoituksia.

- **Genret** Jazz, funk
- **Formaatit** Verkko, ääni
- **Sisältö** Soinnut, soitin, säestys
- **Saatavuus** Verkkokäyttö · Jazz-funk-kitaran verkkotunti
- **Käyttöehdot** Tarkistettava · Avointa uudelleenkäyttölisenssiä ei vahvistettu. Julkinen verkkotunti ei sellaisenaan osoita lupaa aineiston uudelleenjulkaisuun tai dataset-käyttöön.
- **Prioriteetti** P1
- **Tarkistustila** Tarkistettu 9.12.2026
- **Käyttötavat** Harjoittelu
- **Soittimet** Sähkökitara, Kitara
- **Resurssityypit** Oppitunnit
- **Aiheet** Komppaus, Synkopointi, Groove, Soittotekniikka
- **Pääsyehdot** Tämä verkkotunti on ilmainen. Sivustolla on erikseen myös maksullisia tuotteita.
- [Dokumentaatio / ehdot](<https://www.jazzguitar.be/blog/jazz-guitar-chord-rhythms/>)
- **Tarkistuksen laajuus** 9.12.2026 · Lähdesivu luettu kyllä, näyte avattu ei, käyttötesti tehty ei. Jazz-funk-tunti avattiin. Ääniä ei kuunneltu eikä PDF-versiota varmistettu. [Tarkistuksen lähde](<https://www.jazzguitar.be/blog/jazz-funk-guitar/>)

### [Ted Greene – Teaching Archive](<https://tedgreene.com/teaching/default.asp>)

PDF-opetusarkisto kitaran komppaukseen, äänenkuljetukseen, harmoniaan ja walking bass + chord -tekniikkaan. Materiaali sisältää opetusmuistiinpanoja, sointuruudukoita ja nuottia.

- **Genret** Jazz
- **Formaatit** PDF, Verkko
- **Sisältö** Soinnut, soitin
- **Saatavuus** Yksittäislataus · Teemakohtainen kitaraopetusarkisto
- **Käyttöehdot** Tarkistettava · Avointa uudelleenjulkaisulisenssiä ei vahvistettu. Osa sovituksista perustuu muiden sävellyksiin, joiden oikeudet on huomioitava erikseen.
- **Prioriteetti** P1
- **Tarkistustila** Tarkistettu 9.12.2026
- **Käyttötavat** Harjoittelu
- **Soittimet** Sähkökitara, Kitara
- **Resurssityypit** Oppitunnit, Harjoituskokoelma
- **Aiheet** Komppaus, Äänenkuljetus, Harmonia
- **Pääsyehdot** Opetusarkisto on maksutta selattavissa ja PDF:t ladattavissa.
- [Dokumentaatio / ehdot](<https://tedgreene.com/teaching/comping.asp>)
- **Tarkistuksen laajuus** 9.12.2026 · Lähdesivu luettu kyllä, näyte avattu kyllä, käyttötesti tehty ei. Opetusindeksi ja comping-osio avattiin. Walking Bass and Walking Chords -esimerkki avautui nelisivuisena PDF:nä. Kaikki materiaali ei ole tablatuuria. [Tarkistuksen lähde](<https://tedgreene.com/teaching/default.asp>)

### [Free Bass Transcriptions](<https://freebasstranscriptions.com/transcriptions/>)

Soul-, funk-, pop- ja rock-bassolinjoja tavallisena nuottikirjoituksena. Esimerkkinä Joe Dartin basso-osuus Fearless Flyersin kappaleessa Ace of Aces.

- **Genret** soul, funk, pop, rock
- **Formaatit** PDF, Nuotti
- **Sisältö** soitin, Melodia
- **Saatavuus** Yksittäislataus · Sähköbasson kappalekohtainen transkriptioarkisto
- **Käyttöehdot** Rajoitettu · Ehdot sallivat henkilökohtaisen harjoittelun ja sivuille linkittämisen. Uudelleenjulkaisu, muualle lataaminen ja myynti on kielletty. Sävellysten oikeudet ovat erillisiä.
- **Prioriteetti** P1
- **Tarkistustila** Tarkistettu 9.12.2026
- **Käyttötavat** Harjoittelu
- **Soittimet** Sähköbasso
- **Resurssityypit** Transkriptiokokoelma
- **Aiheet** Transkriptio, Prima vista
- **Pääsyehdot** Transkriptioita saa lukea ja ladata maksutta omaan harjoitteluun ja opiskeluun. Sivustolla on erikseen myös maksullisia e-kirjoja.
- [Dokumentaatio / ehdot](<https://freebasstranscriptions.com/terms/>)
- [Ace of Aces -esimerkki](<https://freebasstranscriptions.com/transcriptions/fearless-flyers-ace-of-aces/>)
- **Tarkistuksen laajuus** 9.12.2026 · Lähdesivu luettu kyllä, näyte avattu kyllä, käyttötesti tehty ei. Indeksi, kappalesivu ja käyttöehdot avattiin. Ace of Aces -PDF avautui kolmisivuisena. Transkription nuotillista virheettömyyttä ei verrattu äänitteeseen. [Tarkistuksen lähde](<https://freebasstranscriptions.com/transcriptions/>)

### [The Bassment – Transcription Archive](<https://thebassment.info/transcriptions/>)

Bassolinjoja tavallisina nuotteina ja tabulatuureina. Arkistossa voi hakea ja lajitella transkriptioita nimen tai päivämäärän mukaan.

- **Genret** funk, soul, pop
- **Formaatit** Nuotti, Tabulatuuri, PDF
- **Sisältö** soitin
- **Saatavuus** Yksittäislataus · Sähköbasson kappalekohtainen transkriptioarkisto
- **Käyttöehdot** Rajoitettu · Sivusto sallii transkriptioiden opetuskäytön. Muuhun käyttöön se edellyttää oikeudenhaltijan ja transkription tekijän lupaa.
- **Prioriteetti** P1
- **Tarkistustila** Tarkistettu 10.12.2026
- **Käyttötavat** Harjoittelu
- **Soittimet** Sähköbasso
- **Resurssityypit** Transkriptiokokoelma
- **Aiheet** Transkriptio, Prima vista
- **Pääsyehdot** Arkisto on maksuton. Kappaleluettelon näyttäminen edellyttää JavaScriptiä.
- [Tietoa maksuttomasta arkistosta](<https://thebassment.info/about/>)
- **Tarkistuksen laajuus** 10.12.2026 · Lähdesivu luettu kyllä, näyte avattu ei, käyttötesti tehty ei. Arkistosivun kuvaus ja About-sivu avattiin. JavaScriptillä ladattavaa kappaleluetteloa tai yksittäistä PDF:ää ei avattu. [Tarkistuksen lähde](<https://thebassment.info/transcriptions/>)

### [BassLessons.be – Bass Transcriptions](<https://basslessons.be/transcriptions-list.php>)

Kappalesivuilla on nuotit, tabulatuureja ja metatietoja levytyksistä ja soittajista. Luetteloa voi rajata muun muassa bassotyypin ja tahtilajin mukaan.

- **Genret** soul, funk, pop, rock, jazz, reggae
- **Formaatit** Verkko, Kuva, Nuotti, Tabulatuuri, PDF
- **Sisältö** soitin
- **Saatavuus** Verkkokäyttö · Sähköbasson ja kontrabasson kappalekohtainen arkisto
- **Käyttöehdot** Rajoitettu · Sivusto sallii henkilökohtaisen opiskelukäytön. Transkriptioiden julkaiseminen muualla edellyttää sivuston lupaa.
- **Prioriteetti** P1
- **Tarkistustila** Tarkistettu 10.12.2026
- **Käyttötavat** Harjoittelu
- **Soittimet** Sähköbasso
- **Resurssityypit** Transkriptiokokoelma
- **Aiheet** Transkriptio, Prima vista
- **Pääsyehdot** Transkriptioita voi selata maksutta selaimessa. Indeksissä on myös erikseen merkittyjä maksuttomia albumi-PDF:iä.
- [Dokumentaatio / ehdot](<https://basslessons.be/tandc.php>)
- [Wherever I Lay My Hat – kappalesivu](<https://basslessons.be/transcriptions.php?i=1254>)
- **Tarkistuksen laajuus** 10.12.2026 · Lähdesivu luettu kyllä, näyte avattu ei, käyttötesti tehty ei. Indeksi, käyttöehdot ja Marvin Gayen kappalesivu avattiin. Erillistä nuottikuvaa tai albumin PDF-latausta ei saatu avattua tarkistuksessa. [Tarkistuksen lähde](<https://basslessons.be/transcriptions-list.php>)

### [Basso Ridiculoso – bassotranskriptiot ja analyysi](<https://bassoridiculoso.blogspot.com/>)

Vanhoissa kirjoituksissa on bassolinjoja, nuottikuvia ja harjoitteluvinkkejä. Ron Carterin blueslinjaa käsittelevä kirjoitus tarkastelee sävelten suhdetta sointuihin.

- **Genret** jazz, blues, soul
- **Formaatit** Verkko, Kuva, Nuotti
- **Sisältö** soitin, analyysi
- **Saatavuus** Verkkokäyttö · Bassolinjojen transkriptioita ja nuottikohtaista analyysiä blogissa
- **Käyttöehdot** Tarkistettava · Kirjoitukset ovat vapaasti luettavissa. Nuottien uudelleenkäytön oikeuksia ei varmistettu.
- **Prioriteetti** P3
- **Tarkistustila** Tarkistettu 10.12.2026
- **Käyttötavat** Harjoittelu, Analyysi
- **Soittimet** Sähköbasso
- **Resurssityypit** Transkriptiokokoelma
- **Aiheet** Transkriptio, Prima vista
- **Pääsyehdot** Blogi on maksuton. Osa vanhoista nuottilinkeistä voi olla vanhentunut.
- [Ron Carterin blueslinjan analyysi](<https://bassoridiculoso.blogspot.com/2013/12/ron-carter-playing-blues-in-f-analyzed.html>)
- **Tarkistuksen laajuus** 10.12.2026 · Lähdesivu luettu kyllä, näyte avattu ei, käyttötesti tehty ei. Etusivu ja Ron Carter -artikkeli avattiin. Artikkelin vanhaa Dropbox-nuottia ja etusivun erillistä nuottikuvaa ei saatu avattua. [Tarkistuksen lähde](<https://bassoridiculoso.blogspot.com/>)

### [Rhythm Bass](<https://sams.fi/rhythm_bass/>)

Sähköbasson soul-, blues- ja funk-bassolinjoja tavallisina nuotteina.

- **Genret** soul, blues, funk
- **Formaatit** Nuotti
- **Sisältö** soitin
- **Saatavuus** Salasanasuojattu · Soul- ja muun rytmimusiikin bassotranskriptioita henkilökohtaiseen käyttöön
- **Käyttöehdot** Rajoitettu · Kokoelma on tarkoitettu henkilökohtaiseen käyttöön. Jatkokäytön oikeuksia ei ole varmistettu.
- **Prioriteetti** P2
- **Tarkistustila** Tarkistettava linkki
- **Käyttötavat** Harjoittelu
- **Soittimet** Sähköbasso
- **Resurssityypit** Transkriptiokokoelma
- **Aiheet** Transkriptio, Prima vista
- **Pääsyehdot** Sivusto on salasanalla suojattu.
- **Aineiston alkuperä** Käyttäjän kuvauksen mukaan kokoelma sisältää osittaisen peilin Pierre Vergerin FreeBassPart-arkistosta.

### [Flutetunes](<https://www.flutetunes.com/>)

Poikkihuilun nuotteja, asteikkoja, arpeggioita, moodeja ja duettoja. Teossivuilla on nuottien rinnalla MIDI- ja MP3-tiedostoja.

- **Genret** klassinen, folk
- **Formaatit** PDF, MIDI, MP3
- **Sisältö** Melodia, Partituuri, soitin, säestys
- **Saatavuus** Yksittäislataus · Poikkihuilun nuotit ja harjoitukset teoksittain
- **Käyttöehdot** Rajoitettu · Käyttöehdot sallivat linkittämisen HTML-sivuille. PDF-, kuva- ja äänitiedostojen suoralinkitykseen tarvitaan lupa. Tarkista aineistokohtaiset oikeudet.
- **Prioriteetti** P2
- **Tarkistustila** Tarkistettu 9.12.2026
- **Käyttötavat** Harjoittelu, Yhteissoitto
- **Soittimet** Poikkihuilu
- **Resurssityypit** Nuottikirjasto, Harjoituskokoelma
- **Aiheet** Asteikot, Soittotekniikka, Prima vista, Ohjelmisto
- **Pääsyehdot** Nuotit ja harjoitusmateriaali ovat maksutta selattavissa ja ladattavissa teossivujen kautta.
- [Dokumentaatio / ehdot](<https://www.flutetunes.com/terms.php>)
- [Poikkihuilun asteikot](<https://www.flutetunes.com/scales/>)
- **Tarkistuksen laajuus** 9.12.2026 · Lähdesivu luettu kyllä, näyte avattu ei, käyttötesti tehty ei. FAQ, käyttöehdot ja asteikkosivu tarkistettiin. Yksittäistä PDF- tai ääninäytettä ei avattu. [Tarkistuksen lähde](<https://www.flutetunes.com/>)

### [Tosky Records – Time Check ja Line for Lyons](<https://toskyrecords.com/educational-resources/>)

Time Check on rytmisen ajoituksen selainharjoitus. Line for Lyons sisältää Marco Guidolotti Quartetin erilliset ääniraidat ja Pro Tools -session miksaus- ja masterointiharjoitteluun.

- **Genret** Jazz
- **Formaatit** Verkko, ääni, ZIP
- **Sisältö** soitin, analyysi
- **Saatavuus** Verkkokäyttö · Selainharjoitus ja yhden kvartettiesityksen moniraitasessio
- **Käyttöehdot** Rajoitettu · Time Checkin avointa ohjelmistolisenssiä ei varmistettu. Moniraidat on lisensoitu henkilökohtaiseen harjoitteluun ja opetukseen. Julkinen esittäminen, jakaminen, kaupallinen käyttö ja uudelleenlataus on kielletty.
- **Prioriteetti** P2
- **Tarkistustila** Tarkistettu 9.12.2026
- **Käyttötavat** Harjoittelu, Analyysi
- **Soittimet** Sekakokoonpano
- **Resurssityypit** Sovellus, Aineisto
- **Aiheet** Rytmi, Groove
- **Pääsyehdot** Time Checkin perustoiminto on julkinen. Lisätasot ja moniraitasession maksuton lataus edellyttävät sähköpostiosoitetta.
- **Tarkistuksen laajuus** 9.12.2026 · Lähdesivu luettu kyllä, näyte avattu ei, käyttötesti tehty ei. Julkaisijan resurssisivu ja pääsyehdot tarkistettiin. Harjoitusta ei ajettu, sähköpostia ei annettu eikä moniraitapakettia ladattu. [Tarkistuksen lähde](<https://toskyrecords.com/educational-resources/>)

## Pop, rock &amp; media

### [MuseScore.com](<https://musescore.com/>)

Hae lead sheet-, melody/chords- ja piano/vocal-sovituksia. Lataus riippuu nuotista ja tilauksesta.

- **Genret** Kaikki genret
- **Formaatit** Verkkonuotti, PDF, MusicXML, MIDI
- **Sisältö** Melodia, Soinnut, Partituuri, soitin
- **Saatavuus** Osin ilmainen · Suuri yhteisökokoelma
- **Käyttöehdot** Tarkistettava · Älä kierrä latausrajoituksia; nuottikohtaiset ehdot. Avoin MuseScore Studio on eri asia.
- **Prioriteetti** P2
- **Tarkistustila** Tarkistettava linkki

### [Hooktheory TheoryTab](<https://www.hooktheory.com/theorytab>)

Interaktiivisia melodia- ja sointuanalyysejä usein kappaleen osista. Ei tavallinen tab-sivu.

- **Genret** Pop, rock, soul, funk, hip hop
- **Formaatit** Verkko, suhteellinen notaatio
- **Sisältö** Melodia, Soinnut, rakenne, soitin
- **Saatavuus** Verkkokäyttö · Yli 80 000 kappaletta palvelun mukaan
- **Käyttöehdot** Tarkistettava · Ei varmistettua ilmaista bulk-lisenssiä. Tutki viralliset API-ehdot erikseen.
- **Prioriteetti** P1
- **Tarkistustila** Tarkistettu 9.12.2026
- [Dokumentaatio / ehdot](<https://www.hooktheory.com/api/trends/docs>)

### [VGLeadSheets](<https://www.vgleadsheets.com/>)

Pelimusiikin lead sheet -kokoelma; C, F, Eb, Bb, basso ym. Lisäksi kappaleluettelo CSV:nä.

- **Genret** Videopelit, soundtrack, jazz
- **Formaatit** PDF, ZIP, CSV
- **Sisältö** Melodia, Soinnut, Metadata
- **Saatavuus** Massalataus · Kokonaiset soitinkohtaiset nuottikirjat
- **Käyttöehdot** Rajoitettu · Sivusto rajaa musiikin opetuskäyttöön; sävellykset suojattuja. Ei avoimen korpuksen materiaaliksi ilman lupaa.
- **Prioriteetti** P1
- **Tarkistustila** Tarkistettu 9.12.2026

### [8notes](<https://www.8notes.com/lead_sheets/sheet_music/>)

Nuotit, sointumerkit ja harjoittelutoiminnot; myös sovituksia.

- **Genret** Pop, folk, jazz, klassinen
- **Formaatit** Verkkonuotti, PDF, MIDI
- **Sisältö** Melodia, Soinnut, soitin
- **Saatavuus** Osin ilmainen · Genre- ja soitinkokoelmia
- **Käyttöehdot** Tarkistettava · Maksuton sisältö ja latausvaihtoehdot vaihtelevat.
- **Prioriteetti** P2
- **Tarkistustila** Tarkistettava linkki

### [Free-scores.com](<https://www.free-scores.com/>)

Eri tekijöiden nuotteja ja sovituksia; osa oikeasti avoimesti lisensoituja.

- **Genret** Kaikki genret
- **Formaatit** PDF, MIDI
- **Sisältö** Melodia, Partituuri, Soinnut
- **Saatavuus** Osin ilmainen · Suuri nuottiarkisto
- **Käyttöehdot** Tarkistettava · Tarkista kunkin nuotin tekijä ja lisenssi.
- **Prioriteetti** P2
- **Tarkistustila** Tarkistettava linkki

### [VGMusic](<https://www.vgmusic.com/>)

Vanhojen ja uusien pelien MIDI-tulkintoja. Ei valmista lead sheet -dataa.

- **Genret** Videopelit
- **Formaatit** MIDI
- **Sisältö** Melodia, säestys
- **Saatavuus** Yksittäislataus · Pelimusiikin MIDI-arkisto
- **Käyttöehdot** Tarkistettava · Fanitranskriptioiden ja sävellysten oikeudet erikseen.
- **Prioriteetti** P2
- **Tarkistustila** Tarkistettava linkki

### [BitMidi](<https://bitmidi.com/>)

Nopea selaus ja kuuntelu; tiedostojen laatu ja provenienssi vaihtelevat.

- **Genret** Pop, rock, klassinen, pelit
- **Formaatit** MIDI
- **Sisältö** Melodia, säestys, soitin
- **Saatavuus** Yksittäislataus · Suuri MIDI-arkisto
- **Käyttöehdot** Tarkistettava · Ei oletusta teosten tai MIDI-tulkintojen avoimuudesta.
- **Prioriteetti** P3
- **Tarkistustila** Tarkistettava linkki

## Folk &amp; etno

### [ABCnotation.com](<https://abcnotation.com/>)

ABC-formaatin dokumentaatio ja laaja sävelmä-/kokoelmahaku. Hyvä lähteiden löytämiseen.

- **Genret** Folk, trad, kelttiläinen, maailmanmusiikki
- **Formaatit** ABC
- **Sisältö** Melodia, Soinnut, Metadata
- **Saatavuus** Hakemisto · Useita ABC-kokoelmia
- **Käyttöehdot** Tarkistettava · Seuraa alkuperäisten ABC-kokoelmien ehtoja.
- **Prioriteetti** P1
- **Tarkistustila** Tarkistettava linkki
- [Dokumentaatio / ehdot](<https://abcnotation.com/wiki/abc:standard:v2.1>)

### [The Session](<https://thesession.org/>)

Erillinen raakadatavarasto sävelmille ja asetuksille; vahva tunniste- ja variaatiomalli.

- **Genret** Irlantilainen, kelttiläinen folk
- **Formaatit** ABC, CSV, JSON
- **Sisältö** Melodia, Metadata
- **Saatavuus** Massalataus · Yhteisön sävelmäversiot
- **Käyttöehdot** Käyttöehdoin · ODbL + nimenomainen LLM-käytön kielto (rajattu saavutettavuuspoikkeus). Pidä poissa LLM/RAG-polusta ilman erillistä lupaa.
- **Prioriteetti** P1
- **Tarkistustila** Tarkistettu 9.12.2026
- [Dokumentaatio / ehdot](<https://github.com/adactio/TheSession-data/blob/main/LICENSE.md>)
- [Raakadata](<https://github.com/adactio/TheSession-data>)

### [FolkTuneFinder](<https://www.folktunefinder.com/>)

Hae nuoteilla ja nimellä; hyödyllinen sävelmäidentiteetin vertailuun.

- **Genret** Folk, trad
- **Formaatit** ABC, Verkkonuotti
- **Sisältö** Melodia, soitin
- **Saatavuus** Verkkokäyttö · Sävelmähaku
- **Käyttöehdot** Tarkistettava · Lähdekohtaiset oikeudet ja haku-/API-ehdot.
- **Prioriteetti** P2
- **Tarkistustila** Tarkistettava linkki

### [FolkTune.org](<https://www.folktune.org/>)

Yhdistää eri ABC-sivustoja; alkuperäiset lähdelinkit. Hyvä duplikaattien ja variaatioiden tutkimiseen.

- **Genret** Folk, trad
- **Formaatit** ABC
- **Sisältö** Melodia, Metadata
- **Saatavuus** Hakemisto · Noin 200 000 sävelmäversiota
- **Käyttöehdot** Tarkistettava · Keskitetty hakemisto ei tee lähdesävelmistä automaattisesti avoimia.
- **Prioriteetti** P2
- **Tarkistustila** Tarkistettu 9.12.2026

### [Traditional Tune Archive](<https://tunearch.org/>)

Sävelmähistoriaa, vaihtoehtoisia nimiä ja versioita; hyvä authority-tietoon.

- **Genret** Kelttiläinen, pohjoisamerikkalainen folk
- **Formaatit** ABC, Verkkonuotti
- **Sisältö** Melodia, Metadata
- **Saatavuus** Verkkokäyttö · Historiallinen sävelmäarkisto
- **Käyttöehdot** Tarkistettava · Tarkista sivu- ja lähdekohtaiset lisenssit.
- **Prioriteetti** P2
- **Tarkistustila** Tarkistettava linkki

### [TuneSource](<https://www.tunesource.net/>)

Nuotti, raaka ABC ja säädettävä toisto. Paul Hardy -kokoelmassa yli 700 sävelmää, monissa soinnut.

- **Genret** Irlantilainen, skotlantilainen, englantilainen folk
- **Formaatit** ABC, MIDI, Verkkonuotti
- **Sisältö** Melodia, Soinnut, soitin
- **Saatavuus** Verkkokäyttö · Useita tunebookeja
- **Käyttöehdot** Käyttöehdoin · Paul Hardy -kokoelma CC BY-NC-SA; muut kokoelmat tarkistettava erikseen.
- **Prioriteetti** P1
- **Tarkistustila** Tarkistettu 9.12.2026
- [Dokumentaatio / ehdot](<https://www.tunesource.net/about>)

### [Henrik Norbeck’s ABC Tunes](<https://www.norbeck.nu/abc/>)

ABC-lähteitä perinnesävelmistä; hyvä ensimmäinen parserin testikokoelma.

- **Genret** Irlantilainen, pohjoismainen folk
- **Formaatit** ABC
- **Sisältö** Melodia, Metadata
- **Saatavuus** Massalataus · Laajoja tunebookeja
- **Käyttöehdot** Tarkistettava · Tarkista kokoelmakohtainen käyttöoikeus.
- **Prioriteetti** P1
- **Tarkistustila** Tarkistettava linkki

### [Play Bluegrass](<https://playbluegrass.com/>)

Mahdollinen bluegrassin harjoittelulähde; nuottimelodia ei ole kaikissa kappaleissa.

- **Genret** Bluegrass, country
- **Formaatit** Verkkonuotti, sointukartta
- **Sisältö** Soinnut, Melodia, soitin
- **Saatavuus** Verkkokäyttö · Jam-repertuaari
- **Käyttöehdot** Tarkistettava · Tarkista saatavuus ja ehdot.
- **Prioriteetti** P2
- **Tarkistustila** Tarkistettava linkki

### [ABC Transcription Tools – tune sources](<https://abc.tunebook.app/tunesources.html>)

Linkkejä tunebookeihin ja ABC-kokoelmiin.

- **Genret** Folk, trad
- **Formaatit** ABC, Linkit
- **Sisältö** Melodia, Soinnut
- **Saatavuus** Hakemisto · Kokoelmahakemisto
- **Käyttöehdot** Tarkistettava · Kukin ulkoinen aineisto arvioitava erikseen.
- **Prioriteetti** P2
- **Tarkistustila** Tarkistettava linkki

### [Irish Traditional Music Archive](<https://www.itma.ie/>)

Kulttuuriperinnön kontekstia, nuotteja ja äänitteitä. Hyvä teos- ja varianttiviitteisiin.

- **Genret** Irlantilainen folk
- **Formaatit** Nuotti, ääni, Metadata
- **Sisältö** Melodia, Metadata, soitin
- **Saatavuus** Verkkokäyttö · Arkisto ja digitaaliset kokoelmat
- **Käyttöehdot** Tarkistettava · Esine- ja aineistokohtaiset oikeudet.
- **Prioriteetti** P2
- **Tarkistustila** Tarkistettava linkki

### [Nederlandse Liederenbank](<https://www.liederenbank.nl/>)

Saman laulun lähde-esiintymät, vaihtoehtoiset nimet ja sävelmät. Hyvä teos–versio-erottelun esikuva.

- **Genret** Hollantilainen folk, historiallinen laulu
- **Formaatit** Nuotti, teksti, Metadata
- **Sisältö** Melodia, Metadata, sanoitus
- **Saatavuus** Verkkokäyttö · Laaja lauluhistoriallinen hakemisto
- **Käyttöehdot** Tarkistettava · Käyttöehdot ja kohdekohtaiset oikeudet tarkistettava.
- **Prioriteetti** P2
- **Tarkistustila** Tarkistettava linkki

### [Folkmusikkommissionens notsamling](<https://katalog.visarkiv.se/lib/views/fmk/AdvancedSearch.aspx>)

Svenskt visarkivin haettava kokoelma ruotsalaisia pelimannivihkoja ja muita sävelmämuistiinpanoja. Luettelosta pääsee skannattuihin nuotteihin ja PDF-latauksiin.

- **Genret** Folk, kansanmusiikki, ruotsalainen
- **Formaatit** PDF, Kuva
- **Sisältö** Melodia, Metadata
- **Saatavuus** Yksittäislataus · Noin 45 000 sivua Folkmusikkommissionenin ja Musikmuseetin kokoelmissa
- **Käyttöehdot** Rajoitettu · Arkisto sallii haun, lataamisen ja tulostamisen henkilökohtaiseen käyttöön. Sen mukaan digikuvien ja tietokannan oikeudet ovat Statens musikverketillä, ja julkaiseminen vaatii Svenskt visarkivin luvan.
- **Prioriteetti** P1
- **Tarkistustila** Tarkistettu 9.12.2026
- **Käyttötavat** Harjoittelu, Analyysi
- **Resurssityypit** Nuottikirjasto
- **Aiheet** Ohjelmisto
- [Dokumentaatio / ehdot](<https://katalog.visarkiv.se/lib/views/fmk/Default.aspx?item=182>)

## Suomi

### [Suomen Kansan eSävelmät](<https://esavelmat.jyu.fi/>)

Melodiahaku myös intervallien ja melodian suunnan avulla. Mukana paikkakunta- ja kerääjätietoja; sointumerkit eivät ole ydinaineistoa.

- **Genret** Suomalainen folk, runolaulu, pelimannimusiikki
- **Formaatit** MIDI, GIF, Scorch, Metadata
- **Sisältö** Melodia, Metadata, sanoitus, soitin
- **Saatavuus** Verkkokäyttö · Laaja kansansävelmäkorpus
- **Käyttöehdot** Tarkistettava · Vapaasti käytettävä verkkotietokanta; SKS:n ja digitoijien oikeudet sekä bulk-käytön ehdot tarkistettava.
- **Prioriteetti** P1
- **Tarkistustila** Tarkistettu 9.12.2026
- [Dokumentaatio / ehdot](<https://esavelmat.jyu.fi/kokoelma.html>)

### [Kansalliskirjaston Digi](<https://digi.kansalliskirjasto.fi/>)

Vanhoja laulukirjoja, nuottipainatteita ja aikakauslehtiä. OCR/OMR voi olla tarpeen.

- **Genret** Suomalainen, historiallinen, laulu
- **Formaatit** PDF, Kuva, Metadata
- **Sisältö** Melodia, Partituuri, Metadata
- **Saatavuus** Verkkokäyttö · Digitoituja julkaisuja
- **Käyttöehdot** Käyttöehdoin · Kohdekohtainen saatavuus ja oikeusmerkintä.
- **Prioriteetti** P2
- **Tarkistustila** Tarkistettava linkki

### [Finna](<https://www.finna.fi/>)

Arkisto- ja kirjastolähteiden yhdistäminen; Finna API metatietojen hakemiseen. Ei oletusta, että nuotti on digitoitu.

- **Genret** Kaikki, suomalainen kulttuuriperintö
- **Formaatit** Metadata, Kuva, PDF, API
- **Sisältö** Metadata, Partituuri, Melodia
- **Saatavuus** Hakemisto · Kansallinen hakupalvelu
- **Käyttöehdot** Käyttöehdoin · API- ja kohdekohtaiset käyttöehdot; metatieto ja tiedosto eri oikeustasoja.
- **Prioriteetti** P1
- **Tarkistustila** Tarkistettava linkki
- [Dokumentaatio / ehdot](<https://api.finna.fi/>)

### [Doria](<https://www.doria.fi/>)

Julkaisuja ja nuottiaineistoja eri organisaatioilta. Kohdekohtaiset pysyvät tunnisteet.

- **Genret** Klassinen, suomalainen, historiallinen
- **Formaatit** PDF, Kuva, Metadata
- **Sisältö** Partituuri, Metadata
- **Saatavuus** Verkkokäyttö · Digitaalisia kokoelmia
- **Käyttöehdot** Käyttöehdoin · Katso käyttöoikeusmerkintä kohteesta.
- **Prioriteetti** P2
- **Tarkistustila** Tarkistettava linkki

### [Kamupeda](<https://www.kamupeda.fi/linkit>)

Etsi Nuottiarkku-, pelimanni- ja opetusaineistoja; kotimaisen jam-repertuaarin lähtökohta.

- **Genret** Folk, kansanmusiikki
- **Formaatit** Linkit, Nuotti
- **Sisältö** Melodia, Soinnut
- **Saatavuus** Hakemisto · Kotimaisia nuottipankkeja
- **Käyttöehdot** Tarkistettava · Ehdot alkuperäisen aineiston mukaan.
- **Prioriteetti** P1
- **Tarkistustila** Tarkistettava linkki
- **Käyttötavat** Harjoittelu, Yhteissoitto
- **Resurssityypit** Tietolähde
- **Aiheet** Ohjelmisto

### [Maija Pokela – TRAD](<https://www.maijapokela.com/trad.html>)

Kantele- ja kansansävelmäsovituksia; tarkista sivun nykyinen sisältö.

- **Genret** Folk, kantele, suomalainen
- **Formaatit** Nuotti, PDF
- **Sisältö** Melodia, sovitus
- **Saatavuus** Verkkokäyttö · Perinnemusiikin materiaalit
- **Käyttöehdot** Tarkistettava · Sovitusten oikeudet voivat poiketa perinnesävelmän oikeuksista.
- **Prioriteetti** P2
- **Tarkistustila** Tarkistettava linkki

### [Musiikkikirjastot – nuotteja netistä](<https://www.musiikkikirjastot.fi/tiedonhaunavuksi/nuotteja-netista/>)

Suomenkielinen opastus verkon nuottiresursseihin.

- **Genret** Kaikki
- **Formaatit** Linkit
- **Sisältö** Metadata
- **Saatavuus** Hakemisto · Nuottihakemisto
- **Käyttöehdot** Tarkistettava · Tarkista linkitettyjen sivustojen ehdot.
- **Prioriteetti** P2
- **Tarkistustila** Tarkistettava linkki

### [Orivesi All Stars – nuottiarkisto](<https://www.orivesiallstars.net/scores>)

Suomalaisen pelimannirepertuaarin nuottiarkisto. Artun polkasta on tarjolla esimerkiksi sello-, ukulele-, kitara- sekä B- ja Es-soitinten PDF-versioita.

- **Genret** kansanmusiikki, pelimannimusiikki
- **Formaatit** PDF, Nuotti
- **Sisältö** Melodia, soitin, sovitus
- **Saatavuus** Yksittäislataus · Haettavia pelimanninuotteja ja soitinkohtaisia PDF:iä
- **Käyttöehdot** Tarkistettava · Nuotit ovat kappalekohtaisina latauslinkkeinä. Yhteistä uudelleenkäyttölisenssiä ei varmistettu.
- **Prioriteetti** P1
- **Tarkistustila** Tarkistettu 9.12.2026
- **Käyttötavat** Harjoittelu, Yhteissoitto
- **Soittimet** Kitara, Sekakokoonpano
- **Resurssityypit** Nuottikirjasto
- **Aiheet** Ohjelmisto
- [Dokumentaatio / ehdot](<https://www.orivesiallstars.net/score/32>)
- [Raakadata](<https://orivesi-strapi-bucket.s3.eu-north-1.amazonaws.com/nuotti_73d1ffdc98.pdf>)

### [Nuottiarkku](<https://nuottiarkku.kyrdeseta.org/>)

Pelimanni- ja jaminuotteja voi hakea nimellä tai selata sävellajin, tanssilajin ja alueen mukaan. Etusivulla on nuottikohtaisia latausmääriä. Rekisterin Kamupeda-merkintä ohjaa linkkihakemistoon.

- **Genret** Folk, kansanmusiikki, tanssimusiikki
- **Formaatit** Nuotti, Verkko
- **Sisältö** Melodia, sovitus
- **Saatavuus** Yksittäislataus · Perinnearkku ry:n kotimainen jaminuottipankki
- **Käyttöehdot** Tarkistettava · Nuottipankin yhteistä lisenssiä tai kaikkien nuottien tiedostomuotoa ei varmistettu. Tarkista ehdot kustakin nuotista.
- **Prioriteetti** P1
- **Tarkistustila** Tarkistettu 9.12.2026
- **Käyttötavat** Harjoittelu, Yhteissoitto
- **Resurssityypit** Nuottikirjasto
- **Aiheet** Ohjelmisto
- [Dokumentaatio / ehdot](<https://www.kamupeda.fi/linkit>)

## Laulu, virret &amp; klassinen

### [Hymnary.org](<https://hymnary.org/>)

Erota sävelmä ja teksti toisistaan; hyödyllinen myös uusien harmonisointien pohjana.

- **Genret** Virret, gospel, spiritual, kuoro
- **Formaatit** Nuotti, MIDI, Metadata
- **Sisältö** Melodia, sanoitus, Partituuri, soitin
- **Saatavuus** Osin ilmainen · Laaja virsi- ja sävelmähakemisto
- **Käyttöehdot** Käyttöehdoin · Teksti-, sävelmä- ja nuottikohtaiset oikeustiedot.
- **Prioriteetti** P2
- **Tarkistustila** Tarkistettava linkki

### [HymnSite](<https://www.hymnsite.com/>)

Perinteistä virsirepertuaaria; MIDIstä voi muodostaa melodialuonnoksen.

- **Genret** Virret, spiritual
- **Formaatit** MIDI, Nuotti, teksti
- **Sisältö** Melodia, sanoitus, säestys
- **Saatavuus** Verkkokäyttö · Virsikokoelma
- **Käyttöehdot** Tarkistettava · Tarkista tiedosto- ja teosoikeudet.
- **Prioriteetti** P3
- **Tarkistustila** Tarkistettava linkki

### [CPDL / Choral Public Domain Library](<https://www.cpdl.org/>)

Useita stemmoja ja sävellyksiä, joista voi erottaa melodialinjan. Oikeusmerkintä nuottikohtainen.

- **Genret** Kuoro, renessanssi, barokki, klassinen
- **Formaatit** PDF, MIDI, nuotinnuslähde
- **Sisältö** Partituuri, sanoitus, Melodia
- **Saatavuus** Yksittäislataus · Laaja kuoronuottiarkisto
- **Käyttöehdot** Käyttöehdoin · Tarkista CPDL-lisenssi ja tekijäkohtaiset ehdot.
- **Prioriteetti** P2
- **Tarkistustila** Tarkistettava linkki

### [OpenScore Lieder](<https://github.com/OpenScore/Lieder>)

1800-luvun taidelauluja ja rakenteiset metatiedot. Repo sisältää MSCX-tiedostot ja erämuunnosohjeen.

- **Genret** Lied, taidelaulu, klassinen
- **Formaatit** MuseScore, MusicXML, MIDI, TXT, RomanText
- **Sisältö** Melodia, Partituuri, sanoitus, Metadata, Soinnut
- **Saatavuus** Massalataus · Yli 1 200 laulua (julkaisu)
- **Käyttöehdot** Avoin · CC0-repo; tarkista mahdolliset kolmansien oikeudet ja mainitse lähde.
- **Prioriteetti** P1
- **Tarkistustila** Tarkistettu 9.12.2026
- [Dokumentaatio / ehdot](<https://github.com/OpenScore/Lieder/blob/main/LICENSE.txt>)

### [OpenScore String Quartets](<https://github.com/OpenScore/StringQuartets>)

Moniäänisen nuotin, stemmojen ja harmonian automaattisen käsittelyn vertailukorpus.

- **Genret** Klassinen, kamarimusiikki
- **Formaatit** MuseScore, MusicXML
- **Sisältö** Partituuri, Metadata
- **Saatavuus** Massalataus · Kamarimusiikkikorpus
- **Käyttöehdot** Avoin · Repo ilmoittaa CC0; tarkista kohdekohtaiset oikeudet.
- **Prioriteetti** P2
- **Tarkistustila** Tarkistettu 9.12.2026
- **Käyttötavat** Harjoittelu, Yhteissoitto, Analyysi
- **Resurssityypit** Partituurit ja stemmat
- **Aiheet** Yhtyeharjoittelu

### [Mutopia Project](<https://www.mutopiaproject.org/>)

Sävellysten lähdekoodi, hyvä laadukkaan PDF:n ja MIDI:n vertailuun.

- **Genret** Klassinen, kansanlaulu
- **Formaatit** PDF, MIDI, LilyPond
- **Sisältö** Partituuri, Melodia, säestys
- **Saatavuus** Yksittäislataus · Rakenteista nuottiaineistoa
- **Käyttöehdot** Käyttöehdoin · Nuottikohtainen lisenssi tai public domain; tarkista lainkäyttöalue.
- **Prioriteetti** P1
- **Tarkistustila** Tarkistettava linkki

### [Musopen](<https://musopen.org/sheetmusic/>)

Nuotteja ja äänitteitä; hyviä teostunnisteita ja instrumenttihakuja.

- **Genret** Klassinen
- **Formaatit** PDF, Metadata
- **Sisältö** Partituuri, Melodia
- **Saatavuus** Osin ilmainen · Klassinen nuottikirjasto
- **Käyttöehdot** Käyttöehdoin · Sivuston latausrajat ja kohteen oikeudet vaihtelevat.
- **Prioriteetti** P2
- **Tarkistustila** Tarkistettava linkki

### [Dolmetsch Online – nuotit](<https://www.dolmetsch.com/sheetmusic.htm>)

Nokkahuilulle ja erilaisille yhtyeille tarkoitettu nuottiluettelo. Free-merkityt PDF-partituurit ja stemmat voi ladata ja tulostaa maksutta. Luettelossa on myös myytäviä nuotteja. Saman sivuston nokkahuilumetodi sisältää myös pitkien äänten, artikulaation ja sormenvaihtojen harjoituksia.

- **Genret** klassinen, vanha musiikki
- **Formaatit** PDF, Nuotti
- **Sisältö** Partituuri, soitin, sovitus
- **Saatavuus** Osin ilmainen · Nokkahuilunuotteja eri kokoonpanoille
- **Käyttöehdot** Käyttöehdoin · Dolmetsch pyytää mainitsemaan lähteen Free-merkittyjen nuottien konsertti- ja äänityskäytössä. Tarkista teoskohtaiset ehdot muuhun käyttöön. Metodin käyttöoikeudet ovat erilliset, ja sen avointa lisenssiä ei varmistettu.
- **Prioriteetti** P2
- **Tarkistustila** Tarkistettu 9.12.2026
- **Käyttötavat** Harjoittelu, Yhteissoitto
- **Soittimet** Nokkahuilu, Alttonokkahuilu, Sopraanonokkahuilu, Bassonokkahuilu
- **Resurssityypit** Nuottikirjasto, Partituurit ja stemmat, Oppitunnit, Harjoituskokoelma
- **Aiheet** Yhtyeharjoittelu, Soittotekniikka, Ohjelmisto
- **Pääsyehdot** Metodia ja ensimmäistä alton nuottia voi käyttää maksutta. Alton keskivaikeat harjoitukset ja duetot oli merkitty keskeneräisiksi.
- [Dokumentaatio / ehdot](<https://www.dolmetsch.com/sheetmusic.htm>)
- [Nokkahuilumetodi](<https://www.dolmetsch.com/method.htm>)
- [Alton harjoitusindeksi](<https://www.dolmetsch.com/texercises.htm>)
- [Alton helpoimmat harjoitukset](<https://www.dolmetsch.com/texercises1.htm>)
- **Tarkistuksen laajuus** 9.12.2026 · Lähdesivu luettu kyllä, näyte avattu kyllä, käyttötesti tehty ei. Metodi, alton harjoitusindeksi ja Very Easy -lista avattiin. Ensimmäinen alton PDF avautui. Easy-lista jäi avaamatta. [Tarkistuksen lähde](<https://www.dolmetsch.com/method.htm>)

## Historialliset arkistot

### [IMSLP / Petrucci Music Library](<https://imslp.org/>)

Historialliset nuottipainokset, vanhat lauluvihkot ja laulukokoelmat; OMR-pilotti.

- **Genret** Klassinen, historiallinen, laulu, salonkimusiikki
- **Formaatit** PDF, Kuva, Metadata
- **Sisältö** Partituuri, Melodia, Metadata
- **Saatavuus** Osin ilmainen · Suuri nuottiarkisto
- **Käyttöehdot** Käyttöehdoin · Tarkista teoksen, painoksen ja maan oikeustila; osa palveluista rajoitettu.
- **Prioriteetti** P2
- **Tarkistustila** Tarkistettava linkki

### [Internet Archive](<https://archive.org/>)

Hae song folio, community songbook, dance band album, melody edition. Käytä laillisesti saatavia julkaisuja.

- **Genret** Historiallinen, jazz, folk, populaarimusiikki
- **Formaatit** PDF, Kuva, Metadata
- **Sisältö** Partituuri, Melodia, Metadata
- **Saatavuus** Verkkokäyttö · Digitoituja nuottikirjoja
- **Käyttöehdot** Käyttöehdoin · Kohdekohtainen oikeustila; lainaus ei ole bulk-latauslupa.
- **Prioriteetti** P2
- **Tarkistustila** Tarkistettava linkki

### [Library of Congress – Notated Music](<https://www.loc.gov/notated-music/>)

Hae historiallisia populaarilauluja, sheet music -kokoelmia ja tekijätietoja.

- **Genret** Amerikkalainen, historiallinen, ragtime, Tin Pan Alley
- **Formaatit** PDF, Kuva, Metadata, API
- **Sisältö** Partituuri, Metadata
- **Saatavuus** Verkkokäyttö · Historiallisia nuottipainoksia
- **Käyttöehdot** Käyttöehdoin · Kohteiden rights advisory ja alueellinen suoja-aika.
- **Prioriteetti** P1
- **Tarkistustila** Tarkistettava linkki
- [Dokumentaatio / ehdot](<https://www.loc.gov/apis/>)

### [Duke – Historic American Sheet Music](<https://repository.duke.edu/dc/hasm>)

Historiallisia populaarilauluja, kansikuvia ja nuottijulkaisuja.

- **Genret** Amerikkalainen pop, historiallinen
- **Formaatit** Kuva, PDF, Metadata
- **Sisältö** Partituuri, Metadata
- **Saatavuus** Verkkokäyttö · 1850–1920
- **Käyttöehdot** Käyttöehdoin · Katso kohteen oikeusmerkintä ja digitointiehdot.
- **Prioriteetti** P2
- **Tarkistustila** Tarkistettava linkki

### [HathiTrust](<https://www.hathitrust.org/>)

Vanhojen songbookien ja musiikkikirjojen luettelointi ja mahdollinen kokoteksti.

- **Genret** Historiallinen, kansanlaulu, klassinen
- **Formaatit** Kuva, PDF, Metadata
- **Sisältö** Partituuri, Metadata
- **Saatavuus** Osin ilmainen · Digitoituja kirjoja
- **Käyttöehdot** Käyttöehdoin · Pääsy voi riippua sijainnista, kirjautumisesta ja oikeustilasta.
- **Prioriteetti** P3
- **Tarkistustila** Tarkistettava linkki

### [Europeana](<https://www.europeana.eu/>)

Hyvä metatieto- ja oikeusmerkintäpalvelu; linkit alkuperäisiin kokoelmiin.

- **Genret** Eurooppalainen, historiallinen
- **Formaatit** Metadata, Kuva, IIIF, API
- **Sisältö** Metadata, Partituuri
- **Saatavuus** Hakemisto · Monen arkiston aineistot
- **Käyttöehdot** Käyttöehdoin · Metadata ja digitaaliset objektit erillisiä oikeustasoja.
- **Prioriteetti** P2
- **Tarkistustila** Tarkistettava linkki
- [Dokumentaatio / ehdot](<https://pro.europeana.eu/page/apis>)

### [Gallica](<https://gallica.bnf.fr/>)

Ranskalaisia nuottijulkaisuja, kansanlauluja ja salonkimusiikkia.

- **Genret** Ranskalainen laulu, klassinen, chanson, historiallinen
- **Formaatit** PDF, Kuva, IIIF, Metadata
- **Sisältö** Partituuri, Metadata
- **Saatavuus** Verkkokäyttö · BnF:n digikokoelma
- **Käyttöehdot** Käyttöehdoin · Tarkista BnF:n ehdot ja kaupallisen uudelleenkäytön rajoitukset.
- **Prioriteetti** P2
- **Tarkistustila** Tarkistettava linkki

## Hakemistot &amp; metadata

### [MusoRepo](<https://fourscoreandmore.org/musoRepo/>)

Sisältää harmonian, melodian, MIDI:n ja muun musiikkitieteen datasetit. Seuraavan lähdekartoituksen ensimmäinen paikka.

- **Genret** Kaikki genret
- **Formaatit** Linkit, Metadata
- **Sisältö** Metadata
- **Saatavuus** Hakemisto · Laaja tutkimusaineistohakemisto
- **Käyttöehdot** Tarkistettava · Tarkista jokaisen alkuperäisen datasetin ehdot.
- **Prioriteetti** P1
- **Tarkistustila** Tarkistettu 9.12.2026

### [List of Symbolic Musical Datasets](<https://github.com/annahung31/List-of-Symbolic-Musical-Datasets>)

Jaottelu melodiaan, harmoniaan, soittimiin ja tiedostomuotoihin. Osa linkeistä voi olla vanhentunut.

- **Genret** Kaikki genret
- **Formaatit** Linkit, Metadata
- **Sisältö** Metadata
- **Saatavuus** Hakemisto · Lähteiden vertailutaulukko
- **Käyttöehdot** Tarkistettava · Älä käytä listaa lupana hakurobotille tai aineiston uudelleenjakeluun.
- **Prioriteetti** P1
- **Tarkistustila** Tarkistettu 9.12.2026

### [MusicBrainz](<https://musicbrainz.org/>)

MBID-tunnisteet, säveltäjät, teos–äänite-suhteet ja vaihtoehtoiset nimet. Ei nuottitietokanta.

- **Genret** Kaikki genret
- **Formaatit** JSON, XML, dump, API
- **Sisältö** Metadata
- **Saatavuus** API / dump · Teokset, artistit, äänitteet
- **Käyttöehdot** Käyttöehdoin · Tarkista ydindatan ja lisädatan erilliset lisenssit sekä API-rajoitukset.
- **Prioriteetti** P1
- **Tarkistustila** Tarkistettava linkki
- [Dokumentaatio / ehdot](<https://musicbrainz.org/doc/MusicBrainz_API>)

### [Wikidata](<https://www.wikidata.org/>)

QID:t, säveltäjä- ja teostiedot, vuosiluvut, genre ja ulkoiset tunnisteet.

- **Genret** Kaikki genret
- **Formaatit** RDF, JSON, SPARQL
- **Sisältö** Metadata
- **Saatavuus** API / dump · Linkitetty avoin tieto
- **Käyttöehdot** Avoin · Rakenteinen Wikidata-data CC0; linkitetyt kohteet omilla ehdoillaan.
- **Prioriteetti** P1
- **Tarkistustila** Tarkistettava linkki
- [Dokumentaatio / ehdot](<https://query.wikidata.org/>)

### [SecondHandSongs](<https://secondhandsongs.com/>)

Erittäin hyödyllinen alkuperäisteoksen ja cover-versioiden yhdistämisessä. Ei nuottisisältöä.

- **Genret** Pop, jazz, rock, folk
- **Formaatit** Verkko, API
- **Sisältö** Metadata
- **Saatavuus** Verkkokäyttö · Teokset ja coverit
- **Käyttöehdot** Käyttöehdoin · API- ja metatietolisenssi tarkistettava; EWLD:n mukana osa CC BY-NC 3.0.
- **Prioriteetti** P2
- **Tarkistustila** Tarkistettava linkki

### [Discogs](<https://www.discogs.com/>)

Levyjen, tyylien, artistien ja julkaisujen täydentävä metadata; ei teosnuotteja.

- **Genret** Kaikki genret
- **Formaatit** API, dump
- **Sisältö** Metadata
- **Saatavuus** API / dump · Julkaisut ja artistit
- **Käyttöehdot** Käyttöehdoin · Erota avoin data rajoitetuista kentistä ja noudata API-ehtoja.
- **Prioriteetti** P2
- **Tarkistustila** Tarkistettava linkki
- [Dokumentaatio / ehdot](<https://data.discogs.com/>)

## Musiikillinen haku &amp; analyysi

### [Dig That Lick – Pattern Similarity Search](<https://dig-that-lick.hfm-weimar.de/similarity_search/>)

Melodisten fraasien samankaltaisuushaku intervallien, sävelkulun ja n-grammien perusteella. Äänikatkelmat, metadatasuodatus ja visualisoinnit. Painotus sooloihin, ei kokonaisten kappaleiden lead sheeteihin.

- **Genret** Jazz, bebop, folk
- **Formaatit** Verkko, Nuotti, ääni
- **Sisältö** Melodia, Soolo, Metadata, soitin, melodiahaku, analyysi
- **Saatavuus** Verkkokäyttö · Neljä korpusta; DTL1000 pohjautuu yli 1 700 jazzsooloon
- **Käyttöehdot** Tarkistettava · Projektin dokumentaatio varmistettu, varsinainen hakusivu ei avautunut tarkistuksessa. Korpusten ja äänitteiden uudelleenkäyttöehdot tarkistettava.
- **Prioriteetti** P1
- **Tarkistustila** Tarkistettava linkki
- [Dokumentaatio / ehdot](<https://dig-that-lick.eecs.qmul.ac.uk/>)

### [Jazzomat – Web Tools](<https://jazzomat.hfm-weimar.de/interactive.html>)

Tutkimustyökaluja sävel-, intervalli- ja sointukontekstihakuun sekä fraasien tilastolliseen analyysiin. Linkit Dig That Lick -hakuihin ja interaktiivisiin Pattern Explorer -sovelluksiin.

- **Genret** Jazz, bebop
- **Formaatit** Verkko, Nuotti, ääni
- **Sisältö** Melodia, Soolo, Metadata, melodiahaku, analyysi
- **Saatavuus** Verkkokäyttö · Weimar Jazz Database ja Parker Omnibook
- **Käyttöehdot** Tarkistettava · Verkkotyökalujen käyttö ei itsessään anna oikeutta kopioida aineistoja. Tarkista kunkin korpuksen ehdot.
- **Prioriteetti** P2
- **Tarkistustila** Tarkistettu 9.12.2026
- [Dokumentaatio / ehdot](<https://jazzomat.hfm-weimar.de/index.html>)

### [Musipedia – Melody Search Engine](<https://www.musipedia.org/?L=0>)

Melodian tunnistus pianolla, viheltäen, rytmiä naputtamalla tai Parsons-koodilla (ylös, alas, sama). Dokumentoitu SOAP-rajapinta. Pop- ja jazzkattavuus epäselvä.

- **Genret** Klassinen, pop, folk, sekalaiset
- **Formaatit** Verkko, MIDI, Nuotti, API
- **Sisältö** Melodia, Metadata, melodiahaku, soitin
- **Saatavuus** Verkkokäyttö · Käyttäjien täydentämä teemakokoelma
- **Käyttöehdot** Tarkistettava · Hakutoiminnot on dokumentoitu, mutta niiden toimivuutta ei testattu. API:n ja yksittäisten merkintöjen käyttöehdot tarkistettava.
- **Prioriteetti** P2
- **Tarkistustila** Tarkistettu 9.12.2026
- [Dokumentaatio / ehdot](<https://www.musipedia.org/soap/>)

### [Musicanote – Melody Search](<https://musicanote.com/melody-search/>)

Haku sävelillä, rytmillä, hyräilyllä tai melodian ääriviivalla. Tuloksissa vastaavat nuottikatkelmat ja samankaltaisuuden perustelut. Genrevalikoiman laajuus ei varmistunut.

- **Genret** Sekalaiset
- **Formaatit** Verkko, Verkkonuotti
- **Sisältö** Melodia, melodiahaku, analyysi
- **Saatavuus** Verkkokäyttö · Julkiset Musicanote-nuotit; vähintään 4 säveltä hakusyötteenä
- **Käyttöehdot** Tarkistettava · Julkinen haku ei merkitse vapaata nuottien massalatausta tai uudelleenjakelua. Tarkat käyttöehdot ja mahdolliset maksulliset ominaisuudet tarkistettava.
- **Prioriteetti** P2
- **Tarkistustila** Tarkistettu 9.12.2026
- [Dokumentaatio / ehdot](<https://musicanote.com/usage/en.html>)

### [Hooktheory Trends](<https://www.hooktheory.com/trends>)

Etsi sointukulkuja käyttäviä kappaleita ja tutki seuraavien sointujen todennäköisyyksiä. API tarjoaa kaksi hakurajapintaa, ei koko TheoryTab-korpuksen latausta.

- **Genret** Pop, rock, rytmimusiikki, sekalaiset
- **Formaatit** Verkko, API, JSON, XML
- **Sisältö** Soinnut, Metadata, sointuhaku, analyysi
- **Saatavuus** Verkkokäyttö · Palvelun mukaan yli 80 000 kappaletta
- **Käyttöehdot** Tarkistettava · Selaushaku käytettävissä; API vaatii tilin ja Bearer-tokenin, dokumentoitu raja 10 pyyntöä / 10 sekuntia. Tarkista käyttöehdot ennen tulosten tallennusta tai jatkokäyttöä.
- **Prioriteetti** P1
- **Tarkistustila** Tarkistettu 9.12.2026
- [Dokumentaatio / ehdot](<https://www.hooktheory.com/api/trends/docs>)

### [129 Jazz Standards, Analyzed](<https://nielsdalgaard.com/jazz-standards/>)

Standardeja ryhmiteltynä harmonisten ilmiöiden mukaan. Roomalaiset numerot, funktioanalyysi ja sävellaji. Ei kokonaisia ilmaisia lead sheetejä; laajemmat analyysit Practice Pass -palvelussa.

- **Genret** Jazz
- **Formaatit** Verkko, sointukartta
- **Sisältö** Soinnut, Metadata, analyysi, sointuhaku
- **Saatavuus** Osin ilmainen · 129 standardia; ilmaiset 4–8 soinnun analyysikatkelmat
- **Käyttöehdot** Rajoitettu · Ilmaiset verkkokatkelmat; ei varmennettua avointa aineistolisenssiä tai massalatausta.
- **Prioriteetti** P2
- **Tarkistustila** Tarkistettu 9.12.2026
- [Dokumentaatio / ehdot](<https://nielsdalgaard.com/jazz-standards/>)

### [RISM Online](<https://rism.online/>)

Maksuttomassa incipit-haussa voi etsiä melodian alulla transponoinnista riippumattomilla intervalleilla, tarkoilla sävelkorkeuksilla tai melodian suunnan perusteella. Haku tarjoaa JSON-LD-tuloksia ja RISM julkaisee erillisiä MARCXML-vientejä.

- **Genret** historiallinen, klassinen
- **Formaatit** Verkko, API, JSON, XML, Metadata
- **Sisältö** melodiahaku, Metadata
- **Saatavuus** API / dump · Historiallisten musiikkilähteiden luettelo, melodian alkuun perustuva haku ja dataviennit
- **Käyttöehdot** Käyttöehdoin · RISM:n luettelodata on CC BY 3.0 Unported. Linkitettyjen nuottikuvien käyttöehdot tarkistetaan kuvat julkaisseelta arkistolta tai kirjastolta.
- **Prioriteetti** P1
- **Tarkistustila** Tarkistettu 9.12.2026
- **Käyttötavat** Analyysi, Kehitys
- **Resurssityypit** Sovellus, Tietolähde
- **Aiheet** Ohjelmisto
- [Dokumentaatio / ehdot](<https://rism.online/docs/api/incipit-search/>)
- [Raakadata](<https://rism.digital/exports/index.html>)

### [Tunepal](<https://tunepal.org/>)

Hae soittamalla melodia mikrofoniin tai selaimessa hakusanalla. Palvelu vertaa sävelmää tunebook-aineistoihin, ja sovelluksissa osumia voi tarkastella nuotteina.

- **Genret** Folk, Irlantilainen, kelttiläinen
- **Formaatit** Verkko, ABC
- **Sisältö** melodiahaku, Melodia
- **Saatavuus** Verkkokäyttö · Perinnesävelmien tunnistus selaimessa sekä Android- ja iOS-sovelluksilla
- **Käyttöehdot** Tarkistettava · Verkkohaku on palvelun mukaan maksuton. Hakutulosten nuottien yleistä uudelleenkäyttö- tai massalatauslupaa ei varmistettu.
- **Prioriteetti** P1
- **Tarkistustila** Tarkistettu 9.12.2026
- **Käyttötavat** Harjoittelu, Analyysi
- **Resurssityypit** Sovellus
- **Aiheet** Ohjelmisto
- [Dokumentaatio / ehdot](<https://www.tunepal.org/tunepal/instructions.html>)

### [mirdata](<https://github.com/mir-dataset-loaders/mirdata>)

Python-kirjasto musiikintutkimuksen aineistojen lataamiseen, tarkistamiseen ja annotaatioiden yhtenäiseen käsittelyyn. Dokumentoidut lukijat muun muassa GuitarSetille, Slakhille ja Groove MIDI Datasetille.

- **Formaatit** Python
- **Sisältö** Metadata
- **Saatavuus** Massalataus · Aineistokohtaiset lukijat ja annotaatiorajapinta
- **Käyttöehdot** Avoin · Kirjaston koodi: BSD-3-Clause. Aineistojen omat lisenssit säilyvät erillisinä.
- **Prioriteetti** P1
- **Tarkistustila** Tarkistettu 9.12.2026
- **Käyttötavat** Analyysi, Kehitys
- **Soittimet** Soittimesta riippumaton
- **Resurssityypit** Ohjelmistokirjasto
- **Aiheet** Annotointi
- **Pääsyehdot** Avoin lähdekoodi, Python-paketti ja virallinen API-dokumentaatio.
- [Dokumentaatio / ehdot](<https://mirdata.readthedocs.io/en/stable/source/quick_reference.html>)
- **Tarkistuksen laajuus** 9.12.2026 · Lähdesivu luettu kyllä, näyte avattu ei, käyttötesti tehty ei. README, lisenssi, lukijaluettelo ja nimetyt lukijamoduulit tarkistettu; asennusta tai latausajoa ei tehty. Freesound One-Shot Percussive Sounds on eri aineisto kuin Freesound Loop Dataset. FSLD- tai FiloBass-lukijaa ei löytynyt tarkistetusta luettelosta. [Tarkistuksen lähde](<https://github.com/mir-dataset-loaders/mirdata>)
- **Luettava aineisto** [Groove MIDI Dataset](<https://magenta.withgoogle.com/datasets/groove>) · lukija groove\_midi · aineistoversio 1.0.0 · Dokumentoitu 9.12.2026. Ihmisen soittama MIDI ja siihen liittyvä syntetisoitu kit-ääni erotetaan sisällön alkuperää kuvailtaessa. · [Lähde](<https://mirdata.readthedocs.io/en/stable/_modules/mirdata/datasets/groove_midi.html>)
- **Luettava aineisto** [GuitarSet](<https://zenodo.org/records/3371780>) · lukija guitarset · aineistoversio 1.1.0 · Dokumentoitu 9.12.2026. GuitarSetin JAMS-annotaatioita lukeva moduuli. Dokumentaation oletusaineistoversio on 1.1.0; ladattavat osat ovat valittavissa erikseen. · [Lähde](<https://mirdata.readthedocs.io/en/stable/_modules/mirdata/datasets/guitarset.html>)
- **Luettava aineisto** [BabySlakh](<https://zenodo.org/records/4603870>) · lukija slakh · aineistoversio baby · Dokumentoitu 9.12.2026. Alustus: mirdata.initialize("slakh", version="baby"). Version-arvo valitsee aineistoversion, ei mirdata-kirjaston versiota. · [Lähde](<https://mirdata.readthedocs.io/en/stable/_modules/mirdata/datasets/slakh.html>)
- **Luettava aineisto** [Slakh2100 / Slakh2100-redux](<https://zenodo.org/records/4599666>) · lukija slakh · aineistoversio 2100-redux · Dokumentoitu 9.12.2026. Lukijan oletusversio on 2100-redux. Erotettava alkuperäisestä Slakh2100-julkaisusta ja BabySlakhista. · [Lähde](<https://mirdata.readthedocs.io/en/stable/_modules/mirdata/datasets/slakh.html>)

### [jams](<https://github.com/marl/jams>)

JSON-pohjainen musiikkiannotaatioiden tiedostomuoto ja Python-kirjasto. Säilyttää useita annotaatioita, annotaattoreita ja metatietoja samassa tiedostossa.

- **Formaatit** Python, JSON, JAMS
- **Sisältö** Metadata, analyysi
- **Saatavuus** Massalataus · JSON-pohjainen annotaatioformaatti ja kirjasto
- **Käyttöehdot** Avoin · Kirjaston koodi: ISC. Luettujen JAMS-aineistojen oikeudet eivät määräydy kirjaston lisenssistä.
- **Prioriteetti** P1
- **Tarkistustila** Tarkistettu 9.12.2026
- **Käyttötavat** Analyysi, Kehitys
- **Soittimet** Soittimesta riippumaton
- **Resurssityypit** Ohjelmistokirjasto
- **Aiheet** Annotointi
- **Pääsyehdot** Avoin lähdekoodi ja Python-paketti.
- **Tarkistuksen laajuus** 9.12.2026 · Lähdesivu luettu kyllä, näyte avattu ei, käyttötesti tehty ei. Virallinen dokumentaatio ja ChoCon lukuesimerkki tarkistettu; ei ajotestiä. Säilytä annotaation alkuperä ja aikayksikkö, erityisesti audio- ja nuottilähteitä yhdistettäessä. [Tarkistuksen lähde](<https://github.com/marl/jams>)
- **Luettava aineisto** [ChoCo – Chord Corpus](<https://zenodo.org/records/7706751>) · Dokumentoitu 9.12.2026. Projektin dokumentoima jams.load-esimerkki. Audioannotaation sekunteja ja nuottiaineiston tahti-/isku-aikoja ei saa tulkita samaksi aikayksiköksi. · [Lähde](<https://github.com/smashub/choco>)

### [mir\_eval](<https://github.com/mir-evaluation/mir_eval>)

Python-kirjasto musiikkianalyysin vertailumittareihin, esimerkiksi nuotti-, sointu- ja beat-annotaatioiden arviointiin tunnettua vertailuaineistoa vasten.

- **Formaatit** Python
- **Sisältö** analyysi
- **Saatavuus** Massalataus · Vertailumittareita musiikkianalyysiin
- **Käyttöehdot** Avoin · Kirjaston koodi: MIT.
- **Prioriteetti** P1
- **Tarkistustila** Tarkistettu 9.12.2026
- **Käyttötavat** Analyysi, Kehitys
- **Soittimet** Soittimesta riippumaton
- **Resurssityypit** Ohjelmistokirjasto
- **Aiheet** Arviointimittarit, Annotointi, Soinnut, Rytmi
- **Pääsyehdot** Avoin lähdekoodi, Python-paketti ja moduulidokumentaatio.
- [Dokumentaatio / ehdot](<https://github.com/mir-evaluation/mir_eval/blob/main/LICENSE.txt>)
- **Tarkistuksen laajuus** 9.12.2026 · Lähdesivu luettu kyllä, näyte avattu ei, käyttötesti tehty ei. Repositorion lisenssi ja keskeisten mittarien lähteet tarkistettu; ei ajotestiä. Mittarin tehtävä, toleranssit ja sointujen vastaavuustaso pitää ilmoittaa. Mittarit eivät yksin mittaa harjoituksen musiikillista mielekkyyttä. [Tarkistuksen lähde](<https://github.com/mir-evaluation/mir_eval>)

### [librosa](<https://librosa.org/doc/latest/index.html>)

Python-kirjasto äänisignaalin piirteiden, sävelten alukkeiden, tempon, chroman ja spektrogrammien tutkimiseen.

- **Formaatit** Python
- **Sisältö** analyysi
- **Saatavuus** Massalataus · Äänisignaalin analyysi ja piirteiden laskenta
- **Käyttöehdot** Avoin · Kirjaston koodi: ISC.
- **Prioriteetti** P1
- **Tarkistustila** Tarkistettu 9.12.2026
- **Käyttötavat** Analyysi, Kehitys
- **Soittimet** Soittimesta riippumaton
- **Resurssityypit** Ohjelmistokirjasto
- **Aiheet** Rytmi, Harmonia
- **Pääsyehdot** Avoin lähdekoodi, Python-paketti ja viralliset esimerkit.
- [Dokumentaatio / ehdot](<https://github.com/librosa/librosa/blob/main/LICENSE.md>)
- **Tarkistuksen laajuus** 9.12.2026 · Lähdesivu luettu kyllä, näyte avattu ei, käyttötesti tehty ei. Viralliset dokumentaatiot ja lisenssi tarkistettu; ei asennus- tai ajotestiä. Ei sellaisenaan valmis virheetön sointu- tai nuotintunnistin kaikille instrumenteille. [Tarkistuksen lähde](<https://librosa.org/doc/latest/index.html>)

### [pretty\_midi](<https://github.com/craffel/pretty-midi>)

MIDI-tiedostojen lukeminen, analyysi, muokkaaminen ja kirjoittaminen Pythonissa. Käsittelee nuottien ajat, voimakkuudet, instrumentit ja pitch bend -tiedot.

- **Formaatit** Python, MIDI
- **Sisältö** analyysi, soitin
- **Saatavuus** Massalataus · MIDI:n luku, muokkaus ja vienti
- **Käyttöehdot** Avoin · Kirjaston koodi: MIT. Käytettävän MIDI-aineiston oikeudet erikseen.
- **Prioriteetti** P1
- **Tarkistustila** Tarkistettu 9.12.2026
- **Käyttötavat** Analyysi, Kehitys
- **Soittimet** Soittimesta riippumaton
- **Resurssityypit** Ohjelmistokirjasto
- **Aiheet** Nuotinnus
- **Pääsyehdot** Avoin lähdekoodi ja Python-paketti.
- **Tarkistuksen laajuus** 9.12.2026 · Lähdesivu luettu kyllä, näyte avattu ei, käyttötesti tehty ei. README ja esimerkit tarkistettu; ei ajotestiä. SoundFont-synteesi tarvitsee erillisen FluidSynth-ketjun. Kirjasto ei ole nuottigrafiikan tai Guitar Pro -tiedostojen yleislukija. [Tarkistuksen lähde](<https://github.com/craffel/pretty-midi>)

### [music21](<https://github.com/cuthbertLab/music21>)

Symbolisen musiikin Python-työkalut sävelväleihin, transponointiin, sointuihin, harmoniaan ja nuottiaineiston käsittelyyn. Soveltuu harjoitusten ja leadsheet-analyysin rakentamiseen.

- **Formaatit** Python, MusicXML, MIDI
- **Sisältö** analyysi, Soinnut
- **Saatavuus** Massalataus · Symbolisen musiikin analyysi ja muokkaus
- **Käyttöehdot** Käyttöehdoin · Koodi ja dokumentaatio: BSD-3-Clause. Mukana toimitettavalla korpuksella ja ulkoisilla osilla on erillisiä oikeuksia.
- **Prioriteetti** P1
- **Tarkistustila** Tarkistettu 9.12.2026
- **Käyttötavat** Analyysi, Kehitys
- **Soittimet** Soittimesta riippumaton
- **Resurssityypit** Ohjelmistokirjasto
- **Aiheet** Nuotinnus, Harmonia, Soinnut
- **Pääsyehdot** Avoin lähdekoodi, Python-paketti ja laaja käyttöopas.
- [Dokumentaatio / ehdot](<https://music21.org/music21docs/usersGuide/usersGuide_01_installing.html>)
- **Tarkistuksen laajuus** 9.12.2026 · Lähdesivu luettu kyllä, näyte avattu ei, käyttötesti tehty ei. Virallinen repositorio ja käyttöopas tarkistettu; ei ajotestiä. Kirjaston lisenssiä ei saa siirtää automaattisesti sen sisältämiin nuotti- ja korpusmateriaaleihin. [Tarkistuksen lähde](<https://github.com/cuthbertLab/music21>)

### [Partitura](<https://github.com/CPJKU/partitura>)

Python-kirjasto nuottien ja esitysdatan käsittelyyn. MusicXML- ja MIDI-luku ja -vienti sekä muita tuontiformaatteja, kuten MEI ja Humdrum \*\*kern.

- **Formaatit** Python, MusicXML, MIDI, MEI
- **Sisältö** analyysi, Partituuri
- **Saatavuus** Massalataus · Nuotti- ja esitysdatan käsittely
- **Käyttöehdot** Avoin · Kirjaston koodi: Apache-2.0.
- **Prioriteetti** P2
- **Tarkistustila** Tarkistettu 9.12.2026
- **Käyttötavat** Analyysi, Kehitys
- **Soittimet** Soittimesta riippumaton
- **Resurssityypit** Ohjelmistokirjasto
- **Aiheet** Nuotinnus, Kohdistus
- **Pääsyehdot** Avoin lähdekoodi ja Python-paketti.
- [Dokumentaatio / ehdot](<https://github.com/CPJKU/partitura/blob/main/LICENSE>)
- **Tarkistuksen laajuus** 9.12.2026 · Lähdesivu luettu kyllä, näyte avattu ei, käyttötesti tehty ei. Repositorion formaattituki ja lisenssi tarkistettu; ei ajotestiä. Toimii vertailu- ja kohdistustyön perustana, ei yksin valmiina automaattisena soiton arvioijana. [Tarkistuksen lähde](<https://github.com/CPJKU/partitura>)

### [PyGuitarPro](<https://github.com/Perlence/PyGuitarPro>)

Python-kirjasto GP3-, GP4- ja GP5-tiedostojen lukemiseen, kirjoittamiseen ja muokkaamiseen.

- **Formaatit** Python, Guitar Pro
- **Sisältö** soitin
- **Saatavuus** Massalataus · GP3-, GP4- ja GP5-tiedostojen luku ja kirjoitus
- **Käyttöehdot** Avoin · Kirjaston koodi: LGPL-3.0-only.
- **Prioriteetti** P1
- **Tarkistustila** Tarkistettu 9.12.2026
- **Käyttötavat** Analyysi, Kehitys
- **Soittimet** Basso (tarkentamaton), Kitara
- **Resurssityypit** Ohjelmistokirjasto
- **Aiheet** Nuotinnus
- **Pääsyehdot** Avoin lähdekoodi ja Python-paketti.
- [Dokumentaatio / ehdot](<https://github.com/Perlence/PyGuitarPro/blob/master/pyproject.toml>)
- **Tarkistuksen laajuus** 9.12.2026 · Lähdesivu luettu kyllä, näyte avattu ei, käyttötesti tehty ei. Pyproject ja DadaGP-ohje tarkistettu; ei ajotestiä. Tarkistetun projektitiedoston versio on 0.11, mutta DadaGP ohjeistaa käyttämään versiota 0.6. GP6/GP7-tukea ei luvata. [Tarkistuksen lähde](<https://github.com/Perlence/PyGuitarPro>)
- **Käyttää tätä kirjastoa** [DadaGP](<https://github.com/dada-bots/dadaGP>) · kirjastoversio ==0.6 · Dokumentoitu 9.12.2026. DadaGP:n encoder/decoder-ohje vaatii PyGuitarPro-version 0.6. PyGuitarPron nykyversiota ei ole testattu yhteensopivaksi tässä kartoituksessa. · [Lähde](<https://github.com/dada-bots/dadaGP>)

### [FMP Notebooks](<https://www.audiolabs-erlangen.de/resources/MIR/FMP/C0/C0.html>)

Musiikinkäsittelyn oppimateriaali, joka yhdistää käsitteet, matemaattiset selitykset, kuvat ja ajettavat Python-notebookit. Tukee muun muassa chroman, sointujen, rytmin ja kohdistuksen opiskelua.

- **Formaatit** HTML, Jupyter Notebook
- **Sisältö** analyysi
- **Saatavuus** Verkkokäyttö · Fundamentals of Music Processing -oppimateriaali
- **Käyttöehdot** Käyttöehdoin · Notebookien tekstit ja kuvat: CC BY-NC-SA 4.0. libfmp-koodi: MIT. Ääninäytteiden oikeudet tarkistetaan erikseen.
- **Prioriteetti** P1
- **Tarkistustila** Tarkistettu 9.12.2026
- **Käyttötavat** Analyysi, Kehitys
- **Soittimet** Soittimesta riippumaton
- **Resurssityypit** Tietolähde
- **Aiheet** Rytmi, Soinnut, Kohdistus
- **Pääsyehdot** Verkossa luettava HTML-materiaali sekä ladattavat notebookit; käyttää libfmp-kirjastoa.
- [Dokumentaatio / ehdot](<https://www.audiolabs-erlangen.de/resources/MIR/FMP/C0/C0.html>)
- **Tarkistuksen laajuus** 9.12.2026 · Lähdesivu luettu kyllä, näyte avattu ei, käyttötesti tehty ei. Oppimateriaalin esittely ja lisenssiosio tarkistettiin. Notebookeja ei avattu paikallisesti eikä ajettu. [Tarkistuksen lähde](<https://www.audiolabs-erlangen.de/resources/MIR/FMP/C0/C0.html>)
- **Käytetty kirjasto** [libfmp](<https://github.com/groupmm/libfmp>) · Dokumentoitu 9.12.2026. FMP Notebooks käyttää libfmp-kirjastoa. Oppimateriaalin CC BY-NC-SA 4.0 ja kirjaston MIT säilytetään erillisinä. · [Lähde](<https://www.audiolabs-erlangen.de/resources/MIR/FMP/C0/C0.html>)

### [libfmp](<https://github.com/groupmm/libfmp>)

FMP Notebooks -materiaalin musiikinkäsittelymenetelmiä tukeva Python-kirjasto. Tekee oppimateriaalin algoritmeista käytettäviä toteutuksia.

- **Formaatit** Python
- **Sisältö** analyysi
- **Saatavuus** Massalataus · FMP-oppimateriaalin Python-toteutukset
- **Käyttöehdot** Avoin · Kirjaston koodi: MIT. FMP-oppimateriaalin tekstit, kuvat ja äänet eivät saa tätä lisenssiä automaattisesti.
- **Prioriteetti** P1
- **Tarkistustila** Tarkistettu 9.12.2026
- **Käyttötavat** Analyysi, Kehitys
- **Soittimet** Soittimesta riippumaton
- **Resurssityypit** Ohjelmistokirjasto
- **Aiheet** Rytmi, Harmonia, Kohdistus
- **Pääsyehdot** Avoin lähdekoodi ja Python-paketti.
- [Dokumentaatio / ehdot](<https://github.com/groupmm/libfmp/blob/master/LICENSE>)
- **Tarkistuksen laajuus** 9.12.2026 · Lähdesivu luettu kyllä, näyte avattu ei, käyttötesti tehty ei. README ja koodin lisenssi tarkistettiin. Kirjastoa ei asennettu eikä ajettu. [Tarkistuksen lähde](<https://github.com/groupmm/libfmp>)
- **Kirjastoa käyttävä resurssi** [FMP Notebooks](<https://www.audiolabs-erlangen.de/resources/MIR/FMP/C0/C0.html>) · Dokumentoitu 9.12.2026. FMP Notebooks käyttää libfmp-kirjastoa. Oppimateriaalin CC BY-NC-SA 4.0 ja kirjaston MIT säilytetään erillisinä. · [Lähde](<https://www.audiolabs-erlangen.de/resources/MIR/FMP/C0/C0.html>)

### [Sonic Visualiser](<https://www.sonicvisualiser.org/>)

Windows-, macOS- ja Linux-työpöytäsovellus äänityksen, spektrogrammien, annotaatioiden ja analyysikerrosten tutkimiseen.

- **Formaatit** ääni
- **Sisältö** analyysi
- **Saatavuus** Yksittäislataus · Äänitteiden katselu ja analyysi työpöydällä
- **Käyttöehdot** Avoin · Ohjelmisto: GPL-2.0-or-later. Mahdollisilla liitännäisillä omat lisenssinsä.
- **Prioriteetti** P1
- **Tarkistustila** Tarkistettu 9.12.2026
- **Käyttötavat** Harjoittelu, Analyysi
- **Soittimet** Soittimesta riippumaton
- **Resurssityypit** Sovellus
- **Aiheet** Annotointi, Rytmi
- **Pääsyehdot** Maksuttomat työpöytälataukset ja avoin lähdekoodi. Vamp-analyysiliitännäiset asennetaan erikseen.
- [Dokumentaatio / ehdot](<https://www.sonicvisualiser.org/download.html>)
- **Tarkistuksen laajuus** 9.12.2026 · Lähdesivu luettu kyllä, näyte avattu ei, käyttötesti tehty ei. Virallinen sivusto ja latausohje tarkistettu; ohjelmaa ei asennettu. Kaikki analyysit eivät sisälly perusasennukseen, eikä sovellus ole VST/AU-liitännäisten host. [Tarkistuksen lähde](<https://www.sonicvisualiser.org/>)

### [Basic Pitch](<https://github.com/spotify/basic-pitch>)

Työkalu audion muuttamiseen alustavaksi MIDI-transkriptioksi. Tukee moniäänisyyttä ja pitch bend -arvioita; tulosta voi käyttää korjattavana luonnoksena.

- **Formaatit** Python, ääni, MIDI
- **Sisältö** Melodia, analyysi
- **Saatavuus** Massalataus · Äänestä MIDI-luonnokseksi
- **Käyttöehdot** Avoin · Repositorion koodi: Apache-2.0. Syöteäänitteiden ja niiden jatkokäytön oikeudet erikseen.
- **Prioriteetti** P2
- **Tarkistustila** Tarkistettu 9.12.2026
- **Käyttötavat** Analyysi, Kehitys
- **Soittimet** Soittimesta riippumaton
- **Resurssityypit** Sovellus, Ohjelmistokirjasto
- **Aiheet** Transkriptio
- **Pääsyehdot** Avoin lähdekoodi ja paikallisesti ajettava Python-työkalu.
- **Tarkistuksen laajuus** 9.12.2026 · Lähdesivu luettu kyllä, näyte avattu ei, käyttötesti tehty ei. Virallinen README tarkistettu; mallia ei ajettu. Projekti kertoo työkalun toimivan parhaiten yhdellä instrumentilla kerrallaan. Soitinkohtaista tarkkuutta ei tämän kartoituksen yhteydessä mitattu. [Tarkistuksen lähde](<https://github.com/spotify/basic-pitch>)

### [Freesound Loop Annotator](<https://github.com/aframires/freesound-loop-annotator>)

Freesound Loop Datasetin alkuperäinen annotointityökalu ja siihen kuuluva analyysikoodi. Repositoriossa on paikallisesti pystytettävä verkkotyökalu sekä annotaatioiden vertailu- ja benchmark-skriptejä.

- **Formaatit** Verkko
- **Sisältö** analyysi, Metadata
- **Saatavuus** Massalataus · Paikallisesti ajettava annotointityökalu ja vertailukoodi
- **Käyttöehdot** Avoin · Koodi: Apache-2.0. Käsiteltävien Freesound-äänten lisenssit ovat loop-kohtaisia.
- **Prioriteetti** P2
- **Tarkistustila** Tarkistettu 9.12.2026
- **Käyttötavat** Analyysi, Kehitys
- **Soittimet** Soittimesta riippumaton
- **Resurssityypit** Sovellus
- **Aiheet** Annotointi, Arviointimittarit
- **Pääsyehdot** Lähdekoodi on saatavilla GitHubissa paikallista käyttöä varten. Aiemman julkisen verkkopalvelun ylläpito on päättynyt.
- [Dokumentaatio / ehdot](<https://aframires.github.io/freesound-loop-annotator/>)
- **Tarkistuksen laajuus** 9.12.2026 · Lähdesivu luettu kyllä, näyte avattu ei, käyttötesti tehty ei. README, koodin käyttötarkoitus ja julkisen palvelun ylläpitotieto tarkistettu. Palvelua ei käynnistetty eikä vanhan ohjelmiston nykyistä riippuvuusyhteensopivuutta kokeiltu. [Tarkistuksen lähde](<https://github.com/aframires/freesound-loop-annotator>)
- **Työkalun aineisto** [Freesound Loop Dataset](<https://zenodo.org/records/3967852>) · Dokumentoitu 9.12.2026. Alkuperäinen annotointityökalu ja aineiston analyysi-/benchmark-koodi. Julkisen palvelun ylläpito on päättynyt; yhteys tarkoittaa saatavilla olevaa koodia. · [Lähde](<https://github.com/aframires/freesound-loop-annotator>)

### [Open Music Theory](<https://viva.pressbooks.pub/openmusictheory/>)

Avoin musiikinteorian oppikirja: rytmi, harmonia ja jazz. PDF-työkirja ja digitaalisiin tehtäviin MuseScore-pohjia.

- **Formaatit** Verkko, PDF, MuseScore
- **Sisältö** analyysi, Soinnut, rakenne
- **Saatavuus** Verkkokäyttö · Musiikinteorian verkkokirja ja työkirjat
- **Käyttöehdot** Käyttöehdoin · CC BY-SA 4.0, ellei osan yhteydessä ilmoiteta muuta; musiikkiesimerkkien poikkeukset tarkistettava.
- **Prioriteetti** P1
- **Tarkistustila** Tarkistettu 9.12.2026
- **Käyttötavat** Harjoittelu, Analyysi
- **Soittimet** Soittimesta riippumaton
- **Resurssityypit** Tietolähde, Harjoituskokoelma
- **Aiheet** Rytmi, Harmonia, Soinnut
- **Pääsyehdot** Maksuton verkkokirja ja tehtävämateriaali.
- [Dokumentaatio / ehdot](<https://viva.pressbooks.pub/openmusictheory/chapter/digital-workbook/>)
- [PDF-työkirjan sivu](<https://viva.pressbooks.pub/openmusictheory/chapter/pdf-workbook/>)
- **Tarkistuksen laajuus** 9.12.2026 · Lähdesivu luettu kyllä, näyte avattu ei, käyttötesti tehty ei. Digitaalinen työkirjasivu avattu. PDF-työkirja löytyi alkuperäissivun hakutuloksesta, mutta PDF:ää ei avattu. [Tarkistuksen lähde](<https://viva.pressbooks.pub/openmusictheory/chapter/digital-workbook/>)

### [alphaTab](<https://www.alphatab.net/>)

Selaimeen upotettava nuotti- ja TAB-renderöinti sekä toisto. Dokumentoitu Guitar Pro 3–8- ja MusicXML-tuki.

- **Formaatit** Guitar Pro, MusicXML, SVG, API
- **Sisältö** soitin, Partituuri
- **Saatavuus** Massalataus · Nuotti- ja tabulatuurirenderöinti ja toisto
- **Käyttöehdot** Avoin · Dokumentoidun version kirjastolisenssi on MPL-2.0. Käytettävän julkaisuversion ehdot ja syötenuottien oikeudet tarkistetaan erikseen.
- **Prioriteetti** P1
- **Tarkistustila** Tarkistettu 9.12.2026
- **Käyttötavat** Kehitys, Harjoittelu
- **Soittimet** Sähköbasso, Sähkökitara, Kitara
- **Resurssityypit** Ohjelmistokirjasto
- **Aiheet** Nuotinnus, Soittotekniikka
- **Pääsyehdot** Avoin ohjelmistokirjasto; ei valmista harjoitusmateriaalikokoelmaa.
- [Dokumentaatio / ehdot](<https://www.alphatab.net/docs/introduction>)
- **Tarkistuksen laajuus** 9.12.2026 · Lähdesivu luettu kyllä, näyte avattu ei, käyttötesti tehty ei. Virallinen dokumentaatio ja lisenssitieto tarkistettu. Formaattilukijoita tai toistoa ei ajettu. [Tarkistuksen lähde](<https://www.alphatab.net/docs/introduction>)

### [Verovio](<https://github.com/rism-digital/verovio>)

Nuottien renderöinti SVG:ksi MEI-pohjalta; dokumentoituja tuonteja ovat MusicXML, Humdrum ja ABC. JavaScript- ja Python-rajapinnat.

- **Formaatit** MEI, MusicXML, ABC, SVG, API
- **Sisältö** Partituuri
- **Saatavuus** Massalataus · Nuottien renderöinti verkkosivuille ja sovelluksiin
- **Käyttöehdot** Avoin · Projektin README ilmoittaa LGPL-3.0-lisenssin; nuottiaineiston oikeudet erilliset.
- **Prioriteetti** P2
- **Tarkistustila** Tarkistettu 9.12.2026
- **Käyttötavat** Kehitys, Analyysi
- **Soittimet** Soittimesta riippumaton
- **Resurssityypit** Ohjelmistokirjasto
- **Aiheet** Nuotinnus
- **Pääsyehdot** Avoin ohjelmistokirjasto.
- [Dokumentaatio / ehdot](<https://book.verovio.org/toolkit-reference/input-formats.html>)
- **Tarkistuksen laajuus** 9.12.2026 · Lähdesivu luettu kyllä, näyte avattu ei, käyttötesti tehty ei. Virallinen projekti ja tuontiformaattien dokumentaatio tarkistettu; muunnosta tai SVG-renderöintiä ei ajettu. [Tarkistuksen lähde](<https://github.com/rism-digital/verovio>)

### [ChordPro](<https://www.chordpro.org/>)

Tekstimuotoisista soinnuista ja sanoituksesta PDF-laululappuja ja laulukirjoja; transponointi ja sointukaaviot. Pelkkä sointulappu ei sisällä nuotinnettua melodiaa.

- **Formaatit** ChordPro, PDF
- **Sisältö** Soinnut, sanoitus
- **Saatavuus** Massalataus · Sointu- ja sanoituslappujen tuottaminen
- **Käyttöehdot** Avoin · Artistic-2.0. Käsiteltävien sävellysten ja sanoitusten oikeudet erilliset.
- **Prioriteetti** P2
- **Tarkistustila** Tarkistettu 9.12.2026
- **Käyttötavat** Kehitys, Yhteissoitto, Harjoittelu
- **Soittimet** Kitara, Soittimesta riippumaton
- **Resurssityypit** Sovellus
- **Aiheet** Nuotinnus, Soinnut
- **Pääsyehdot** Avoin komentorivityökalu.
- [Dokumentaatio / ehdot](<https://www.chordpro.org/chordpro/using-chordpro/>)
- [Lähdekoodi](<https://github.com/ChordPro/chordpro>)
- [Ohjelmiston lisenssi](<https://github.com/ChordPro/chordpro/blob/master/LICENSE>)
- **Tarkistuksen laajuus** 9.12.2026 · Lähdesivu luettu kyllä, näyte avattu ei, käyttötesti tehty ei. Viralliset käyttöohjeet ja lisenssi tarkistettu. PDF-generointia ei ajettu. [Tarkistuksen lähde](<https://github.com/ChordPro/chordpro>)
