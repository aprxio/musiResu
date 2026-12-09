# musiResu – Nuottinokkaeläimen resurssihakemisto

Ilmaiset ja osittain ilmaiset nuotit, lead sheetit, fakebookit, MIDI-, ABC- ja MusicXML-kokoelmat sekä musiikilliset haku- ja analyysipalvelut.

## Käyttö

Avaa `index.html` selaimessa. Yhden sarakkeen hakemisto toimii paikallisesti ilman palvelinta, ulkoista JavaScriptiä tai verkkoseurantaa. Linkit vaativat verkkoyhteyden. Haku, suodatus, suosikit, tiivis näkymä ja JSON/CSV-vienti toimivat selaimessa.

Valitse **Vie tulokset → Kirjanmerkit (HTML)**, niin saat näkyvät lähteet selaimeen tuotavana kirjanmerkkitiedostona. Lähteet ryhmitellään aihealueittain Nuottinokkaeläin-kansioon.

## Ylläpito

- `data/resources.json`: varsinainen lähderekisteri, ainoa ylläpidettävä aineisto.
- `src/index.template.html`: sivupohja.
- `src/styles.css` ja `src/catalog.js`: ulkoasu ja hakemiston toiminnot, jotka generaattori upottaa sivuun.
- `scripts/build.py`: Python 3 -generaattori ja tietojen validointi (ei ulkoisia riippuvuuksia).
- `index.html` ja `resources.md`: generoidut HTML- ja Markdown-hakemistot, pidetään versionhallinnassa.
- `.github/workflows/check.yml`: tarkistaa generoidun HTML-sivun ja tuottaa `resources.md`-tiedoston. Tiedoston voi ladata GitHubissa ajon **Artifacts**-osiosta nimellä `musiResu-resources`.

Muokkaa JSON-rekisteriä ja suorita:

```sh
python3 scripts/build.py
python3 scripts/build.py --check
```

Build vertaa rekisteriä edellisen `index.html`-sivun sisältöön ja päivittää `updated_at`-kentän paikalliseen päivämäärään, kun rekisterin sisältö on muuttunut. Voit myös asettaa päivämäärän itse ennen buildia. Build luo HTML- ja Markdown-hakemistot samalla ajolla. Lisää `data/resources.json`, `index.html` ja `resources.md` samaan commitiin.

Pelkkä Markdown-vienti onnistuu komennolla `python3 scripts/build.py --markdown resources.md`.

Lisää uusi resurssi kopioimalla olemassa olevan resurssin rakenne. Anna pysyvä yksilöllinen `id`, URL, kategoria, genret, formaatit, sisältötyypit, kuvaus, saatavuus, käyttöoikeusluokka, käyttöoikeushuomautus ja prioriteetti (1–3). Merkitse `verified: true` ja `checked_at` vain, kun lähde on oikeasti tarkistettu. Valinnainen `reference_url` osoittaa dokumentaatioon tai ehtoihin ja `data_url` raakadataan. Tarkistus ei tarkoita jokaisen teoksen oikeuksien tarkastusta.

Käytä suodattimien arvoissa rekisterin olemassa olevia kirjoitusasuja, kuten `Melodia` ja `MusicXML`. Valinnainen `featured_ids` määrittää poimintojen lähteet ja järjestyksen.

## Käyttöoikeudet

Hakemisto sisältää linkkejä ja lähdekuvauksia, ei kolmansien osapuolten nuotteja. Ilmainen käyttö ei tarkoita oikeutta massalataukseen, uudelleenjakeluun tai mallien kouluttamiseen. Tarkista lähdekohtaiset ehdot. Aineiston tai tämän repositorion lisenssiä ei päätetä automaattisesti; valitse oman koodin ja metadatan lisenssi ennen julkaisua.
