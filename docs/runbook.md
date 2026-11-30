# Runbook lib-sim

Python 3.11+. W czystym venv: `python -m pip install .`, `python -m lib_sim --output demo.json`, `python -m unittest discover -s tests -v`. Bez instalacji: `PYTHONPATH=src python -m lib_sim --output demo.json`. Uruchom walidatory szablonu przed merge. Dane syntetyczne. Build wheel/sdist, clean install, dokładny SHA, niezależna recenzja i bramka wydania pozostają do potwierdzenia. Rollback: revert PR i powrót do poprzedniego przypiętego SHA; bez zmiany historycznych wyników. Nie publikować pakietu ani Pages bez zgody.
