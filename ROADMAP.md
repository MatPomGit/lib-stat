# lib-stat: roadmapa

**Wersja planu:** 1.0.0 · **Data:** 2026-12-03 · **Priorytet:** P0 (zacząć teraz)
**Szacunek:** 3–4 PR do odbioru zaplanowanego zakresu. To liczba pakietów pracy, nie procent gotowości ani gwarancja wydania.

## Punkt wyjścia

Szkielet bez kodu biblioteki i z metadanymi szablonu. Issue #3 dotyczy reprodukowalnych analiz i symulacji Monte Carlo.

Wersja źródłowa zapisana w metadanych: `0.1.0`.

Źródła: [main 6b63998f82](https://github.com/MatPomGit/lib-stat/commit/6b63998f82456e04bc0cd6e6da3714f078857fda) · [README](https://github.com/MatPomGit/lib-stat/blob/6b63998f82456e04bc0cd6e6da3714f078857fda/README.md) · [PROJECT_STATE.yaml](https://github.com/MatPomGit/lib-stat/blob/6b63998f82456e04bc0cd6e6da3714f078857fda/PROJECT_STATE.yaml) · [Issue #3](https://github.com/MatPomGit/lib-stat/issues/3).

## Kolejność realizacji

1. **Pierwsze zadanie.** Uzupełnić metadane i wybrać jeden scenariusz badawczy. Zaimplementować opis próby, średnią lub różnicę średnich i jeden jawnie nazwany przedział ufności. Nie pisać własnych zaawansowanych estymatorów.
2. **Weryfikacja.** Dodać jeden wariant bootstrapu albo Monte Carlo z seedem, licznikami replikacji, błędów oraz jawnie opisanymi brakami. Porównać ze znanym wynikiem analitycznym, sprawdzić małe N i dane stałe.
3. **Odbiór i dalszy zakres.** Odebrać jeden rzeczywisty przypadek analizy na danych dopuszczonych do użycia. Ustalić stabilny JSON z pochodzeniem wyników; wykresy pozostawić `lib-plot`, metryki predykcyjne `lib-ml`.

## Kryterium zamknięcia

Pakiet albo minimalny przepływ offline zweryfikowany poza checkoutem, udokumentowane testy na docelowym SHA i jeden opisany przypadek użycia. Walidacja urządzenia wyłącznie tam, gdzie jest wymagana przez zakres. Stabilne wydanie wymaga dodatkowo niezależnej recenzji, licencji, zgodności kontraktu, autoryzacji oraz testu instalacji wydanego artefaktu.
