# VALORA V7 • elkülönített kiadásjelölt • 2026-12-17

Kizárólag kitalált adatokhoz. Az alap 8f68d8d1e0d3581a51339b4c56dfdf429c1292cb. A Banki zsebek V7 csomag SHA-256 lenyomata 5d832b4d6da5e3afbd55d30ff0a48944174f6c23546d989f12a469c47732ab97.
A kliens SHA-256 lenyomata f3f06d543a27ad7e95d28461ab40ce865c7b88d1c5b7095a47c71ee44a8e8d1d.

A tesztkörnyezet a valora-v7-rc17 Worker és a valora-v7-rc17-db. A futó vásárlói Worker moduljait változtatás nélkül használja külön DB és AUTH_LIMIT kötéssel. A helyi minta CSP-jét, saját tárhelyburkolóját és fióktiltását kihagytuk. Az engedélyezett távoli cím csak a jelölté. A zsebjelölés a már titkosított terv része. A Felhő panel a Beállítások fejlécénél is elérhető. Az évterv másolása most a validált növekedési aránnyal számol. A korábban készült terveket nem javítja visszamenőleg.

## Ismétlés
A teszteket üres helyi munkamappából futtasd, a privát backend szervermoduljaival és a hozzájuk tartozó tests/local.mjs memóriabeli SQLite kiszolgálóval. A tesztág index.html fájlját helyezd a server/app.html helyére ebben az ideiglenes másolatban. A tesztkönyvtár három Python fájlja kerüljön a tests könyvtárba. Szükséges a node:sqlite, a Python Playwright és a CHROMIUM változóban beállított Chromium. A tesztek csak szintetikus fiókhoz használhatók.

1. node tests/local.mjs serve
2. Másik terminálban python tests/pockets.py, majd python tests/cloud.py. Minden ismétlésre indíts új memóriabeli szervert.
3. Távoli teszthez python tests/cloud.py remote. Egy friss tesztaktiválót vár szabványos bemenetről. Csak a kód SHA-256 lenyomata kerülhet a jelölt adatbázisába. A teszt törli a saját fiókját. Soha ne naplózd a bemenetet.

A pockets próba alkalmazásfüggvényekkel készíti elő a decemberi mintát. Az évválasztás és a részfoglalás a felületen történik, az exportot a gomb eseménye indítja. A cloud próba a két izolált Chromium profilból curl közvetítéssel éri el az API-t, ellenőrzi a HTML bájtegyezését és külön zsebjelöléssel vizsgálja a konfliktust. A service worker offline újratöltését a helyi pockets próba ellenőrzi. Ez nem fizikai készülékteszt.

## Visszaállítás
A jelölt leállításához kizárólag a valora-v7-rc17 workers.dev hozzáférését kapcsold ki. A legelső izolált verzió da80030b-2f56-4333-9c7e-a9a39d959475 visszatehető a Worker Deployments nézetében, de azon a Felhő panel csak az induló nézetben biztosított. A visszaállítás nem változtatja a D1 adatait. A vásárlói, Demo és Studio erőforrásokat ne kösd a jelölthöz.
