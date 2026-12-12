VALORA v0.9.9-methodology-alpha | Személyes próba

Windows alatt csomagold ki a teljes ZIP-et egy állandó mappába. Nyisd meg az index.html fájlt Edge vagy Chrome böngészővel, normál ablakban. Mindig ugyanarról az útvonalról, ugyanabban a böngészőprofilban használd. A fájlból futó változat helyi tárolása böngészőfüggő. Telepítéshez és offline gyorsítótárazáshoz a teljes csomagot saját HTTPS-címről kell megnyitni.

1. Válassz nyelvet és nézetet. Állítsd be az évet és a pénznemet, forint esetén HUF-ot. A pénznemváltás nem végez átváltást.
2. Ha már vannak adataid, először a régi alkalmazás Beállításaiban exportáld a mentést. Az import felülírja az aktív pénzügyi adatokat. Őrizd meg az eredeti fájlt.
3. Saját pénzügyek módban válassz hónapot. A tervezett fizetést a profilban, a ténylegesen beérkezett összeget a havi nézetben rögzítsd. A kiadásokat egyszer vidd fel.
4. Próbálj ki egy tételt. Zárd be és nyisd meg újra az alkalmazást, majd ellenőrizd az összeget. A havi egyenleg a rögzített mozgásokból készül. A még esedékes tételeket külön ellenőrizd.
5. A Beállításokban készíts rendszeresen JSON-mentést. Ellenőrizd, hogy a fájl valóban megjelent a Letöltések között. Az export személyes pénzügyi adatokat tartalmaz. Tartsd privát helyen. A böngésző adatainak törlésével a helyi példányok elveszhetnek.
6. Az Áttekintésben a Hogyan működik? gomb indítja a súgót. A gyakorlófeladat elkülönül a saját tételektől.

A tesztcsomag helyi adattárolást használ. Az appon belüli emlékeztető a megnyitáskor esedékes legutóbbi időszakokat mutatja. Bezárt appnál push küldéshez külön szolgáltatás szükséges.

--- 0.9.8 béta / új funkciók ---
A régi v0.9.7-es verzióban exportálj JSON-mentést, majd az új verziót külön
mappába csomagold ki. Az új verzió Beállításaiban importáld a mentést.
Az eredeti mappát és mentést őrizd meg. Külön fájlútvonalnál a böngésző
helyi tárolója eltérhet. A mentés érzékeny pénzügyi adatokat tartalmaz.

Áttekintés: Financial Pulse, becsült költhető havi keret, heti rutin,
pénzügyi állapot, havi/éves jelentés. A számítás részleteinél add meg a
biztonsági puffert és opcionálisan a vésztartalék megtakarítási kategóriáját.
A költhető keret nem banki egyenleg, csak rögzített havi pénzáramból becsül.
A pénzügyi állapotmutató igazolt lezárt hónapot és elegendő mutatót igényel.
Célok: Goal Impact, alternatív havi befizetés (hozam és infláció nélkül).
Kiadások / tranzakciók: CSV-import (személyes módban). Az import előtt
ellenőrizd a kiválasztott évet, pénznemet, kategóriaazonosítókat és az
előnézetet. Pontos egyezés esetén a sor kimarad. A jelentés új ablakban
nyílik meg, a böngésző Nyomtatás / Mentés PDF-ként funkciójával menthető.

Cloudflare: a csomag HTTPS statikus oldalra feltölthető; a gyökérben legyen
az index.html, sw.js, manifest és ikonok. Ez nem hoz létre felhőszinkront,
bejelentkezést, hozzáférés-kezelést vagy kiszolgálóoldali push szolgáltatást.
Ne használj éles ügyféladatokat a felhőfunkciók elkészülte és auditja előtt.

Ellenőrzés: JavaScript-szintaxis és 7 izolált Node.js számítási/adatkezelési
ellenőrzés sikeres. A böngészőtesztet a környezet szabálya blokkolta.
Részletes korlátok: CHANGELOG.txt és TEST-RESULTS.txt.

v0.9.9-alpha: see RELEASE_SCOPE.md and TEST-RESULTS.txt. The original v0.9.8 backup should be retained. Run Node tests with node tests/run.cjs. This is a separate test build, not a commercial release.

v0.9.9-impact-alpha: open Monthly or Overview > Reflection > Monthly. Select an open month to lock its Impact reference (optional); select a past month and confirm actuals to close. In Give the rest a purpose, enter actual free cash and destination amounts, preview the effect, then confirm only real allocations. Review and close the month again to see confirmed Impact. Quarterly/Annual show signed cumulative variance and verified allocations. See RELEASE_SCOPE.md.

v0.9.9-pockets-alpha: complete Settings, select the current personal month, record received income and make a monthly plan. Open Money System on Overview or Monthly, expand pocket details and compare against actual bank balances before any manual transfer. Use the existing savings and wish confirmation workflows only once. The figures are not a live bank balance. No automatic transfers. See RELEASE_SCOPE.md.

Investment Foundations: Signature nézet → Savings overview (Megtakarítási áttekintés) → VALORA Investment Foundations. A hét lecke opcionális, a helyes válasz után külön gombbal zárható le. A tanulási haladás ezen az eszközön marad; a pénzügyi JSON-mentés nem tartalmazza. A példák ismeretterjesztők, nem befektetési tanácsok.
