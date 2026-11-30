# lib-sim

Eksperymentalna biblioteka deterministycznych symulacji, Python 3.11+. Pierwszy model ilustruje wyzwanie i recovery; nie jest skalibrowany empirycznie ani klinicznie.

```bash
python -m pip install .
python -m lib_sim --output demo.json
python -m unittest discover -s tests -v
```

API: `Scenario`, `simulate`, `demo`. Wyniki JSON zawierają czas w sekundach, wartości bezwymiarowe 0–1, parametry i flagę synthetic w raporcie demo. Można je otworzyć w lib-plot. Brak sprzętu i zależności runtime. Android: przenośne dane, wykonanie Python i test urządzenia niepotwierdzone. [Kontrakt](docs/contracts.md) · [Runbook](docs/runbook.md) · [Licencja](LICENSE). Brak wydania.

## Interaktywny demonstrator 0.2.0

Zainstaluj lokalnie lib-plot >=0.2.0 (PR #5 w lib-plot) i lib-sim, uruchom `python -m lib_sim.interactive recovery.html`, otwórz plik w przeglądarce. Suwaki zmieniają trudność, siłę adaptacji i szum; obie krzywe przeliczane lokalnie przy stałej osi 0–1 i wspólnym wektorze szumu. Bez sieci i serwera. Opcjonalny renderer nie jest zależnością rdzenia. Test Androida pozostaje otwarty.
