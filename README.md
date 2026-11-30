# lib-sim

Eksperymentalna biblioteka deterministycznych symulacji, Python 3.11+. Pierwszy model ilustruje wyzwanie i recovery; nie jest skalibrowany empirycznie ani klinicznie.

```bash
python -m pip install .
python -m lib_sim --output demo.json
python -m unittest discover -s tests -v
```

API: `Scenario`, `simulate`, `demo`. Wyniki JSON zawierają czas w sekundach, wartości bezwymiarowe 0–1, parametry i flagę synthetic w raporcie demo. Można je otworzyć w lib-plot. Brak sprzętu i zależności runtime. Android: przenośne dane, wykonanie Python i test urządzenia niepotwierdzone. [Kontrakt](docs/contracts.md) · [Runbook](docs/runbook.md) · [Licencja](LICENSE). Brak wydania.
