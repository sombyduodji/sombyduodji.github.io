#!/usr/bin/env python3
"""Tekee index.html:n neljällä kielellä (suomi, norja, pohjoissaame, englanti).

Kaikki tekstit ovat tässä tiedostossa kielittäin; sivu näyttää valitun kielen lippupainikkeista.
Käyttö: python3 make_page.py
Pohjoissaame on konekäännös, joka on tarkistettu saamen oikolukijalla (Divvun / libvoikko 'se').
"""
import html

LANGS = [  # koodi, nimi omalla kielellään, html lang
    ("fi", "Suomi", "fi"),
    ("nb", "Norsk", "nb"),
    ("se", "Sámegiella", "se"),
    ("en", "English", "en"),
]

GIEVRA_APK = "https://github.com/sombyduodji/gievra/releases/latest/download/Gievra-android-arm64.apk"

T = {
    # ---------------------------------------------------------------- suomi
    "fi": dict(
        title="Sombyduodji – sovellukset",
        desc="Maksuttomia ja avoimia sovelluksia: Gievra – Treenipäiväkirja, Sátni FST -pohjoissaamen sanakirja ja "
        "Sátnemátki-sanapeli lapsille. Ei mainoksia, ei tiliä, lähdekoodi avoimena.",
        tagline="Pieniä sovelluksia saamen kieleen ja arkeen.",
        lead="Teen maksuttomia ja avoimia sovelluksia: pohjoissaamen sanakirjan, sanapelin lapsille ja "
        "treenipäiväkirjan. Kaikki ovat ilmaisia, eikä niissä ole mainoksia, tiliä tai seurantaa.",
        chips=["Maksuton", "Avoin lähdekoodi (GPL-3.0)", "Ei mainoksia", "Ei tiliä", "Toimii ilman verkkoa"],
        note="🛠️ Sovellukset ovat kehityksessä: ominaisuudet, ulkoasu ja tiedostomuodot voivat vielä muuttua. "
        "Palaute auttaa päättämään, mihin keskitytään.",
        apps="Sovellukset",
        partner=("Sátnemátki etsii yhteistyökumppania",
                 "Oletko opettaja, kielipesän työntekijä, vanhempi tai saamen kielen osaaja? Auta kehittämään peliä oikeaan suuntaan.",
                 "Ota yhteyttä"),
        langs_label="Kielet",
        gievra_what="Treenipäiväkirja salille ja kuntoiluun · Android ja selain",
        gievra_status="Juuri julkaistu · päivittyy usein",
        gievra_desc="<i>Gievra</i> on pohjoissaamea ja tarkoittaa <i>vahvaa</i>. Treenit tallentuvat tavallisina "
        "Markdown-tiedostoina omaan kansioosi: <i>sinun treenisi, sinun tiedostosi</i>.",
        gievra_feats=[
            "sarjan kirjaus yhdellä napautuksella, lämmittelysarjat ja painoehdotukset valmiina",
            "valmiit treeniohjelmat: voimanosto, lihaskasvu, rasvanpoltto, yleiskunto, kahvakuula ja kehonpaino",
            "valinnainen GPS juoksuun, kävelyyn ja pyöräilyyn; reitti kartalla ja .gpx-tiedostona, korjautuu poluille; nousut, korkeusprofiili ja kilometrien vauhti (kaikki karttamaat); offline-kartat Suomeen, Pohjoismaihin, Iso-Britanniaan ja Espanjaan",
            "syke, kalorit ja askeleet kellosta Health Connectin kautta (Android, vain luku), myös tehty liikunta ja salitreeni kokonaisena; päivän askeleet ilman päällekkäisyyksiä etusivulla, kalenterissa ja tilastoissa, kävelymaton askeleet mukana",
            "sykevyö Bluetoothilla (Polar H10 ym.): syke treenin ja palautuksen aikana, sykekäyrä, sykealueet ja kalorit; myös kellon sykekäyrä Health Connectista",
            "palautusajastin, tilastot (viikko–vuosi), ennätykset ja liikeohjeet animaatioineen; kehonpainon seuranta",
            "juoksulle oma kehitysnäkymä: vauhti, kilometrit, kevyiden lenkkien kehitys ja ennätykset",
        ],
        # Uusin ensin. Sivulla näkyy kaksi ensimmäistä, loput avattavassa listassa.
        gievra_news_labels=("Uutta", "Näytä vanhemmat versiot"),
        gievra_news=[
            ("0.7.9.6", "korjaus: tuodun kävelyn askeleet lasketaan päivään, vaikka korjaat sen sykettä käsin"),
            ("0.7.9.5", "korjaus: Health Connectista lisätyn kävelyn askeleet näkyvät etusivulla heti"),
            ("0.7.9.4", "sykevyön tiedot voi palauttaa, vaikka niitä on muutettu, ja korjauksia"),
            ("0.7.9.3", "lääkäriohjeet kaikilla kielillä, sijainti pois Androidin varmuuskopiosta ja korjauksia"),
            ("0.7.9.2", "liikkeiden nimet, liikevinkit ja vammatilan ohjeet pohjoissaameksi"),
            ("0.7.9.1", "saamenkielisten tekstien korjauksia"),
            ("0.7.9", "Liikuntapaikat-kartta (kuntosalit, kentät, uimapaikat, laavut) sekä Suomen ladut ja reitit, Suomessa myös ilman ladattua karttaa"),
            ("0.7.8", "lihaskartta viikon kuormasta, kuntosalit ja ulkokuntosalit reittikartalla"),
            ("0.7.7.3", "selkeä ilmoitus vioittuneesta FitNotes-tiedostosta"),
            ("0.7.7.2", "turvallisempi FitNotes-tuonti"),
            ("0.7.7.1", "yli puolenyön jatkuva salitreeni näkyy salipaneelissa Jatka-rivinä"),
            ("0.7.7", "Seuraava treeni -kortin Aloita aloittaa päivän suoraan, salipaneelin ALOITA UUSI ei sekoita keskeneräiseen treeniin"),
            ("0.7.6.3", "keston muokkaus ei siirrä matkalla tehdyn treenin aloitusaikaa"),
            ("0.7.6.2", "matkalla tehdyn treenin aloitusaika pysyy oikeana kellojen siirtoyönä"),
            ("0.7.6.1", "tauon kuvake isompi kalenterissa"),
            ("0.7.6", "treeni muistaa aikavyöhykkeen matkoilla, päällekkäinen tauko kysyy ensin"),
            ("0.7.5.9", "Health Connect -painike oikealla paikallaan"),
            ("0.7.5.8", "tilastojen kalenteri päivittyy heti"),
            ("0.7.5.7", "tilastoissa viimeiset 30 päivää"),
            ("0.7.5.6", "taukojen värit kalenterin selitteessä"),
            ("0.7.5.5", "taukopäivät näkyvämmin kalenterissa"),
            ("0.7.5.4", "muistiinpanot yhteenvedossa"),
            ("0.7.5.3", "muistiinpanot suoraan tallennettuun treeniin"),
            ("0.7.5.2", "korjauksia sarjan kirjaukseen ja yöarvoihin"),
            ("0.7.5", "selkeämpi sarjan kirjaus ja painoehdotuksen valinta (ehdotus, paras 6 viikolta tai pois)"),
            ("0.7.4.1", "ennätyskortit (paras nosto ja arvioitu maksimi nyt)"),
            ("0.7.4", "univaiheet unen napautuksella ja Tilastoihin Uni ja palautuminen"),
            ("0.6.9", "valinnaiset Palautuminen- ja Uni-kortit (yösyke, HRV, hengitys, happi, lämpö, uni ja kuormitus omaan tasoon verrattuna vihreänä, keltaisena tai punaisena), kehitys tilastoissa, juoksuvauhdin kehitystavoitteet, hex bar ja liikekohtainen tanko"),
            ("0.6.8", "uusi ulkoasu alapalkilla, treeni jatkuu taustalla kesken lenkin, kalorit renkaana (aktiiviset ja kokonaiskulutus; kävely vauhdista), vammatila keventää ja korvaa liikkeet; lisäksi tämä tai tuo -liikkeet, jako kuvana, ohjelmapohjat (<code>.gmd</code>) ja tuonti FitNotesista"),
        ],
        gievra_langs="käyttöliittymä suomeksi, englanniksi ja kokeellisesti pohjoissaameksi (tarkistettu vain kielityökaluilla); "
        "liikkeiden nimet "
        "suomeksi, englanniksi, molemmilla tai saameksi.",
        gievra_links=["Kotisivu", "Kokeile selaimessa", "Lataa Androidille", "Lähdekoodi", "🗺️ Lataa offline-kartat"],
        satni_what="Pohjoissaame–suomi–norja-sanakirja ja taivutin · Linux, Windows, Android ja selain",
        satni_status="Julkaistu · Google Play ja GitHub · 1.6.6",
        satni_desc="Versio 1.6.6 julkaistiin 28.12.2026 Google Playssa ja GitHubissa. Verkkoversio toimii selaimessa "
        "ilman asennusta osoitteessa satni.somby.fi.",
        satni_feats=[
            "noin 80 000 pohjoissaamen sanaa, joista noin 74 000 täysin taivutustauluin",
            "haku taivutetulla muodolla (<i>dagan</i> → <i>dahkat</i>) tai suomeksi ja norjaksi",
            "astevaihtelu väreillä, ääntäminen puhesynteesillä, historia ja suosikit",
            "sanastot aiheittain äänineen (Biret, Máhtte ja Sunná), kuunteluharjoitus ja pelejä (muistipeli, päivän arvoitus)",
            "omat sanalistat, jaettavat harjoitukset ja pelit sekä varmuuskopio",
            "käyttöohje sovelluksessa; Lause kääntää lauseita pohjoissaamen ja suomen, norjan tai englannin välillä",
            "Androidissa kokeellinen kuvahaku: napauta kuvan saamenkielistä sanaa",
            "toimii ilman verkkoa; kielitieto GiellaLT:ltä, Divvunilta ja Giellateknolta",
        ],
        satni_langs="sanakirja pohjoissaamesta suomeen ja norjaan ja toisin päin; käyttöliittymä suomeksi, "
        "norjaksi ja englanniksi; osalle sanoista käännös myös englanniksi sekä inarin-, luulajan- ja eteläsaameksi; "
        "kokeellisesti koltansaamen sanoja.",
        satni_links=["Kotisivu ja verkkoversio", "Google Play", "Lataukset (GitHub)", "Lähdekoodi"],
        mat_what="Pohjoissaamen sanapeli lapsille · selaimessa",
        mat_status="Teknologiademo",
        mat_desc="<i>Sátnemátki</i> tarkoittaa sanamatkaa. Pelaaja kulkee paikasta toiseen Máhttena tai Biretinä, "
        "peli sanoo saamenkielisen sanan ja pelaaja etsii sen tarkoittaman asian. Hävitä ei voi.",
        mat_feats=[
            "koti, metsä, kauppa, rautakauppa, kirjasto, luokka, parkkipaikka ja laavu",
            "kosketus näyttää sanan saameksi ja suomeksi, joten aiempaa osaamista ei tarvita",
            "numerot sanoina ja numeroina, kaupassa ostoslista ja maksaminen",
        ],
        mat_langs="pohjoissaamen sanat suomennoksineen; käyttöliittymä suomeksi.",
        mat_links=["Pelaa selaimessa", "Lähdekoodi"],
        free_h="Maksuton ja avoin",
        free=[
            ("Ilmainen", "Kaikki sovellukset ovat ja pysyvät maksuttomina. Ei mainoksia, ei tilauksia, ei kirjautumista."),
            ("Avoin lähdekoodi", "Lähdekoodi on GitHubissa GNU GPL v3.0 -lisenssillä: saat käyttää, tutkia, muokata ja jakaa."),
            ("Tietosi pysyvät sinulla", "Sovellukset toimivat ilman verkkoa, eivätkä ne lähetä tietojasi minnekään. "
             "Poikkeuksena valinnaiset toiminnot, kuten Sátni FST:n ääntäminen (Divvunin puhesynteesi) ja kokeellinen kuvahaku."),
        ],
        fb_h="Palaute on aina tervetullutta",
        fb_intro="Virheet, ideat, käännöskorjaukset ja kaikki muu auttavat sovelluksia eteenpäin:",
        fb_gievra="Gievra: {mail} tai sovelluksessa Lisää → <i>Ilmoita ongelmasta</i>",
        fb_satni="Sátni FST ja Sátnemátki: {mail}",
        fb_github="GitHubissa: {link} (kunkin sovelluksen virheilmoitukset ja ehdotukset)",
        coffee="Jos sovelluksista on sinulle hyötyä, voit {link} ☕",
        coffee_link="tarjota kahvit",
        mt_note="",
        footer="Sombyduodji · Juha Somby",
        icon_alt=["Gievran logo: kahvakuula", "Sátni FST:n logo: saamen lipun värinen pisara",
                  "Sátnemátki: isometrinen koti, jossa perhe ja Biret"],
    ),
    # ---------------------------------------------------------------- norsk
    "nb": dict(
        title="Sombyduodji – apper",
        desc="Gratis apper med åpen kildekode: Gievra (treningsdagbok), Sátni FST (nordsamisk ordbok) og Sátnemátki "
        "(ordspill for barn). Ingen reklame, ingen konto.",
        tagline="Små apper for samisk språk og hverdag.",
        lead="Jeg lager gratis og åpne apper: en nordsamisk ordbok, et ordspill for barn og en treningsdagbok. "
        "Alle er gratis, uten reklame, konto eller sporing.",
        chips=["Gratis", "Åpen kildekode (GPL-3.0)", "Ingen reklame", "Ingen konto", "Virker uten nett"],
        note="🛠️ Appene er under utvikling: funksjoner, utseende og filformater kan fortsatt endres. "
        "Tilbakemeldinger hjelper meg å velge hva jeg skal prioritere.",
        apps="Apper",
        partner=("Sátnemátki søker samarbeidspartner",
                 "Er du lærer, ansatt i et språkreir, forelder eller god i samisk? Hjelp til med å utvikle spillet i riktig retning.",
                 "Ta kontakt"),
        langs_label="Språk",
        gievra_what="Treningsdagbok for styrketrening og mosjon · Android og nettleser",
        gievra_status="Nettopp lansert · oppdateres ofte",
        gievra_desc="<i>Gievra</i> er nordsamisk og betyr <i>sterk</i>. Øktene lagres som vanlige Markdown-filer "
        "i en mappe du velger: <i>din trening, dine filer</i>.",
        gievra_feats=[
            "logg et sett med ett trykk, oppvarmingssett og vektforslag ferdig utfylt",
            "ferdige treningsprogrammer: styrkeløft, muskelvekst, fettforbrenning, allsidig form, kettlebell og kroppsvekt",
            "valgfri GPS for løping, gåing og sykling; ruten på kart og som .gpx-fil, tilpasses stiene; stigning, høydeprofil og tempo per kilometer (alle kartlandene); frakoblede kart for Norden, Storbritannia og Spania",
            "puls, kalorier og skritt fra klokka via Health Connect (Android, kun lesing), også en fullført økt eller styrkeøkt; daglige skritt uten duplikater på startsiden, i kalenderen og i statistikken, med skritt fra tredemølle",
            "pulsbelte via Bluetooth (Polar H10 m.fl.): puls under økta og pausene, pulskurve, pulssoner og kalorier; også pulskurve fra klokka via Health Connect",
            "pausetimer, statistikk (uke–år), rekorder og øvelsesveiledninger med animasjoner; vektlogg",
            "egen utviklingsvisning for løping: tempo, kilometer, rolige turer over tid og rekorder",
        ],
        # Uusin ensin. Sivulla näkyy kaksi ensimmäistä, loput avattavassa listassa.
        gievra_news_labels=("Nytt", "Vis eldre versjoner"),
        gievra_news=[
            ("0.7.9.5", "rettelse: skritt fra en gåtur lagt til fra Health Connect vises på startsiden med en gang"),
            ("0.7.9.4", "data fra pulsbeltet kan gjenopprettes selv om de er endret, og rettelser"),
            ("0.7.9.3", "råd om når du bør til lege på alle språk, posisjonen er ikke lenger med i Androids sikkerhetskopi, og rettelser"),
            ("0.7.9.2", "navn på øvelser, tips til øvelser og skaderåd på nordsamisk"),
            ("0.7.9.1", "rettelser i de samiske tekstene"),
            ("0.7.9", "kart over treningssteder (treningssentre, baner, badeplasser, gapahuker) og skiløyper og turløyper i Finland, der også uten nedlastet kart"),
            ("0.7.8", "muskelkart over ukens belastning, treningssentre og utendørs treningsparker på rutekartet"),
            ("0.7.7.3", "tydelig melding om skadde FitNotes-filer"),
            ("0.7.7.2", "tryggere FitNotes-import"),
            ("0.7.7.1", "en gymøkt som varer over midnatt vises som Fortsett i gympanelet"),
            ("0.7.7", "Start på kortet Neste økt starter dagen direkte, START NY i gympanelet blandes ikke inn i en uferdig økt"),
            ("0.7.6.3", "å endre varigheten flytter ikke lenger starttiden for økter på reise"),
            ("0.7.6.2", "starttiden for økter på reise blir riktig natten klokka stilles"),
            ("0.7.6.1", "større pauseikon i kalenderen"),
            ("0.7.6", "øktene husker tidssonen på reise, overlappende pauser spør først"),
            ("0.7.5.9", "Health Connect-knappen er på rett plass igjen"),
            ("0.7.5.8", "kalenderen i statistikken oppdateres med en gang"),
            ("0.7.5.7", "siste 30 dager i statistikken"),
            ("0.7.5.6", "pausefarger i kalenderforklaringen"),
            ("0.7.5.5", "tydeligere pausedager i kalenderen"),
            ("0.7.5.4", "notater i sammendraget"),
            ("0.7.5.3", "notater rett i en lagret økt"),
            ("0.7.5.2", "rettelser i registrering av sett og nattlige verdier"),
            ("0.7.5", "tydeligere registrering av sett og valg av vektforslag (forslag, beste på 6 uker eller av)"),
            ("0.7.4.1", "rekordkort (beste løft og estimert maks nå)"),
            ("0.7.4", "søvnstadier når du trykker på søvnen, og Søvn og restitusjon i statistikken"),
            ("0.6.9", "valgfrie kort for restitusjon og søvn (nattpuls, HRV, pust, oksygen, temperatur, søvn og belastning sammenlignet med ditt eget nivå i grønt, gult eller rødt), utvikling i statistikken, mål for løpetempo, hex bar og egen stang per øvelse"),
            ("0.6.8", "nytt utseende med fanelinje nederst, økten fortsetter i bakgrunnen midt på turen, kalorier som ring (aktive og totalt; gange ut fra fart), skademodus letter og erstatter øvelser; dessuten dette-eller-det-øvelser, deling som bilde, programmaler (<code>.gmd</code>) og import fra FitNotes"),
        ],
        gievra_langs="brukergrensesnitt på finsk, engelsk og eksperimentelt på nordsamisk (bare kontrollert med språkverktøy); navn på "
        "øvelser på finsk, engelsk, begge eller nordsamisk.",
        gievra_links=["Hjemmeside", "Prøv i nettleseren", "Last ned for Android", "Kildekode", "🗺️ Last ned offline-kart"],
        satni_what="Nordsamisk–finsk–norsk ordbok og bøyingsverktøy · Linux, Windows, Android og nettleser",
        satni_status="Utgitt · Google Play og GitHub · 1.6.6",
        satni_desc="Versjon 1.6.6 ble utgitt 28.12.2026 på Google Play og GitHub. Nettversjonen virker i nettleseren "
        "uten installasjon på adressen satni.somby.fi.",
        satni_feats=[
            "rundt 80 000 nordsamiske ord, rundt 74 000 av dem med fullstendige bøyingstabeller",
            "søk med en bøyd form (<i>dagan</i> → <i>dahkat</i>) eller på finsk og norsk",
            "stadieveksling i farger, uttale med talesyntese, historikk og favoritter",
            "ordlister etter tema med lyd (Biret, Máhtte og Sunná), lytteøving og spill (memory, dagens gåte)",
            "egne ordlister, delbare øvelser og spill og sikkerhetskopi",
            "brukerveiledning i appen; Lause oversetter setninger mellom nordsamisk og finsk, norsk eller engelsk",
            "eksperimentelt bildesøk på Android: trykk på et samisk ord i bildet",
            "virker uten nett; språkdata fra GiellaLT, Divvun og Giellatekno",
        ],
        satni_langs="ordbok fra nordsamisk til finsk og norsk og motsatt vei; brukergrensesnitt på finsk, norsk og engelsk; "
        "for noen ord også oversettelser til engelsk, enaresamisk, lulesamisk og sørsamisk; eksperimentelt "
        "skoltesamiske ord.",
        satni_links=["Hjemmeside og nettversjon", "Google Play", "Nedlastinger (GitHub)", "Kildekode"],
        mat_what="Nordsamisk ordspill for barn · i nettleseren",
        mat_status="Teknologidemo",
        mat_desc="<i>Sátnemátki</i> betyr ordreise. Spilleren går fra sted til sted som Máhtte eller Biret, "
        "spillet sier et samisk ord, og spilleren finner tingen ordet betyr. Det går ikke an å tape.",
        mat_feats=[
            "hjemme, skogen, matbutikken, jernvarehandelen, biblioteket, klasserommet, parkeringsplassen og lavvoen",
            "trykk på noe for å se ordet på samisk og finsk, så ingen forkunnskaper trengs",
            "tall som ord og sifre, handleliste og betaling i butikken",
        ],
        mat_langs="nordsamiske ord med finsk oversettelse; brukergrensesnitt på finsk.",
        mat_links=["Spill i nettleseren", "Kildekode"],
        free_h="Gratis og åpent",
        free=[
            ("Gratis", "Alle appene er og forblir gratis. Ingen reklame, ingen abonnement, ingen innlogging."),
            ("Åpen kildekode", "Kildekoden ligger på GitHub under GNU GPL v3.0: du kan bruke, studere, endre og dele den."),
            ("Dataene dine blir hos deg", "Appene virker uten nett og sender ikke dataene dine noe sted. Unntak er "
             "valgfrie funksjoner, som uttalen i Sátni FST (Divvuns talesyntese) og det eksperimentelle bildesøket."),
        ],
        fb_h="Tilbakemeldinger er alltid velkomne",
        fb_intro="Feil, ideer, rettelser til oversettelser og alt annet hjelper appene videre:",
        fb_gievra="Gievra: {mail} eller i appen Lisää (Mer) → <i>Ilmoita ongelmasta</i> (rapporter et problem)",
        fb_satni="Sátni FST og Sátnemátki: {mail}",
        fb_github="På GitHub: {link} (feilrapporter og forslag for hver app)",
        coffee="Hvis appene er nyttige for deg, kan du {link} ☕",
        coffee_link="spandere en kaffe",
        mt_note="",
        footer="Sombyduodji · Juha Somby",
        icon_alt=["Gievras logo: en kettlebell", "Sátni FSTs logo: en dråpe i det samiske flaggets farger",
                  "Sátnemátki: et isometrisk hjem med familie og Biret"],
    ),
    # ---------------------------------------------------------------- davvisámegiella
    "se": dict(
        title="Sombyduodji – prográmmat",
        desc="Nuvttá ja rabas prográmmat: Gievra (hárjehallanbeaivegirji), Sátni FST (davvisámegiel sátnegirji) ja "
        "Sátnemátki (sátnespeallu mánáide). Eai reklámat, ii kontu.",
        tagline="Unna prográmmat sámegiela ja árgabeaivvi várás.",
        lead="Ráhkadan nuvttá ja rabas prográmmaid: davvisámegiel sátnegirjji, sátnespealu mánáide ja "
        "hárjehallanbeaivegirjji. Buot leat nuvttá, eaige dain leat reklámat, kontot iige čuovvun.",
        chips=["Nuvttá", "Rabas gáldokoda (GPL-3.0)", "Eai reklámat", "Ii kontu", "Doaibmá neahta haga"],
        note="🛠️ Prográmmat leat ain ovdánahttimis: doaimmat, hápmi ja fiilahámit sáhttet vel rievdat. "
        "Máhcahat veahkeha mearridit, maid galgá vuoruhit.",
        apps="Prográmmat",
        partner=("Sátnemátki ohcá ovttasbargoguoimmi",
                 "Leatgo oahpaheaddji, giellabeassebargi, váhnen dahje sámegielat olmmoš? Veahket mu ovddidit spealu rivttes guvlui.",
                 "Váldde oktavuođa"),
        langs_label="Gielat",
        gievra_what="Hárjehallanbeaivegirji sállii ja lihkadeapmái · Android ja neahttalohkki",
        gievra_status="Aitto almmuhuvvon · ođasmuvvá dávjá",
        gievra_desc="<i>Gievra</i> mearkkaša <i>nanu</i>. Hárjehallamat vurkejuvvojit dábálaš Markdown-fiilan "
        "du iežat máhppii: <i>du hárjehallamat, du fiillat</i>.",
        gievra_feats=[
            "ráiddu vurken ovttain deaddilemiin, liegganeami ráiddut ja deaddoevttohusat gárvvisin",
            "gárvves hárjehallanprográmmat: fápmolokten, deahkkešattolašvuohta, buoiddi boaldin, oppalaš návccat, "
            "kettlebell ja rumašdeaddu",
            "eaktodáhtolaš GPS viehkamii, vázzimii ja sihkkelastimii; johtolat kárttas ja .gpx-fiilan, divvojuvvo bálgáide; goargŋumat ja allodatprofiila (buot kártariikkat); kárttat interneahta haga: Suopma, Ruoŧŧa, Norga, Dánmárku, Islánda, Stuorra-Británnia ja Spánja",
            "pulsa, kaloriijat ja lávkkit diimmus Health Connect bokte (Android, dušše lohkat), maiddái dahkkon lihkadeapmi ja sállahárjehallan; beaivvi lávkkit almmá duppaliid haga ruovttušearpmas, kaleandaris ja statistihkas, vázzinmašiinna lávkkit mielde",
            "pulsaboagán Bluetoothain (Polar H10 ja earát): pulsa hárjehallama ja vuoiŋŋasteami áigge, pulsakurva, pulsaguovllut ja kaloriijat; maiddái diimmu pulsakurva Health Connect bokte",
            "vuoiŋŋasteami áigemihttár, statistihkka (vahkku–jahki), rekordat ja hárjehusaid rávvagat animašuvnnaiguin; rumašdeattu čuovvun",
            "viehkamii iežas ovdánanoaidnu: leaktu, kilomehterat ja rekordat",
        ],
        # Uusin ensin. Sivulla näkyy kaksi ensimmäistä, loput avattavassa listassa.
        gievra_news_labels=("Ođđasat", "Čájet boarráset veršuvnnaid"),
        gievra_news=[
            ("0.7.9.5", "divvun: lávkkit ođasmuvvet dalán go lasihat vázzima Health Connectas"),
            ("0.7.9.4", "pulsaboahkána dieđuid sáhttá máhcahit vaikke daid lea rievdadan, ja divvumat"),
            ("0.7.9.3", "vahátrávvagiid ja kárttaid divvumat"),
            ("0.7.9.2", "hárjehusaid namat, hárjehusaid rávvagat ja vahátrávvagat davvisámegillii"),
            ("0.7.9.1", "sámegiel teavsttaid divvumat"),
            ("0.7.9", "Lihkadanbáikkit-kárta (álšasálet, šiljut, vuojadanbáikkit, lávut) ja Suoma čuoiganláhtut ja johtolagat"),
            ("0.7.8", "vahku noađi deahkkekárta, álšasálet ja olgohárjehallanbáikkit kárttas"),
            ("0.7.7.3", "čielgasut dieđáhus billašuvvan fiilla birra"),
            ("0.7.7.2", "dorvvolašvuođadivvumat"),
            ("0.7.7.1", "divvumat sállahárjehallamii"),
            ("0.7.7", "Boahtte hárjehallan -kortta Álgge álggaha beaivvi dalán"),
            ("0.7.6.3", "áiggi rievdadeapmi ii šat sirdde mátkkis dahkkon hárjehallama álgoáiggi"),
            ("0.7.6.2", "mátkkis dahkkon hárjehallama álgoáigi lea riekta go diibmu rievdá"),
            ("0.7.6.1", "boddu oidno buorebut kaleandaris"),
            ("0.7.6", "hárjehallan muitá áigeavádaga mátkkis"),
            ("0.7.5.9", "Health Connect-boallu lea fas rivttes sajis"),
            ("0.7.5.8", "statistihka kaleandar ođasmuvvá dakkaviđe"),
            ("0.7.5.7", "maŋimuš 30 beaivvi statistihkas"),
            ("0.7.5.6", "boddoivnnit kaleandara čilgehusas"),
            ("0.7.5.5", "boddobeaivvit oidnojit buorebut kaleandaris"),
            ("0.7.5.4", "notáhtat čoahkkáigeasus"),
            ("0.7.5.3", "notáhtat njuolga vurkejuvvon hárjehallamii"),
            ("0.7.5.2", "divvumat ráiddu merkemii ja ijaárvvuide"),
            ("0.7.5", "čielgasut ráiddu merken ja deaddoevttohusa válljen (evttohus, buoremus 6 vahkus dahje ii geavahusas)"),
            ("0.7.4.1", "rekordakorttat (buoremus lokten ja árvvoštallon eanemus deaddu dál)"),
            ("0.7.4", "oađđindásit go deaddilat oađđima, ja statistihkkii Oađđin ja vuoiŋŋasteapmi"),
            ("0.6.9", "válljejuvvon Vuoiŋŋasteapmi- ja Oađđin-kortat (ijapulsa, HRV, vuoigŋan, oksygena, temperatuvra, oađđin ja noađđi buohtastahttojuvvon iežat dábálaš dássái ruoná, fiskes dahje rukses ivnniin), ovdáneapmi statistihkas, viehkanleavttu ulbmilat, hex bar ja hárjehusa mielde stággu"),
            ("0.6.8", "ođđa hápmi vuolleholggain, hárjehallan joatkašuvvá duogážis, kaloriijat gierdun (aktiivvalaš ja oppalaš; vázzin leavttus), roasmmohuvvan geahpida ja lonuha hárjehusaid; maiddái dát dahje dat -hárjehusat, juogadeapmi govvan, prográmmavuođut (<code>.gmd</code>) ja viežžan FitNotes-prográmmas"),
        ],
        gievra_langs="geavahanlávdi suomagillii, eŋgelasgillii ja geahččaleapmin davvisámegillii (dárkkistuvvon dušše giellaprográmmaiguin); "
        "hárjehusaid namat suomagillii, eŋgelasgillii, goappašagain dahje sámegillii.",
        gievra_links=["Ruoktosiidu", "Geahččal neahttalohkkis", "Viečča Androidii", "Gáldokoda", "🗺️ Viečča kárttaid fierpmehis geavahussii"],
        satni_what="Davvisámegiel sátnegirji suomagillii ja dárogillii, sojahanreaidu · Linux, Windows, Android ja neahttalohkki",
        satni_status="Almmuhuvvon · Google Play ja GitHub · 1.6.6",
        satni_desc="Veršuvdna 1.6.6 almmuhuvvui 28.12.2026. Neahttaveršuvdna doaibmá neahttalohkkis: satni.somby.fi.",
        satni_feats=[
            "sullii 80 000 davvisámegiel sáni, main sullii 74 000 sánis leat ollislaš sojahantabeallat",
            "ohcan sojahuvvon hámiin (<i>dagan</i> → <i>dahkat</i>) dahje suomagillii ja dárogillii",
            "ceahkkemolsašupmi ivnniiguin, hupman hállansyntesain, historjá ja favorihtat",
            "sátnelisttut fáttáid mielde jienaiguin (Biret, Máhtte ja Sunná), guldalanhárjehus ja spealut",
            "geavahanbagadus prográmmas",
            "Androidas geahččaleaddji govvaohcan",
            "doaibmá neahta haga; gielladieđut GiellaLT:s, Divvunis ja Giellateknos",
        ],
        satni_langs="sátnegirji davvisámegielas suomagillii ja dárogillii ja nuppe guvlui; geavahanlávdi "
        "suomagillii, dárogillii ja eŋgelasgillii; muhtin sániide jorgalusat maiddái eŋgelasgillii, anárašgillii, "
        "julevsámegillii ja máttasámegillii; geahččaleapmin nuortalašgiel sánit.",
        satni_links=["Ruoktosiidu ja neahttaveršuvdna", "Google Play", "Veršuvnnat (GitHub)", "Gáldokoda"],
        mat_what="Davvisámegiel sátnespeallu mánáide · neahttalohkkis",
        mat_status="Teknologiijaovdačájeheapmi",
        mat_desc="Speallanolmmoš (Máhtte dahje Biret) vázzá báikkis báikái, speallu dadjá sámegiel sáni, ja "
        "speallanolmmoš ohcá dan, maid sátni mearkkaša. Vuoittáhallat ii sáhte.",
        mat_feats=[
            "ruoktu, vuovdi, gávpi, ruovdegávpi, girjerádju, skuvlaluokka, biilabáiki ja lávvu",
            "go guoská juoidá, oainnát sáni sámegillii ja suomagillii, nu ahte ovdamáhttu ii dárbbašuvvo",
            "logut sátnin ja nummirin, gávppis oastinlistu ja máksin",
        ],
        mat_langs="davvisámegiel sánit suomagiel jorgalusaiguin; geavahanlávdi suomagillii.",
        mat_links=["Speala neahttalohkkis", "Gáldokoda"],
        free_h="Nuvttá ja rabas",
        free=[
            ("Nuvttá", "Buot prográmmat leat ja bissot nuvttá. Eai reklámat, eai diŋgojumit, ii sisačáliheapmi."),
            ("Rabas gáldokoda", "Gáldokoda lea GitHubas GNU GPL v3.0 -liseanssain: sáhtát geavahit, dutkat, "
             "rievdadit ja juogadit dan."),
            ("Du dieđut bissot dus", "Prográmmat doibmet neahta haga, eaige sádde du dieđuid gosage. Spiehkastagat "
             "leat válljejuvvon doaimmat, nugo Sátni FST hupman (Divvuna hállansyntesa) ja geahččaleaddji govvaohcan."),
        ],
        fb_h="Máhcahat lea álo buresboahtin",
        fb_intro="Meattáhusat, jurdagat, jorgalusaid divvumat ja buot eará veahkehit prográmmaid ovddos:",
        fb_gievra="Gievra: {mail} dahje prográmmas Lasit → <i>Dieđit váttisvuođas</i>",
        fb_satni="Sátni FST ja Sátnemátki: {mail}",
        fb_github="GitHubas: {link} (juohke prográmma meattáhusdieđáhusat ja evttohusat)",
        coffee="Jus prográmmat leat dutnje ávkkálaččat, sáhtát {link} ☕",
        coffee_link="fállat káffe",
        mt_note="Sámegiel jorgalus lea mašiidnajorgalus, mii lea dárkkistuvvon sámegiel čállindárkkisteaddjiin. "
        "Divvumat leat buresboahtin: {mail}",
        footer="Sombyduodji · Juha Somby",
        icon_alt=["Gievra logo: kettlebell", "Sátni FST logo: sámi leavgga ivnnat goaikkanasas",
                  "Sátnemátki: ruoktu, gos lea bearaš ja Biret"],
    ),
    # ---------------------------------------------------------------- English
    "en": dict(
        title="Sombyduodji – apps",
        desc="Free, open-source apps: Gievra (training log), Sátni FST (North Sámi dictionary) and Sátnemátki "
        "(word game for children). No ads, no accounts.",
        tagline="Small apps for the Sámi language and everyday life.",
        lead="I make free and open apps: a North Sámi dictionary, a word game for children and a training log. "
        "They are all free, with no ads, accounts or tracking.",
        chips=["Free", "Open source (GPL-3.0)", "No ads", "No account", "Works offline"],
        note="🛠️ The apps are under development: features, look and file formats may still change. "
        "Feedback helps decide what to focus on.",
        apps="Apps",
        partner=("Sátnemátki is looking for a partner",
                 "Are you a teacher, language nest worker, parent or Sámi speaker? Help steer the game in the right direction.",
                 "Get in touch"),
        langs_label="Languages",
        gievra_what="Training log for the gym and fitness · Android and browser",
        gievra_status="Just released · updated often",
        gievra_desc="<i>Gievra</i> is North Sámi for <i>strong</i>. Workouts are saved as plain Markdown files "
        "in a folder you choose: <i>your training, your files</i>.",
        gievra_feats=[
            "log a set with one tap, with warm-up sets and weight suggestions filled in",
            "ready-made programs: powerlifting, muscle growth, fat loss, general fitness, kettlebell and bodyweight",
            "optional GPS for running, walking and cycling; the route on a map and as a .gpx file, snapped to paths; climb, elevation profile and pace per kilometre (all map countries); offline maps for Finland, the Nordic countries, the UK and Spain",
            "heart rate, calories and steps from your watch via Health Connect (Android, read only), also a completed workout or gym session; daily steps without duplicates on the home screen, in the calendar and in statistics, walking pad steps included",
            "Bluetooth heart rate strap (Polar H10 etc.): heart rate during workouts and rest, a heart rate curve, zones and calories; your watch's heart rate curve via Health Connect too",
            "rest timer, statistics (week to year), records and exercise guides with animations; body weight tracking",
            "a separate progress view for running: pace, distance, easy-run progress and records",
        ],
        # Uusin ensin. Sivulla näkyy kaksi ensimmäistä, loput avattavassa listassa.
        gievra_news_labels=("What's new", "Show older versions"),
        gievra_news=[
            ("0.7.9.5", "fix: steps from a walk added from Health Connect show on the home page right away"),
            ("0.7.9.4", "heart rate strap data can be restored after you change it, and fixes"),
            ("0.7.9.3", "advice on when to see a doctor in every language, location kept out of Android's backup, and fixes"),
            ("0.7.9.2", "exercise names, exercise tips and injury guidance in North Sámi"),
            ("0.7.9.1", "corrections to the Sámi texts"),
            ("0.7.9", "a map of places to exercise (gyms, courts, swimming places, lean-tos) plus ski trails and routes in Finland, there even without a downloaded map"),
            ("0.7.8", "a muscle map of the weekly volume, gyms and outdoor gyms on the route map"),
            ("0.7.7.3", "a clear message for damaged FitNotes files"),
            ("0.7.7.2", "safer FitNotes import"),
            ("0.7.7.1", "a gym workout running past midnight shows as Continue in the gym panel"),
            ("0.7.7", "Start on the Next workout card starts the day directly, the gym panel's START NEW no longer mixes into an unfinished workout"),
            ("0.7.6.3", "editing the duration no longer moves the start of a workout done while travelling"),
            ("0.7.6.2", "start times of workouts done while travelling stay right on clock-change nights"),
            ("0.7.6.1", "bigger break icon in the calendar"),
            ("0.7.6", "workouts remember their time zone when you travel, overlapping breaks ask first"),
            ("0.7.5.9", "the Health Connect button is back in its place"),
            ("0.7.5.8", "the Stats calendar updates right away"),
            ("0.7.5.7", "the last 30 days in Stats"),
            ("0.7.5.6", "break colours in the calendar legend"),
            ("0.7.5.5", "break days stand out in the calendar"),
            ("0.7.5.4", "notes in the summary"),
            ("0.7.5.3", "notes right away in a saved workout"),
            ("0.7.5.2", "fixes to set logging and night values"),
            ("0.7.5", "clearer set logging and a choice of weight suggestion (suggestion, best of 6 weeks or off)"),
            ("0.7.4.1", "record cards (best lift and estimated max now)"),
            ("0.7.4", "sleep stages when you tap your sleep, and Sleep and recovery in Stats"),
            ("0.6.9", "optional Recovery and Sleep cards (night heart rate, HRV, breathing, oxygen, temperature, sleep and training load against your own usual level, in green, yellow or red), progress in statistics, running pace goals, hex bar and a bar per exercise"),
            ("0.6.8", "a fresh look with a bottom bar, workouts continue in the background mid-walk, calories as a ring (active and total; walking from speed), injury mode lightens and substitutes exercises; also this-or-that exercises, sharing as an image, program templates (<code>.gmd</code>) and import from FitNotes"),
        ],
        gievra_langs="user interface in Finnish, English and, experimentally, North Sámi (checked only with language tools); exercise "
        "names in Finnish, English, both or Sámi.",
        gievra_links=["Home page", "Try in your browser", "Download for Android", "Source code", "🗺️ Download offline maps"],
        satni_what="North Sámi–Finnish–Norwegian dictionary and inflection tool · Linux, Windows, Android and browser",
        satni_status="Released · Google Play and GitHub · 1.6.6",
        satni_desc="Version 1.6.6 was released on 28 December 2026 on Google Play and GitHub. The web version runs in "
        "your browser with nothing to install, at satni.somby.fi.",
        satni_feats=[
            "about 80,000 North Sámi words, about 74,000 of them with full inflection tables",
            "search with an inflected form (<i>dagan</i> → <i>dahkat</i>) or in Finnish and Norwegian",
            "consonant gradation in colour, pronunciation with speech synthesis, history and favourites",
            "word lists by topic with audio (Biret, Máhtte and Sunná), listening practice and games (memory, a daily puzzle)",
            "your own word lists, shareable practice and games, and a backup file",
            "a user guide in the app; Lause translates sentences between North Sámi and Finnish, Norwegian or English",
            "experimental photo search on Android: tap a Sámi word in the picture",
            "works offline; language data from GiellaLT, Divvun and Giellatekno",
        ],
        satni_langs="dictionary from North Sámi to Finnish and Norwegian and the other way round; user interface "
        "in Finnish, Norwegian and English; for some words also translations into English, Inari, Lule and Southern "
        "Sámi; experimentally Skolt Sámi words.",
        satni_links=["Home page and web version", "Google Play", "Downloads (GitHub)", "Source code"],
        mat_what="North Sámi word game for children · in your browser",
        mat_status="Technology demo",
        mat_desc="<i>Sátnemátki</i> means <i>word journey</i>. The player walks from place to place as Máhtte or "
        "Biret, the game says a Sámi word, and the player finds the thing it means. You can't lose.",
        mat_feats=[
            "home, forest, grocery store, hardware store, library, classroom, car park and lávvu",
            "touching anything shows its word in Sámi and Finnish, so no prior knowledge is needed",
            "numbers as words and digits, a shopping list and paying in the store",
        ],
        mat_langs="North Sámi words with Finnish translations; user interface in Finnish.",
        mat_links=["Play in your browser", "Source code"],
        free_h="Free and open",
        free=[
            ("Free", "All the apps are and will stay free. No ads, no subscriptions, no sign-in."),
            ("Open source", "The source code is on GitHub under the GNU GPL v3.0: you may use, study, change and share it."),
            ("Your data stays with you", "The apps work offline and don't send your data anywhere. The exceptions "
             "are optional features, such as Sátni FST's pronunciation (Divvun's speech synthesis) and its "
             "experimental photo search."),
        ],
        fb_h="Feedback is always welcome",
        fb_intro="Bugs, ideas, translation fixes and anything else help the apps along:",
        fb_gievra="Gievra: {mail} or in the app More → <i>Report a problem</i>",
        fb_satni="Sátni FST and Sátnemátki: {mail}",
        fb_github="On GitHub: {link} (bug reports and suggestions for each app)",
        coffee="If the apps are useful to you, you can {link} ☕",
        coffee_link="buy me a coffee",
        mt_note="",
        footer="Sombyduodji · Juha Somby",
        icon_alt=["Gievra logo: a kettlebell", "Sátni FST logo: a drop in the colours of the Sámi flag",
                  "Sátnemátki: an isometric home with a family and Biret"],
    ),
}

# Liput: 27×18 px; saamen lippu omissa mittasuhteissaan (808:600), ettei ympyrä veny.
FLAGS = {
    "fi": '<svg viewBox="0 0 36 24" aria-hidden="true"><rect width="36" height="24" fill="#fff"/>'
    '<rect x="10" width="6" height="24" fill="#002f6c"/><rect y="9" width="36" height="6" fill="#002f6c"/></svg>',
    "nb": '<svg viewBox="0 0 36 24" aria-hidden="true"><rect width="36" height="24" fill="#ba0c2f"/>'
    '<rect x="9" width="7" height="24" fill="#fff"/><rect y="8.5" width="36" height="7" fill="#fff"/>'
    '<rect x="10.75" width="3.5" height="24" fill="#00205b"/><rect y="10.25" width="36" height="3.5" fill="#00205b"/></svg>',
    # Saamen lippu Wikimedia Commonsista (File:Sami_flag.svg, public domain; mitat ja värit Saamelaiskäräjiltä):
    # ympyrän keskipiste vihreän ja keltaisen raidan rajalla, punaisella puolella sininen, sinisellä punainen.
    "se": '<svg class="se" viewBox="0 0 808 600" aria-hidden="true"><path fill="#0035ad" d="M0 0h808v600H0z"/>'
    '<path fill="#ffce00" d="M0 0h370v600H0z"/><path fill="#007229" d="M0 0h314v600H0z"/>'
    '<path fill="#dc241f" d="M0 0h258v600H0z"/>'
    '<path fill="#0035ad" d="M314 108a192 192 0 0 0 0 384l16-16-16-16a160 160 0 0 1 0-320l16-16-16-16z"/>'
    '<path fill="none" stroke="#dc241f" stroke-width="32" d="M314 124a176 176 0 0 1 0 352"/></svg>',
    "en": '<svg viewBox="0 0 60 40" aria-hidden="true"><clipPath id="uk"><path d="M30,20 h30 v20 z v20 h-30 z h-30 v-20 z v-20 h30 z"/></clipPath>'
    '<rect width="60" height="40" fill="#012169"/><path d="M0,0 L60,40 M60,0 L0,40" stroke="#fff" stroke-width="8"/>'
    '<path d="M0,0 L60,40 M60,0 L0,40" clip-path="url(#uk)" stroke="#c8102e" stroke-width="5"/>'
    '<path d="M30,0 v40 M0,20 h60" stroke="#fff" stroke-width="13"/><path d="M30,0 v40 M0,20 h60" stroke="#c8102e" stroke-width="8"/></svg>',
}


def mail(a):
    return f'<a href="mailto:{a}">{a}</a>'


def link(href, text, cls):
    return f'<a class="btn {cls}" href="{href}">{text}</a>'


def news(t, key, shown=2):
    """Versiouutiset: uusimmat näkyvissä, vanhemmat <details>-listassa."""
    items = t.get(key + "_news")
    if not items:
        return ""
    title, older = t[key + "_news_labels"]
    lis = [f"          <li><b>{v}</b> {x}</li>" for v, x in items]
    out = f'\n        <div class="news">\n        <h4>{title}</h4>\n        <ul>\n' + "\n".join(lis[:shown]) + "\n        </ul>"
    if lis[shown:]:
        out += (f"\n        <details><summary>{older}</summary>\n        <ul>\n" + "\n".join(lis[shown:])
                + "\n        </ul>\n        </details>")
    return out + "\n        </div>"


def app(t, key, icon, alt, status_cls, links):
    feats = "\n".join(f"          <li>{f}</li>" for f in t[key + "_feats"])
    btns = "\n          ".join(link(h, txt, "primary" if i == 0 else "secondary")
                              for i, (h, txt) in enumerate(zip(links, t[key + "_links"])))
    names = {"gievra": "Gievra – Treenipäiväkirja", "satni": "Sátni FST", "mat": "Sátnemátki"}
    return f"""    <article class="app">
      <img class="icon" src="{icon}" alt="{html.escape(alt)}">
      <div>
        <h3>{names[key]}</h3>
        <p class="what">{t[key + '_what']}</p>
        <span class="status {status_cls}">{t[key + '_status']}</span>
        <p>{t[key + '_desc']}</p>
        <ul>
{feats}
        </ul>{news(t, key)}
        <p class="langs"><b>{t['langs_label']}:</b> {t[key + '_langs']}</p>
        <div class="links">
          {btns}
        </div>
      </div>
    </article>"""


def partner(t):
    title, text, button = t["partner"]
    href = "mailto:satni@somby.fi?subject=S%C3%A1tnem%C3%A1tki"
    return f"""  <aside class="partner">
    <img src="img/boazu.png" width="151" height="116" alt="">
    <div><h3>{title}</h3><p>{text}</p></div>
    <a class="btn" href="{href}">{button}</a>
  </aside>"""


def block(code, t):
    chips = "".join(f"<li>{c}</li>" for c in t["chips"])
    free = "\n".join(f'    <div class="card"><h3>{h}</h3><p>{p}</p></div>' for h, p in t["free"])
    mt = f'\n  <p class="mt">{t["mt_note"].format(mail=mail("satni@somby.fi"))}</p>' if t["mt_note"] else ""
    return f"""<main data-lang="{code}" lang="{dict((c, h) for c, _, h in LANGS)[code]}"{'' if code == 'fi' else ' hidden'}>
<header>
  <h1>Sombyduodji</h1>
  <p><span class="bures">Bures!</span> {t['tagline']}</p>
  <p class="lead">{t['lead']}</p>
  <ul class="chips">{chips}</ul>
  <p class="note">{t['note']}</p>{mt}
</header>

<section>
  <h2>{t['apps']}</h2>
  <div class="apps">
{app(t, 'gievra', 'img/gievra.png', t['icon_alt'][0], 'new', [
        'https://gievra.somby.fi/' + ('en/' if code == 'en' else ''),
        'https://gievra.somby.fi/app/' + ('?lang=en' if code == 'en' else ''), GIEVRA_APK,
        'https://github.com/sombyduodji/gievra',
        'https://gievra.somby.fi/' + ('en/' if code == 'en' else '') + '#maphaku'])}
{app(t, 'satni', 'img/satni-fst.svg', t['icon_alt'][1], 'new', [
        'https://satni.somby.fi/', 'https://play.google.com/store/apps/details?id=fi.somby.satnifst',
        'https://github.com/sombyduodji/satni-fst/releases/latest',
        'https://github.com/sombyduodji/satni-fst'])}
{app(t, 'mat', 'img/satnematki.png', t['icon_alt'][2], 'demo', [
        'https://sombyduodji.github.io/satnematki/', 'https://github.com/sombyduodji/satnematki'])}
  </div>
{partner(t)}
</section>

<section>
  <h2>{t['free_h']}</h2>
  <div class="grid">
{free}
  </div>
</section>

<section>
  <h2>{t['fb_h']}</h2>
  <p>{t['fb_intro']}</p>
  <ul>
    <li>{t['fb_gievra'].format(mail=mail('treeni@somby.fi'))}</li>
    <li>{t['fb_satni'].format(mail=mail('satni@somby.fi'))}</li>
    <li>{t['fb_github'].format(link='<a href="https://github.com/sombyduodji">github.com/sombyduodji</a>')}</li>
  </ul>
  <p>{t['coffee'].format(link='<a href="https://buymeacoffee.com/sombyduodji">' + t['coffee_link'] + '</a>')}</p>
</section>
</main>"""


CSS = """
:root{--bg:#f6f4ef;--surface:#fff;--text:#17191d;--muted:#5d636d;--line:#e4e1da;
  --red:#d52b1e;--green:#007229;--yellow:#ffce00;--blue:#0035ad;--dark:#262a30;--link:#b5241a}
@media (prefers-color-scheme:dark){:root{--bg:#121417;--surface:#1c1f24;--text:#eceae5;--muted:#a3a8b0;--line:#2c3037;--link:#ff7a6f}}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--text);font:16px/1.55 system-ui,-apple-system,"Segoe UI",Roboto,"Noto Sans",sans-serif}
a{color:var(--link)}
[hidden]{display:none!important}
.wrap{max-width:1040px;margin:0 auto;padding:0 16px}
.band{height:8px;background:linear-gradient(90deg,var(--red) 0 25%,var(--green) 25% 50%,var(--yellow) 50% 75%,var(--blue) 75%)}
nav.langs{display:flex;flex-wrap:wrap;gap:8px;justify-content:center;padding:16px 0 0}
nav.langs button{display:flex;align-items:center;gap:8px;font:inherit;font-size:14px;font-weight:600;color:var(--text);
  background:var(--surface);border:2px solid var(--line);border-radius:99px;padding:6px 12px 6px 8px;cursor:pointer}
nav.langs button[aria-pressed="true"]{border-color:var(--red)}
nav.langs svg.se{width:24.24px}
nav.langs svg{width:27px;height:18px;border-radius:3px;box-shadow:0 0 0 1px rgba(0,0,0,.15);flex:none}
header{padding:28px 0 18px;text-align:center}
h1{font-size:clamp(30px,6vw,46px);margin:0 0 6px;letter-spacing:-.5px}
.bures{color:#b07d00;font-weight:700}
@media (prefers-color-scheme:dark){.bures{color:var(--yellow)}}
.lead{font-size:19px;max-width:700px;margin:10px auto 0}
.chips{display:flex;flex-wrap:wrap;gap:8px;justify-content:center;margin:18px 0 0;padding:0;list-style:none}
.chips li{background:var(--surface);border:1px solid var(--line);border-radius:99px;padding:5px 12px;font-size:14px}
.note{border-left:5px solid var(--yellow);background:var(--surface);border-radius:12px;padding:14px 16px;margin:22px 0 0;text-align:left}
.mt{color:var(--muted);font-size:13px;margin:10px 0 0}
section{padding:24px 0}
h2{font-size:26px;margin:0 0 14px}
.apps{display:grid;gap:18px}
.app{background:var(--surface);border:1px solid var(--line);border-radius:18px;padding:20px;display:grid;grid-template-columns:96px 1fr;gap:18px}
@media (max-width:620px){.app{grid-template-columns:1fr}}
.app .icon{width:96px;height:96px;border-radius:22px;object-fit:cover;background:var(--dark)}
.app h3{margin:0;font-size:22px}
.app .what{margin:2px 0 8px;color:var(--muted)}
.status{display:inline-block;font-size:13px;font-weight:700;border-radius:99px;padding:3px 10px;margin:0 0 10px}
.status.new{background:rgba(0,114,41,.14);color:var(--green)}
.status.hold{background:rgba(255,206,0,.22);color:#7a5a00}
.status.demo{background:rgba(0,53,173,.12);color:var(--blue)}
@media (prefers-color-scheme:dark){.status.new{color:#5fd38a}.status.hold{color:var(--yellow)}.status.demo{color:#8fb0ff}}
.app ul{margin:6px 0 10px;padding-left:20px}
.app li{margin:3px 0}
.app .news{margin:0 0 12px}
.app h4{margin:12px 0 0;font-size:16px}
.app summary{display:inline-block;cursor:pointer;font-size:14px;font-weight:700;padding:6px 14px;border:2px solid var(--line);border-radius:99px}
.app summary::before{content:"▸ "}
.app details[open] summary::before{content:"▾ "}
.app summary::-webkit-details-marker{display:none}
.app .langs{margin:0 0 12px;font-size:15px}
.links{display:flex;flex-wrap:wrap;gap:10px}
.btn{display:inline-block;padding:10px 16px;border-radius:12px;text-decoration:none;font-weight:700;font-size:15px}
.btn.primary{background:var(--red);color:#fff}
.btn.secondary{border:2px solid var(--line);color:var(--text)}
code{background:var(--line);padding:1px 6px;border-radius:6px}
.partner{display:grid;grid-template-columns:96px 1fr auto;gap:18px;align-items:center;margin-top:18px;padding:16px 20px;border-radius:18px;background:#10271f;color:#eef4ea}
.partner img{width:96px;height:auto}
.partner h3{margin:0;font-size:19px}
.partner p{margin:4px 0 0;color:#c9dccb}
.partner .btn{background:#f7c919;color:#1c1a08;text-align:center}
@media (max-width:620px){.partner{grid-template-columns:72px 1fr}.partner img{width:72px}.partner .btn{grid-column:1/-1}}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:14px}
.card{background:var(--surface);border:1px solid var(--line);border-radius:16px;padding:18px}
.card h3{margin:0 0 6px;font-size:18px}
.card p{margin:0}
footer{padding:30px 0 40px;color:var(--muted);text-align:center;font-size:14px}
"""

JS = """
(function () {
  var meta = %s;
  var codes = Object.keys(meta);
  function pick() {
    var q = new URLSearchParams(location.search).get('lang');
    if (q && meta[q]) return q;
    try { var s = localStorage.getItem('lang'); if (s && meta[s]) return s; } catch (e) {}
    var prefs = navigator.languages || [navigator.language || 'fi'];
    for (var i = 0; i < prefs.length; i++) {
      var p = (prefs[i] || '').toLowerCase().split('-')[0];
      if (p === 'fi') return 'fi';
      if (p === 'nb' || p === 'nn' || p === 'no') return 'nb';
      if (p === 'se' || p === 'sme' || p === 'smn' || p === 'sms' || p === 'smj' || p === 'sma') return 'se';
      if (p === 'en') return 'en';
    }
    return 'fi';
  }
  function show(code, save) {
    document.querySelectorAll('main[data-lang]').forEach(function (m) { m.hidden = m.dataset.lang !== code; });
    document.querySelectorAll('nav.langs button').forEach(function (b) {
      b.setAttribute('aria-pressed', b.dataset.lang === code ? 'true' : 'false');
    });
    document.documentElement.lang = meta[code].lang;
    document.title = meta[code].title;
    var d = document.querySelector('meta[name=description]'); if (d) d.content = meta[code].desc;
    if (save) {
      try { localStorage.setItem('lang', code); } catch (e) {}
      var u = new URL(location.href); u.searchParams.set('lang', code); history.replaceState(null, '', u);
    }
  }
  document.querySelectorAll('nav.langs button').forEach(function (b) {
    b.addEventListener('click', function () { show(b.dataset.lang, true); });
  });
  show(pick(), false);
})();
"""


def main():
    import json
    meta = {c: {"lang": h, "title": T[c]["title"], "desc": T[c]["desc"]} for c, _, h in LANGS}
    nav = "\n".join(
        f'  <button type="button" data-lang="{c}" aria-pressed="{"true" if c == "fi" else "false"}" lang="{h}">'
        f'{FLAGS[c]}<span>{n}</span></button>'
        for c, n, h in LANGS
    )
    page = f"""<!DOCTYPE html>
<html lang="fi">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{T['fi']['title']}</title>
<meta name="description" content="{html.escape(T['fi']['desc'])}">
<link rel="icon" href="img/satni-fst.svg" type="image/svg+xml">
<!-- Tehty make_page.py:llä: muokkaa tekstejä siellä, älä tässä tiedostossa. -->
<style>{CSS}</style>
</head>
<body>
<div class="band"></div>
<div class="wrap">
<nav class="langs" aria-label="Kieli · Språk · Giella · Language">
{nav}
</nav>
{chr(10).join(block(c, T[c]) for c, _, _ in LANGS)}
</div>
<footer>{T['fi']['footer']} · <a href="https://github.com/sombyduodji">GitHub</a></footer>
<div class="band"></div>
<script>{JS % json.dumps(meta, ensure_ascii=False)}</script>
</body>
</html>
"""
    open("index.html", "w", encoding="utf-8").write(page)
    print("index.html:", len(page), "merkkiä")


if __name__ == "__main__":
    main()
