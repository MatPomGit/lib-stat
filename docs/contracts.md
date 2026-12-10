# Stabilność API, interfejsy i migracje

Zdefiniuj publiczny API, nazwy symboli, typy, wyjątki, jednostki, semantykę wejść/wyjść i wersję schematu.
Dla semantycznie niezgodnej zmiany: nowy MAJOR, udokumentowana migracja i testy kompatybilności odbiorców.
`config/api.json` jest rejestrem planu; nie oznacza, że biblioteka udostępnia już API.

## API 1.0.0

Opisowe podsumowanie wyników z jawnie przekazanym identyfikatorem eksperymentu, seedem i oczekiwaną liczbą replikacji. Raportuje niewykonane replikacje i błędy przekazane jako None. Średnia i odchylenie opisują wyłącznie poprawne wartości i nie zastępują inferencji ani analizy braków. Zobacz przykład w [README](../README.md).
