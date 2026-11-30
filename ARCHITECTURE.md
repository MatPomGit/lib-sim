# Architektura lib-sim

Jedna warstwa Python: konfiguracja Scenario, deterministyczna funkcja simulate i generator demo. CLI serializuje wynik do JSON. Bez GUI, urządzeń, transportu i zależności runtime. lib-plot jest niezależnym konsumentem danych, nie zależnością rdzenia. Reprodukcja wymaga wersji źródła, parametrów i seed. Nie zastępuje walidacji empirycznej. [API](docs/contracts.md), [runbook](docs/runbook.md), [bezpieczeństwo](SECURITY.md).

Moduł interactive jest opcjonalnym adapterem prezentacji; dostarcza model JS i kontrolki, deleguje wykres do lib-plot. Jedna referencyjna siatka i wspólny wektor szumu zachowują porównywalność z Pythonem. Nie wymaga sieci.
