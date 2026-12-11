# musiResu – Nuottinokkaeläimen resurssihakemisto

Ilmaiset ja osittain ilmaiset nuotit, lead sheetit, fakebookit, harjoitusmateriaalit, musiikkiaineistot sekä musiikilliset haku- ja analyysityökalut.

## Käyttö

Avaa `index.html` selaimessa. Yhden sarakkeen hakemisto toimii paikallisesti ilman palvelinta, ulkoista JavaScriptiä tai verkkoseurantaa. Linkit vaativat verkkoyhteyden. Haku, suodatus, suosikit, tiivis näkymä ja JSON/CSV-vienti toimivat selaimessa.

Valitse **Harjoittelu**, **Yhteissoitto** tai **Analyysi tai kehitys**. Lisäsuodattimista voit rajata tuloksia myös soittimen ja resurssityypin perusteella. Soittimen rajaus näyttää lähteet, joille kyseinen soitin on kirjattu.

**Aihealueet**-puu pysyy leveässä näkymässä vasemmalla vieritettäessä. Kapeassa näkymässä sen voi avata haun alla olevasta painikkeesta. Aihealueen nimi vie osioon, nuoli avaa sen lähdelistan ja ↗ vie alkuperäiseen lähteeseen. **Vain suosikit**, **Tiivis näkymä** ja **Vie tulokset** pysyvät näkyvissä vieritettäessä.

Valitse **Vie tulokset → Kirjanmerkit (HTML)**, niin saat näkyvät lähteet selaimeen tuotavana kirjanmerkkitiedostona. Lähteet ryhmitellään aihealueittain Nuottinokkaeläin-kansioon.

## Ylläpito

- `data/resources.json`: varsinainen lähderekisteri, ainoa ylläpidettävä aineisto.
- `src/index.template.html`: sivupohja.
- `src/styles.css` ja `src/catalog.js`: ulkoasu ja hakemiston toiminnot, jotka generaattori upottaa sivuun.
- `scripts/build.py`: Python 3 -generaattori ja tietojen validointi (ei ulkoisia riippuvuuksia).
- `index.html` ja `resources.md`: generoidut HTML- ja Markdown-hakemistot, pidetään versionhallinnassa.
- `.github/workflows/check.yml` tarkistaa generoidut HTML- ja Markdown-hakemistot. Markdown-tiedoston voi ladata GitHubissa ajon **Artifacts**-osiosta nimellä `musiResu-resources`.

Muokkaa JSON-rekisteriä ja suorita:

```sh
python3 scripts/build.py
python3 scripts/build.py --check
```

Build vertaa rekisteriä edellisen `index.html`-sivun sisältöön ja päivittää `updated_at`-kentän paikalliseen päivämäärään, kun rekisterin sisältö on muuttunut. Voit myös asettaa päivämäärän itse ennen buildia. Build luo HTML- ja Markdown-hakemistot samalla ajolla. Lisää `data/resources.json`, `index.html` ja `resources.md` samaan commitiin.

Pelkkä Markdown-vienti onnistuu komennolla `python3 scripts/build.py --markdown resources.md`.

Lisää uusi resurssi kopioimalla olemassa olevan resurssin rakenne. Anna pysyvä yksilöllinen `id`, URL, kategoria, genret, formaatit, sisältötyypit, kuvaus, saatavuus, käyttöoikeusluokka, käyttöoikeushuomautus ja prioriteetti (1–3). Merkitse `verified: true` ja `checked_at` vain, kun lähde on oikeasti tarkistettu. Valinnainen `reference_url` osoittaa dokumentaatioon tai ehtoihin ja `data_url` raakadataan. Tarkistus ei tarkoita jokaisen teoksen oikeuksien tarkastusta.

Käytä suodattimien arvoissa rekisterin olemassa olevia kirjoitusasuja, kuten `Melodia` ja `MusicXML`. Valinnainen `featured_ids` määrittää poimintojen lähteet ja järjestyksen.

### Skeema 1.1

Versio 1.1 lisää valinnaisia kenttiä. Migraatiossa vaihda `schema_version` arvoon `1.1` ja lisää metatietoja tietueisiin sitä mukaa kuin niille on lähde. Versio 1.0 toimii edelleen samalla generaattorilla. Vanhat kentät, ID:t ja suosikit ovat yhteensopivia.

| Kenttä | Sisältö |
| --- | --- |
| `use_cases` | `practice` (harjoittelu), `ensemble` (yhteissoitto), `analysis` (analyysi) ja `development` (kehitys). Kortilla voi olla useita käyttötapoja. |
| `instruments`, `resource_types`, `topics` | Soittimet, resurssityypit ja aiheet. Konearvot ja niiden suomennokset ovat rakennusskriptin `LABELS`-sanastossa. Esimerkiksi `electric_bass`, `recorder_bass` ja `concert_flute` ovat eri soittimia. |
| `access_details`, `provenance` | Pääsyehdot, kuten jäsenyys tai sähköpostivaatimus, sekä aineiston alkuperä ja annotointitapa. Kohdekohtaiset lisenssit, esimerkiksi koodin ja aineiston ehdot, kirjataan `rights`-kenttään. |
| `links` | Lisälinkit olioina, joilla on `url` ja `label`. |
| `verification` | `method` (`primary_source_review`), `checked_at`, `source_url`, `limitations_fi` ja tarkistuksen osat `page_reviewed`, `sample_opened`, `runtime_tested`. `true` tarkoittaa, että vaihe tehtiin, `false` että vaihetta ei tehty tai se ei onnistunut ja `null` että sen tila on tuntematon. |
| `relations` | Suhteet sisältävät `type`, `target_id`, `evidence_url`, `checked_at` ja `verification_level` (`documented` tai `runtime_tested`). Tyyppisanasto on `RELATION_LABELS`. Tarvittaessa lisää `loader_name`, `dataset_version`, `library_version_constraint` tai `notes_fi`. Hakemisto näyttää myös käänteisen yhteyden. |

Uuden kortin `verified` kertoo, onko alkuperäislähde tarkistettu. Näytteen avaaminen ja käyttötesti kirjataan erikseen `verification`-kenttään. Aiemman kortin `verified` ja `checked_at` säilyttävät aiemman tarkistuksen tiedot.

JSON-vienti säilyttää valittujen korttien tietueet. CSV-viennissä uudet kentät ovat JSON-arvoja omissa soluissaan. Tyhjä solu tarkoittaa puuttuvaa kenttää. Suodatetun viennin suhdelinkki voi osoittaa ID:hen, joka jäi rajauksen ulkopuolelle.

## Käyttöoikeudet

Hakemisto sisältää linkkejä ja lähdekuvauksia, ei kolmansien osapuolten nuotteja. Ilmainen käyttö ei tarkoita oikeutta massalataukseen, uudelleenjakeluun tai mallien kouluttamiseen. Tarkista lähdekohtaiset ehdot. Aineiston tai tämän repositorion lisenssiä ei päätetä automaattisesti; valitse oman koodin ja metadatan lisenssi ennen julkaisua.
