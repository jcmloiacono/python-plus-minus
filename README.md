# Plus Minus in Python

## English

A Python practice exercise based on HackerRank's [Plus Minus challenge](https://www.hackerrank.com/challenges/plus-minus/problem). It calculates the proportions of positive values, negative values and zeros in a non-empty list. The original exercise was part of the [Python3 Personal collection](https://github.com/jcmloiacono/Python3-Personal).

**Requirements:** Python 3.9 or later; no external packages are required.

```bash
python3 plus_minus.py -4 3 -9 0 4 1
```

The command prints the positive, negative and zero proportions in that order, each to six decimal places:

```text
0.500000
0.333333
0.166667
```

The function can also be imported; it returns a tuple of floating-point proportions and raises `ValueError` for an empty list:

```python
from plus_minus import proportions

print(proportions([1, -1, 0]))  # (1/3, 1/3, 1/3)
```

## Italiano

Un esercizio di pratica in Python basato sulla [sfida Plus Minus di HackerRank](https://www.hackerrank.com/challenges/plus-minus/problem). Calcola le proporzioni di valori positivi, negativi e zeri in una lista non vuota. L'esercizio originale faceva parte della [raccolta Python3 Personal](https://github.com/jcmloiacono/Python3-Personal).

**Requisiti:** Python 3.9 o successivo; non sono necessarie librerie esterne.

```bash
python3 plus_minus.py -4 3 -9 0 4 1
```

Il comando stampa, nell'ordine, le proporzioni dei valori positivi, negativi e degli zeri con sei cifre decimali:

```text
0.500000
0.333333
0.166667
```

La funzione può essere importata; restituisce una tupla di proporzioni in virgola mobile e solleva `ValueError` per una lista vuota:

```python
from plus_minus import proportions

print(proportions([1, -1, 0]))  # (1/3, 1/3, 1/3)
```
