<div align = "center">

# «Файлы»
## `main.py`
</div>

<div style="display: flex; align-items: center; gap: 20px;">
<div style="white-space: nowrap;">
<code>read_positive_integer()</code>:
</div>
<div>
<table>
<table>
<tr>
<th>Входные данные</th>
<th>Ожидаемый результат</th>
<th>Фактический результат</th>
</tr>
<tr>
<td>

```text
Введите целое число: abc
Введите целое число: 0
Введите целое число: -2
Введите целое число: 3
```
</td>
<td>

```text
Нужно ввести целое число
Число должно быть больше нуля
Число должно быть больше нуля
3
```
</td>
<td>

```text
Нужно ввести целое число
Число должно быть больше нуля
Число должно быть больше нуля
3
```
</td>
</tr>
</table>
</table>
</div>
</div>

---
<table>
<tr>
<th>

`matrix.txt`
</th>
<th>Ожидаемый результат</th><th>

`read_matrix()`
</th><th>

`report.txt`
</th>
</tr>
<tr>
<td>

```text
2 3
1 -2 3
4 0 -6
```
</td>
<td>

```text
[[1, -2, 3], [4, 0, -6]]
```
</td>
<td>

```text
[[1, -2, 3], [4, 0, -6]]
```
</td>
<td>

```text
Суммы строк: 2 -2
Суммы столбцов: 5 -2 -3
Результат варианта: -2

```
</td>
</tr>
<tr>
<td>

```text
1 1
0
```
</td>
<td>

```text
[[0]]
```
</td>
<td>

```text
[[0]]
```
</td>
<td>

```text
Суммы строк: 0
Суммы столбцов: 0
Результат варианта: 0

```
</td>
</tr>
<tr>
<td>

```text

```
</td>
<td>

```text
ValueError
```
</td>
<td>

```text
Пустой файл
```
</td>
<td>
Отсутствует или старый отчёт
</td>
</tr>
<tr>
<td>

```text
0 3
```
</td>
<td>

```text
ValueError
```
</td>
<td>

```text
Строка 1: Кол-во строк и столбцов должны быть больше нуля
```
</td>
<td>
Отсутствует или старый отчёт
</td>
</tr>
<tr>
<td>

```text
1 2
1
```
</td>
<td>

```text
ValueError
```
</td>
<td>

```text
Строка 2: строка '1' не зафиксирована по кол-ву столбцов (2)
```
</td>
<td>
Отсутствует или старый отчёт
</td>
</tr>
<tr>
<td>

```text
1 2
1 x
```
</td>
<td>

```text
TypeError
```
</td>
<td>

```text
invalid literal for int() with base 10: 'x'
```
</td>
<td>
Отсутствует или старый отчёт
</td>
</tr>
<tr>
<td>

```text
1 1
2
3
```
</td>
<td>

```text
ValueError
```
</td>
<td>

```text
Таблица не зафиксирована кол-ву строк (2 != 1)
```
</td>
<td>
Отсутствует или старый отчёт
</td>
</tr>
<tr>
<td>
Отсутствует
</td>
<td>

```text
FileNotFoundError
```
</td>
<td>

```text
Не удалось найти файл 'matrix.txt'
```
</td>
<td>
Отсутствует или старый отчёт
</td>
</tr>
</table>
<div align = "center">

## `test_files.py`
</div>

Команда запуска :
```text
python test_files.py
```
Вывод :
```text
Проверка чтения пройдена
Пустой файл
Строка 1: Кол-во строк и столбцов должны быть больше нуля
Строка 2: строка '1' не зафиксирована по кол-ву столбцов (2)
invalid literal for int() with base 10: 'x'
Таблица не зафиксирована кол-ву строк (2 != 1)
Не удалось найти файл matrix.txt
Базовые проверки пройдены
```