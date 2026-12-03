# lib-sim: roadmapa

**Wersja planu:** 1.0.0 · **Data:** 2026-12-03 · **Priorytet:** P0 (zacząć teraz)
**Szacunek:** 2–3 PR do odbioru zaplanowanego zakresu. To liczba pakietów pracy, nie procent gotowości ani gwarancja wydania.

## Punkt wyjścia

0.2.0: deterministyczny model challenge/recovery, eksport JSON v1 i interaktywny demonstrator korzystający opcjonalnie z `lib-plot` ≥0.2.0. Otwarte #3 nadal proponuje dalsze scenariusze.

Wersja źródłowa zapisana w metadanych: `0.2.0`.

Źródła: [main 75f9626253](https://github.com/MatPomGit/lib-sim/commit/75f96262534efaaac9672c5bdeed96d56ebe9ad0) · [README](https://github.com/MatPomGit/lib-sim/blob/75f96262534efaaac9672c5bdeed96d56ebe9ad0/README.md) · [PROJECT_STATE.yaml](https://github.com/MatPomGit/lib-sim/blob/75f96262534efaaac9672c5bdeed96d56ebe9ad0/PROJECT_STATE.yaml) · [kod](https://github.com/MatPomGit/lib-sim/blob/75f96262534efaaac9672c5bdeed96d56ebe9ad0/src/lib_sim/__main__.py) · [Issue #3](https://github.com/MatPomGit/lib-sim/issues/3).

## Kolejność realizacji

1. **Pierwsze zadanie.** Uruchomić czystą instalację rdzenia bez `lib-plot`. Identyczne parametry i seed mają dawać identyczny JSON; każdy raport demo ma `synthetic=true`, jawne jednostki i granice.
2. **Weryfikacja.** Na jednej tabeli z tym samym wektorem szumu porównać Python i model przeglądarkowy w zdefiniowanej tolerancji. Przetestować suwaki i zmianę krzywych offline z przypiętą wersją `lib-plot`.
3. **Odbiór i dalszy zakres.** Zarejestrować pierwszy odbiór demonstratora ARC. Degradację sensora planować tylko po zgłoszeniu rzeczywistego konsumenta; bez kalibracji klinicznej i bez rozszerzania silnika fizyki.

## Kryterium zamknięcia

Pakiet albo minimalny przepływ offline zweryfikowany poza checkoutem, udokumentowane testy na docelowym SHA i jeden opisany przypadek użycia. Walidacja urządzenia wyłącznie tam, gdzie jest wymagana przez zakres. Stabilne wydanie wymaga dodatkowo niezależnej recenzji, licencji, zgodności kontraktu, autoryzacji oraz testu instalacji wydanego artefaktu.
