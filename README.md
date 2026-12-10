# lib-stat

**Wersja źródła:** 1.0.0 · **Stan:** MVP biblioteki w rozwoju, bez wydania.

## Podsumowanie replikacji symulacji

Opisowe podsumowanie wyników z jawnie przekazanym identyfikatorem eksperymentu, seedem i oczekiwaną liczbą replikacji. Raportuje niewykonane replikacje i błędy przekazane jako None. Średnia i odchylenie opisują wyłącznie poprawne wartości i nie zastępują inferencji ani analizy braków.

Python 3.11 lub nowszy. Brak zależności wykonawczych. Z katalogu repozytorium wykonaj `python -m pip install .`.

```python
from lib_stat import summarize_replicates

print(summarize_replicates([1, None, 3], experiment="trial", seed=7, expected=4))
```

Test: `python -m unittest discover -s tests -v`. Kontrakt: [config/api.json](config/api.json). Odbiorcy i dalsze kroki: [ROADMAP.md](ROADMAP.md). Przykład jest syntetyczny; integracja z rzeczywistym odbiorcą pozostaje odrębnym etapem.

Autor: Mateusz Pomianek. Licencja: [Apache-2.0](LICENSE).
