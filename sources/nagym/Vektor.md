# Vektorszámítás — vázlatok (Nagy Márton, 2020): részletes tartalmi összefoglaló

**Forrás:** `Vektor.pdf`, 246 PDF-oldal, LaTeX-jegyzet, magyar nyelvű.

## Hogyan olvasd az oldalszámokat

- A jegyzetben **nyomtatott** oldalszámok vannak (az 1. fejezet az 1. oldalon kezdődik). A PDF-nézegetőben az oldalszám ennél **4-gyel nagyobb**, mert a címoldal, a fülszöveg és a tartalomjegyzék (2 oldal) előtte van. Mindkettőt megadom: *nyomtatott oldal (PDF: oldal)*.
- A szakaszok gyakran oldal közepén kezdődnek, ezért egy szakasz utolsó oldala megegyezhet a következő szakasz első oldalával.
- A belső témák oldalhatárai a szövegből kinyert kulcsszavak alapján készültek, ezért ±1 oldal eltérés lehet.

## Előzékek

| Rész | Hol van |
|---|---|
| Címoldal | PDF: 1. |
| Fülszöveg (hogyan készült a jegyzet, olvasási tanácsok, binomiális tétel emlékeztető, lábjegyzetek, felhasználási feltételek) | PDF: 2. |
| Tartalomjegyzék | PDF: 3–4. |
| Záró megjegyzések (köszönet, mi hiányzik: nem ortogonális bázisok, tenzorszorzat) | nyomtatott 242. (PDF: 246.), a legvégén |

## Gyors áttekintés fejezetenként

| # | Fejezet | Nyomtatott oldal | PDF-oldal | Oldalszám |
|---|---|---|---|---|
| 1 | Bevezetés | 1–3 | 5–7 | 3 |
| 2 | Komplex számok | 4–21 | 8–25 | 18 |
| 3 | Az euklideszi tér vektorai, a vektortér fogalma | 22–36 | 26–40 | 15 |
| 4 | Vektorok reprezentációja (ortogonális bázisban) | 37–45 | 41–49 | 9 |
| 5 | Lineáris leképezések | 46–71 | 50–75 | 26 |
| 6 | Lineáris egyenletrendszerek | 72–85 | 76–89 | 14 |
| 7 | Sajátértékek, sajátvektorok (+közjátékok) | 86–110 | 90–114 | 25 |
| 8 | Vektoranalízis-bevezető („ismétlés”) | 111–134 | 115–138 | 24 |
| 9 | Skalár- és vektorfüggvények integráljai | 135–153 | 139–157 | 19 |
| 10 | Skalár- és vektorfüggvények deriváltjai | 154–179 | 158–183 | 26 |
| 11 | Kiegészítések, többváltozós függvények | 180–202 | 184–206 | 23 |
| 12 | Mező-integrálok és deriváltak további kapcsolatai | 203–220 | 207–224 | 18 |
| 13 | Ortogonális görbevonalú koordinátarendszerek (tavaszi félév) | 221–242 | 225–246 | 22 |

**Félév szerinti bontás:** a jegyzet jelzése szerint a 11.6, 11.7 szakasz és a teljes 13. fejezet a tavaszi félév (*Matematikai módszerek a fizikában*) anyaga, a többi az őszi Vektorszámítás tárgyé.

**Nagyobb egységek:** komplex számok és lineáris algebra az 1–7. fejezet (1–110. oldal), vektoranalízis a 8–13. fejezet (111–242. oldal).

---

## Részletes leírás

### 1. Bevezetés — 1–3. oldal (PDF: 5–7.)

_A tárgy céljának és a jelölési konvencióknak az áttekintése; a tárgy a középiskolai matematikai rutinra épít._

**1.1. A tantárgy célja** — 1. oldal (PDF: 5.)

- **1. o.** (PDF 5.): Fizikus szemlélet: a fogalmak bevezetése alkalmazásokkal, nem axiomatikus felépítéssel.
- **1. o.** (PDF 5.): A tárgy három pillére: lineáris algebra, koordinátageometria (egyenesek, síkok, kúpszeletek, felületek) és vektoranalízis (vektormezők).
- **1. o.** (PDF 5.): Hol lesz mindez fontos: elektromosságtan, folyadékok/gázok, kvantummechanika, relativitáselmélet.

**1.2. Nyelvi és jelölési tudnivalók** — 2–3. oldal (PDF: 6–7.)

- **2. o.** (PDF 6.): Angol nyelv fontossága, latin eredetű szakszavak, a logikai „és”/„vagy”/tagadás buktatói.
- **2. o.** (PDF 6.): A görög ábécé teljes táblázata, kiejtéssel, gyakoriság szerinti színkóddal.
- **2. o.** (PDF 6.): Halmazelméleti jelölések (∈, ∅, ∪, ∩, \).
- **3. o.** (PDF 7.): Az = (állító) és ≡ / := (definiáló) egyenlőségjel különbsége.
- **3. o.** (PDF 7.): Betűhasználati szokások, indexek, szummajel (Σ) és futóindex.

### 2. Komplex számok — 4–21. oldal (PDF: 8–25.)

_A számfogalom bővítése a valósoktól a komplex számokig, majd a komplex függvények (exp, log, hatvány, gyök) és az Euler-formula._

**2.1. Természetes, egész, racionális, valós számok** — 4–7. oldal (PDF: 8–11.)

- **4–5. o.** (PDF 8–9.): A számkörök bővítése lépésről lépésre (N → Z → Q), algebrai számok, hatványozás, gyökvonás, logaritmus mint inverz műveletek.
- **6–7. o.** (PDF 10–11.): A valós számok jellemzése: összeadás (A1–A4), szorzás (M1–M4), disztributivitás, rendezési axiómák (O1…), teljesség/folytonosság.

**2.2. Komplex számok, egyszerű műveleteik** — 8–11. oldal (PDF: 12–15.)

- **8–9. o.** (PDF 12–13.): Az i bevezetése, komplex számsík, valós és képzetes rész, abszolútérték, konjugált, argumentum (fázis) és annak többértelműsége.
- **10–11. o.** (PDF 14–15.): Trigonometrikus alak; összeadás, kivonás, szorzás, reciprok és hányados; a valós számok axiómái (A1–M4) komplexre is igazak, rendezés viszont nincs.

**2.3. Elemi függvények** — 11–14. oldal (PDF: 15–18.)

- **12. o.** (PDF 16.): Szögfüggvények, addíciós tételek, Pitagoraszi összefüggés.
- **12–13. o.** (PDF 16–17.): Exponenciális függvény, természetes logaritmus.
- **14. o.** (PDF 18.): Hiperbolikus függvények (sh, ch, th).

**2.4. Komplex exponenciális, Euler-formula** — 14–17. oldal (PDF: 18–21.)

- **14–15. o.** (PDF 18–19.): Az exponenciális kiterjesztése komplex számokra, Euler-formula, exponenciális alak, szorzás argumentum-összeadással.
- **16. o.** (PDF 20.): Sin/cos kifejezése e^{iφ}-vel, azonosságok (páros/páratlan, addíciós, periódus, kétszeres szög).
- **17. o.** (PDF 21.): Moivre-képlet, konjugálás függvényekkel.

**2.5. Komplex számok egyéb függvényei, tudnivalói** — 18–21. oldal (PDF: 22–25.)

- **18–19. o.** (PDF 22–23.): Komplex logaritmus (nem folytonos mindenhol), komplex hatványozás, hatványsoros definíciók.
- **19–20. o.** (PDF 23–24.): n-edik egységgyökök, szabályos n-szög az egységkörön.
- **21. o.** (PDF 25.): Az algebra alaptétele, kitekintés a komplex függvénytanra.

### 3. Az euklideszi tér vektorai, a vektortér fogalma — 22–36. oldal (PDF: 26–40.)

_Vektorok fizikai szemléletből, majd a vektortér absztrakt fogalma, bázis, dimenzió és a három alapvető szorzás._

**3.1. Vektorok a fizikában, alapvető vektorműveletek** — 22–23. oldal (PDF: 26–27.)

- **22. o.** (PDF 26.): Skalár- és vektormennyiségek, poláris és axiális vektorok, összeadás (paralelogramma-szabály), számmal szorzás.
- **23. o.** (PDF 27.): Nullvektor, ellentett, a műveletek tulajdonságai; átvezetés a vektortér fogalmához.

**3.2. A vektortér (lineáris tér) matematikai fogalma** — 24–26. oldal (PDF: 28–30.)

- **24. o.** (PDF 28.): A vektortér axiómái (A1–A4, M, AM, MM', MA').
- **25–26. o.** (PDF 29–30.): Példák (szám-n-esek, függvények), egyszerű következmények (nullvektor és ellentett egyértelmű, kivonás), egy-, két-, háromdimenziós eset.

**3.3. Alterek, lineáris kombinációk, bázisok, dimenzió** — 26–29. oldal (PDF: 30–33.)

- **26. o.** (PDF 30.): Lineáris altér (egyenesek, síkok), alterek metszete.
- **27. o.** (PDF 31.): Lineáris burok, lineáris kombináció, lineáris függetlenség és összefüggőség.
- **28–29. o.** (PDF 32–33.): Bázis és a koordináták egyértelműsége, dimenzió, kiegészítő alterek, végtelen dimenziós terek.

**3.4. Euklideszi vektorok skaláris szorzata** — 30–32. oldal (PDF: 34–36.)

- **30. o.** (PDF 34.): Hossz, szög, merőlegesség, merőleges vetület; a skalárszorzat definíciója.
- **31–32. o.** (PDF 35–36.): Tulajdonságai: kommutatív, disztributív; ortogonalitás; a disztributivitás szemléletes „bizonyítása”.

**3.5. Euklideszi vektorok vektoriális szorzása** — 33–35. oldal (PDF: 37–39.)

- **33. o.** (PDF 37.): Definíció, jobbsodrású rendszer (jobb kéz szabály), parallelogramma területe, párhuzamosság.
- **34. o.** (PDF 38.): Tulajdonságok (nem kommutatív, nem asszociatív, számmal szorzással felcserélhető), területvektor, síkidom területe.

**3.6. További műveletek, vegyesszorzat** — 35–36. oldal (PDF: 39–40.)

- **35. o.** (PDF 39.): Vegyesszorzat, geometriai jelentése: paralelepipedon előjeles térfogata.
- **36. o.** (PDF 40.): Permutációk, transzpozíció, szignatúra; a vegyesszorzat segítségével a vektorszorzás disztributivitásának belátása.

### 4. Vektorok reprezentációja (ortogonális bázisban) — 37–45. oldal (PDF: 41–49.)

_Áttérés vektorokról számhármasokra: a műveletek komponensekben, indexes írásmóddal._

**4.1. Ortogonális bázis** — 37–38. oldal (PDF: 41–42.)

- **37–38. o.** (PDF 41–42.): Derékszögű, jobbsodrású bázis, vektor ↔ számhármas megfeleltetés, a vektor és a számoszlop nem ugyanaz.

**4.2. Kronecker-delta, Lévi-Civita-szimbólum, indexes írásmód** — 39–40. oldal (PDF: 43–44.)

- **39. o.** (PDF 43.): A δ és ε szimbólumok definíciója.
- **40. o.** (PDF 44.): Szabad index és összegzőindex, az indexes írásmód szabályai.

**4.3. Vektorműveletek reprezentációja** — 40–43. oldal (PDF: 44–47.)

- **40–43. o.** (PDF 44–47.): Összeadás, számmal szorzás, skalárszorzat (a·b = Σ a_k b_k) és vektorszorzat komponensekben, hibalehetőségek (azonos index kétszeri használata).

**4.4. További műveletek, kétszeres vektorszorzás, vegyesszorzat** — 43–45. oldal (PDF: 47–49.)

- **43–44. o.** (PDF 47–48.): Szimmetria/antiszimmetria, az ε–δ azonosság (4.10), kétszeres vektorszorzat felbontása.
- **45. o.** (PDF 49.): A vegyesszorzat mint mátrix determinánsa.

### 5. Lineáris leképezések — 46–71. oldal (PDF: 50–75.)

_Operátorok, mátrixok és determinánsok; a fejezet legterjedelmesebb része a determinánsokról szól._

**5.1. Lineáris leképezések, operátorok** — 46–49. oldal (PDF: 50–53.)

- **46–47. o.** (PDF 50–51.): Definíció, jelölések, összeg és számszoros leképezése.
- **48–49. o.** (PDF 52–53.): Nulla-leképezés, kompozíció („szorzás”), nem kommutatív, egységoperátor, inverz.

**5.2. Vetítések, forgatások, tükrözések** — 49–52. oldal (PDF: 53–56.)

- **49. o.** (PDF 53.): Diadikus szorzat.
- **50. o.** (PDF 54.): Vetítések (egyenesre, síkra) és tulajdonságaik.
- **51. o.** (PDF 55.): Tükrözések, forgatások, involutív leképezések.

**5.3. Lineáris operátorok reprezentációja, mátrixok, mátrixműveletek** — 52–55. oldal (PDF: 56–59.)

- **52–53. o.** (PDF 56–57.): Az operátor mátrixa adott ortogonális bázisban (sor- és oszlopindex).
- **54–55. o.** (PDF 58–59.): Mátrix–vektor szorzás, mátrixszorzás, az operátorszorzás és a mátrixszorzás megfelelése.

**5.4. Fontos típusú mátrixok ill. operátorok és jellemzőik** — 55–61. oldal (PDF: 59–65.)

- **55–56. o.** (PDF 59–60.): Egységmátrix, főátló, diagonális, transzponált, szimmetrikus és antiszimmetrikus mátrixok.
- **57. o.** (PDF 61.): Nyom (trace), ciklikusság; determináns első bevezetése, mint térfogattorzítási tényező.
- **58–60. o.** (PDF 62–64.): Determinánsok szorzástétele, nem négyzetes (M×N) mátrixok, három vektortér közötti leképezések.
- **60–61. o.** (PDF 64–65.): Számok és vektorok azonosítása, a diadikus szorzat mátrixa.

**5.5. Determinánsok tulajdonságai** — 61–71. oldal (PDF: 65–75.)

- **61–62. o.** (PDF 65–66.): Determináns 2 és 3 dimenzióban Lévi-Civita-szimbólummal.
- **63–64. o.** (PDF 67–68.): N dimenziós térfogattorzítás, a permutációs képlet (N! tag).
- **65–67. o.** (PDF 69–71.): Tulajdonságok: transzponálás, sor/oszlopcsere, többszörösök hozzáadása, lineáris összefüggés → det = 0.
- **67–68. o.** (PDF 71–72.): Háromszögalakra hozás, 5×5-ös gyakorló példa.
- **69–70. o.** (PDF 73–74.): Előjeles aldetermináns, kifejtési tétel.
- **71. o.** (PDF 75.): A determináns permutációs képletének alternatív alakja, kitekintés a Kramer-szabályra.

### 6. Lineáris egyenletrendszerek — 72–85. oldal (PDF: 76–89.)

_Egyenletrendszerek megoldhatósága, Gauss-elimináció és mátrixinverz._

**6.1. Lineáris leképezések tulajdonságai: magtér, képtér** — 72–73. oldal (PDF: 76–77.)

- **72–73. o.** (PDF 76–77.): Injektív, szürjektív, bijektív; magtér (kernel), képtér, kiegészítő alterek.

**6.2. Lineáris egyenletrendszerek, lehetséges kimenetelek** — 74–77. oldal (PDF: 78–81.)

- **74–75. o.** (PDF 78–79.): A rang, homogén és inhomogén rendszerek.
- **76–77. o.** (PDF 80–81.): Megoldások száma (nincs, egy, végtelen sok), kapcsolat a magtérrel.

**6.3. A Gauss-elimináció módszere** — 78–82. oldal (PDF: 82–86.)

- **78–81. o.** (PDF 82–85.): Az algoritmus, példák mindhárom kimenetelre: egyértelmű, nincs megoldás, végtelen sok.

**6.4. Mátrixok inverze** — 82–85. oldal (PDF: 86–89.)

- **82–83. o.** (PDF 86–87.): Az inverz kiszámítása Gauss-eliminációval (számpélda).
- **84–85. o.** (PDF 88–89.): Kramer-szabály, az inverz képlete előjeles aldeterminánsokkal és igazolása.

### 7. Sajátértékek, sajátvektorok (+közjátékok) — 86–110. oldal (PDF: 90–114.)

_A fejezet a fizikában legtöbbet használt mátrixfogalmakat tárgyalja, mellette kúpszeletekkel és komplex terekkel._

**7.1. Közjáték: komplex vektorterek, skalárszorzat, transzponálás** — 86–89. oldal (PDF: 90–93.)

- **86–87. o.** (PDF 90–91.): Komplex vektorterek, komplex skalárszorzat definíciója.
- **88–89. o.** (PDF 92–93.): Konjugált linearitás, adjungált (transzponált + komplex konjugált).

**7.2. Sajátvektorok, sajátértékek** — 90–94. oldal (PDF: 94–98.)

- **90–91. o.** (PDF 94–95.): Definíció, sajátaltér, geometriai multiplicitás, különböző sajátértékekhez tartozó sajátvektorok függetlensége; forgatás, vetítés példái.
- **92–94. o.** (PDF 96–98.): Karakterisztikus egyenlet, 3×3-as számpélda, a sajátvektorok kiszámítása Gauss-eliminációval.

**7.3. „Egyszerű” operátorok (mátrixok), fontos típusok** — 95–97. oldal (PDF: 99–101.)

- **95. o.** (PDF 99.): Karakterisztikus polinom, algebrai multiplicitás.
- **96–97. o.** (PDF 100–101.): Önadjungált és valós szimmetrikus operátorok: valós sajátértékek, ortogonális sajátvektorok, elfajult eset.

**7.4. Közjáték: forgatások, áttérés új bázisra** — 98–100. oldal (PDF: 102–104.)

- **98–100. o.** (PDF 102–104.): Aktív és passzív szemlélet, ortogonális és speciális ortogonális mátrixok, mátrixok transzformációja forgatáskor.

**7.5. Főtengely-transzformáció** — 101–102. oldal (PDF: 105–106.)

- **101–102. o.** (PDF 105–106.): Unitér mátrixok, áttérés a sajátvektorok bázisába, diagonális alak; det = sajátértékek szorzata, nyom = összegük.

**7.6. Kúpszeletek síkbeli egyenletei** — 103–107. oldal (PDF: 107–111.)

- **103–104. o.** (PDF 107–108.): Ellipszis, hiperbola (aszimptoták), parabola (fókusz, vezéregyenes).
- **105. o.** (PDF 109.): Fókusztulajdonság, excentricitás, elforgatott kúpszeletek.
- **106–107. o.** (PDF 110–111.): Általános másodfokú egyenlet: eltolás, teljes négyzetté alakítás, a sajátértékek előjele dönti el a típust.

**7.7. Operátorok projektorfelbontása, mátrixfüggvények** — 108–110. oldal (PDF: 112–114.)

- **108–110. o.** (PDF 112–114.): Spektrális felbontás P(k) = v(k)∘v(k), projektorok tulajdonságai, mátrixfüggvények.

### 8. Vektoranalízis-bevezető („ismétlés”) — 111–134. oldal (PDF: 115–138.)

_A középiskolából/analízisből ismert deriválás és integrálás átismétlése, majd többváltozós függvények, görbék és felületek paraméterezése._

**8.1. Differenciálási és integrálási szabályok, elemi függvények** — 111–118. oldal (PDF: 115–122.)

- **111–112. o.** (PDF 115–116.): Derivált definíciója, deriválási szabályok.
- **112–115. o.** (PDF 116–119.): Hatványsorok, az exp függvény sorfejtése, elemi függvények deriváltjai, Taylor-sor.
- **115–118. o.** (PDF 119–122.): Primitív függvény, határozatlan integrál, parciális és helyettesítéses integrálás, határozott integrál, Newton–Leibniz-formula.

**8.2. Többváltozós függvények, parciális deriváltak, Young-tétel** — 118–121. oldal (PDF: 122–125.)

- **119–120. o.** (PDF 123–124.): Többváltozós függvény, parciális derivált, többszörös deriválás.
- **120–121. o.** (PDF 124–125.): Young-tétel: a vegyes deriváltak sorrendje felcserélhető.

**8.3. Egyszerű görbék és paraméterezéseik** — 121–125. oldal (PDF: 125–129.)

- **121–122. o.** (PDF 125–126.): Explicit, implicit és paraméteres alak; zárt görbék.
- **123–124. o.** (PDF 127–128.): Egyenes, kör, ellipszis, hiperbola paraméterezése.
- **125. o.** (PDF 129.): Térbeli görbék, csigavonal.

**8.4. Felületek és paraméterezéseik** — 126–131. oldal (PDF: 130–135.)

- **126–127. o.** (PDF 130–131.): Implicit és paraméteres alak; sík, henger, kúp, gömb (gömbi koordináták).
- **128–131. o.** (PDF 132–135.): Másodrendű felületek: ellipszoid, egy- és kétköpenyű hiperboloid, paraboloidok; általános eset főtengely-transzformációval.

**8.5. Derivált és integrál egyszerű alkalmazásai** — 132–134. oldal (PDF: 136–138.)

- **132. o.** (PDF 136.): Ívhossz.
- **133–134. o.** (PDF 137–138.): Forgástestek térfogata és felszíne, láncgörbe, parabolaantenna.

### 9. Skalár- és vektorfüggvények integráljai — 135–153. oldal (PDF: 139–157.)

_Az integrálás kiterjesztése mezőkre: görbére, felületre és térfogatra._

**9.1. Különféle integráltípusok, példák** — 136–143. oldal (PDF: 140–147.)

- **136–137. o.** (PDF 140–141.): Rendszerezés: mit (skalár-/vektormező), mire (görbe/felület/térfogat) és milyen mérték szerint integrálunk; a kilenc típus táblázata.
- **138–139. o.** (PDF 142–143.): Vonalintegrálok, köztük a munka (vektormező vektori hosszmérték szerint).
- **139–141. o.** (PDF 143–145.): Felületi integrálok, fluxus; térfogati integrál.
- **141–143. o.** (PDF 145–147.): Tartomány határa, irányítás, irányítható felületek, kifelé mutató irányítás.

**9.2. Integrálok kiszámítása: bevezető megfontolások** — 143–146. oldal (PDF: 147–150.)

- **143–144. o.** (PDF 147–148.): Paraméterezett tartományok, érintővektor, példák Descartes- és gömbi koordinátákkal.
- **145–146. o.** (PDF 149–150.): Kettős és hármas integrálok, Fubini-tétel.

**9.3. Integrálok kiszámítása: alapszabályok** — 146–149. oldal (PDF: 150–153.)

- **146–149. o.** (PDF 150–153.): Átírás a paraméterhalmazra, Jacobi-determináns, összefoglaló a paraméterezésekről.

**9.4. Integrálok kiszámítása: néhány példa** — 149–151. oldal (PDF: 153–155.)

- **149–151. o.** (PDF 153–155.): Kidolgozott példák (pl. erőtér munkája), amelyeket érdemes magadnak is kiszámolni.

**9.5. Integrálok linearitása, tartományok uniója** — 151–153. oldal (PDF: 155–157.)

- **151–153. o.** (PDF 155–157.): Linearitás az integrandusra és a tartományra nézve, zárt görbék uniója, bevezetés a konzervatív fogalmába.

### 10. Skalár- és vektorfüggvények deriváltjai — 154–179. oldal (PDF: 158–183.)

_A mezők deriváltjai: gradiens, divergencia, rotáció, valamint a Gauss- és Stokes-tétel. A jegyzet fizikailag legfontosabb fejezete._

**10.1. Skalármező gradiense, iránymenti derivált** — 155–158. oldal (PDF: 159–162.)

- **155–156. o.** (PDF 159–160.): A gradiens definíciója, szintfelületek és szintvonalak, iránymenti derivált.
- **157–158. o.** (PDF 161–162.): A gradiens merőleges a szintfelületre, számolás, nabla-operátor.

**10.2. Skalármező gradiense: alkalmazásvázlatok** — 159–164. oldal (PDF: 163–168.)

- **159–162. o.** (PDF 163–166.): Geometriai alkalmazások (szintvonalak, párhuzamos gradiensek).
- **163–164. o.** (PDF 167–168.): Hővezetés és diffúzió (hővezetési együttható, hőáram).

**10.3. Vektormező deriváltja, invariánsok: divergencia, rotáció** — 165–167. oldal (PDF: 169–171.)

- **165–166. o.** (PDF 169–170.): A vektormező deriváltmátrixa, annak nyoma (divergencia) és antiszimmetrikus része (rotáció).
- **167. o.** (PDF 171.): Nabla-operátoros írásmód, összefoglaló.

**10.4. A divergencia jelentése, Gauss-tétel** — 167–175. oldal (PDF: 171–179.)

- **167–168. o.** (PDF 171–172.): A Gauss-tétel kimondása, bizonyítása téglatestre, majd általánosan.
- **169–171. o.** (PDF 173–175.): A divergencia mint forrássűrűség, lokális megmaradási törvények, kontinuitási egyenlet.
- **171–172. o.** (PDF 175–176.): Tórusz példa (paraméterezés).
- **173–174. o.** (PDF 177–178.): Erővonalak és a divergencia kapcsolata, 1/r² erőtér.

**10.5. A rotáció jelentése, Stokes-tétel** — 175–179. oldal (PDF: 179–183.)

- **175–176. o.** (PDF 179–180.): A Stokes-tétel, irányítás, bizonyítás téglalapra.
- **177–179. o.** (PDF 181–183.): A rotáció szemléletes jelentése (örvénysűrűség), alternatív definíció, példa.

### 11. Kiegészítések, többváltozós függvények — 180–202. oldal (PDF: 184–206.)

_Indexes deriválás és többváltozós analízis: Taylor-sor, szélsőérték, láncszabály, transzformációk. A 11.6 és 11.7 a tavaszi félév anyaga._

**11.1. Indexes deriválás, összegzési konvenció** — 180–184. oldal (PDF: 184–188.)

- **180–184. o.** (PDF 184–188.): Einstein-féle összegzési konvenció, indexes deriválás, vektoranalízis-azonosságok bizonyítása számolással, kidolgozott példák.

**11.2. Többváltozós Taylor-formula** — 184–187. oldal (PDF: 188–191.)

- **184–187. o.** (PDF 188–191.): Taylor-sor több változóra, indexes jelöléssel.

**11.3. Többváltozós szélsőérték-keresés** — 187–190. oldal (PDF: 191–194.)

- **187–188. o.** (PDF 191–192.): Lokális szélsőérték, a második derivált mátrixa (Hesse).
- **189–190. o.** (PDF 193–194.): Pozitív/negatív (szemi)definit és indefinit mátrixok, nyeregpont, kidolgozott példa.

**11.4. Közvetett függvény deriválása több változó esetén** — 191–193. oldal (PDF: 195–197.)

- **191–193. o.** (PDF 195–197.): Láncszabály mátrixalakban, inverz transzformációk deriváltmátrixa.

**11.5. Meződeriváltak és koordináta-elforgatás** — 194–196. oldal (PDF: 198–200.)

- **194–196. o.** (PDF 198–200.): Skalárok, vektorok és tenzorok transzformációja forgatáskor; a gradiens tényleg vektor.

**11.6. Helyettesítéses integrálás (tavaszi félév)** — 197–199. oldal (PDF: 201–203.)

- **197–199. o.** (PDF 201–203.): Többváltozós helyettesítés, Jacobi-determináns.

**11.7. Gauss-integrálok (tavaszi félév)** — 199–202. oldal (PDF: 203–206.)

- **199–202. o.** (PDF 203–206.): Egy- és többdimenziós Gauss-integrálok, mátrixos alak (M^{-1/2}).

### 12. Mező-integrálok és deriváltak további kapcsolatai — 203–220. oldal (PDF: 207–224.)

_Második deriváltak, a tartományok topológiája, a potenciál létezése és a Gauss-tétel kiegészítései._

**12.1. Második deriváltak** — 203–205. oldal (PDF: 207–209.)

- **203–204. o.** (PDF 207–208.): rot grad = 0, div rot = 0, Laplace-operátor, vektoriális Laplace-operátor.
- **205. o.** (PDF 209.): A megfordítás kérdése: mikor lesz egy mező gradiens ill. rotáció.

**12.2. Közjáték: tartomány-típusok** — 205–209. oldal (PDF: 209–213.)

- **205–207. o.** (PDF 209–211.): Nyílt és zárt halmazok, gömbök, belső/határ/külső pontok.
- **207–208. o.** (PDF 211–212.): Uniók és metszetek, lezárt, belső, de Morgan-azonosságok.
- **208–209. o.** (PDF 212–213.): Összefüggőség, konvex, csillagszerű és egyszeresen összefüggő tartományok.

**12.3. Gradiens vonalintegráljának út-függetlensége** — 210–216. oldal (PDF: 214–220.)

- **210–212. o.** (PDF 214–216.): Konzervatív mező, (első) gradiens-tétel, a potenciál megkonstruálása.
- **212–215. o.** (PDF 216–219.): Mikor biztosan konzervatív? Egyszeresen összefüggő tartomány; ellenpélda a kipontozott síkon (azimutszög).

**12.4. Kiegészítések a Gauss-tételhez** — 216–220. oldal (PDF: 220–224.)

- **216–218. o.** (PDF 220–222.): A Gauss-tétel az origóban szinguláris mezőre.
- **219–220. o.** (PDF 223–224.): Gauss-tétel skalármezőkre, második gradienstétel, Archimédész-törvény.

### 13. Ortogonális görbevonalú koordinátarendszerek (tavaszi félév) — 221–242. oldal (PDF: 225–246.)

_Hengerkoordináták, gömbi koordináták és általánosításuk: a vektoranalízis operátorainak felírása tetszőleges ortogonális koordinátarendszerben. A fejezet a tavaszi félév anyaga._

**13.1. Motiváció** — 221–222. oldal (PDF: 225–226.)

- **221–222. o.** (PDF 225–226.): Differenciálegyenletek (Laplace-, hullámegyenlet), kezdeti és peremfeltételek.

**13.2. Görbevonalú koordináták** — 222–227. oldal (PDF: 226–231.)

- **222–224. o.** (PDF 226–228.): Általános megfontolások, lokális koordinátabázis, ortogonalitás.
- **225–227. o.** (PDF 229–231.): Hengerkoordináta- és gömbi koordinátarendszer bázisvektorai.

**13.3. Meződeriváltak előkészítése: ívelemnégyzet** — 227–231. oldal (PDF: 231–235.)

- **227–230. o.** (PDF 231–234.): Ívelemnégyzet, metrikus tenzor, Lamé-féle mennyiségek.

**13.4. Meződeriváltak ortogonális görbevonalú koordinátákban** — 231–235. oldal (PDF: 235–239.)

- **231–235. o.** (PDF 235–239.): Gradiens, divergencia, rotáció, Laplace-operátor általános alakban, levezetés „torz téglatesttel”.

**13.5. Hengerkoordináták és gömbi koordináták** — 235–237. oldal (PDF: 239–241.)

- **235–237. o.** (PDF 239–241.): Az általános képletek konkrét alakja két legfontosabb koordinátarendszerben.

**13.6. További ortogonális görbevonalú koordinátarendszerek** — 237–242. oldal (PDF: 241–246.)

- **237–238. o.** (PDF 241–242.): Síkbeli rendszerek és „kinyújtott” (hengeres) háromdimenziós változatuk, Laplace-operátor.
- **238–240. o.** (PDF 242–244.): Elliptikus koordináták, ellipszoid-koordinátarendszer.
- **240–242. o.** (PDF 244–246.): Parabolikus koordináták (Lamé-mennyiségek, Laplace-operátor); a jegyzet záró megjegyzései.
