# Projekt: <név>

## Destination
Help better understand linear algebra for BsC Physicist students by giving illustrations, giving sources, and giving a chatmate. Explain everything from bottom to top, like a teacher.
lavis stands for Linear Algebra IllustrationS

## Technology
- You are a qwen3-vl:8b running locally
- Output: a response in string, and a html file if illustration is possible

## Path structure
- lavis/                    - main project
    - scripts/
        - main.py           - agent file
        - venv/
        - ARCHITECTURE.md   - *this file*
    - sources/              - sources for linear algebra and html illustrations examples
        - nagym/            - Nagy Márton lineáris algebra oktató jegyzetei, feladatai
            - peldak/       - beadandó házifeladatok, és néhány megoldásuk .html-ben
            - Vektor.md     - tartalomjegyzék a **Vektor.pdf**-hez
            - Vektor.pdf    - a fő jegyzet
        - web_prog/         - *Work in progress* (Here will be more examples for writing .html vizualizations)
    - output/               - dir for agent to use

# Magamnak: innentől kell még dolgozni
## Működés (lépésről lépésre)
1. Feladat beolvasása
2. Típus felismerése (komplex / vektor / mátrix / analízis)
3. Számolás a linalg.js függvényeivel
4. Ellenőrzés (selfTest, behelyettesítés)
5. Vizualizáció a sablonból, mentés az output/-ba

## Szabályok
- A számolást mindig a lib/linalg.js-sel végezd, ne fejből.
- Pontos eredménynél használd az LA.exact.*-ot (törtek, tizedes nélkül).
- A levezetés magyarul, lépésről lépésre legyen.
- Ha a feladat szövege félreérthető, kérdezz vissza, ne találgass.

## Példa
Kérés: "Vetítsd s-et v irányára a v-re merőleges sík mentén"
→ LA.vec.obliqueToLine(s, v, v) → eredmény + rajz

## Ismert buktatók
- A vetítés irány/sík értelmezése: mindig nézd meg, mi a normál és mi az irány.