<div align = "center">

# «Коллекции»
## `collections_lab.py`
</div>
<table>
<tr>
<th>Входные данные</th>
<th>Ожидаемый результат</th>
<th>Фактический результат</th>
</tr>
<tr>
<td>

```text
word_counts(): Python, python! SQL
```
</td>
<td>

```text
{"python": 2, "sql": 1}
```
</td>
<td>

```text
{"python": 2, "sql": 1}
```
</td>
</tr>
<tr>
<td>

```text
word_counts(): !!!
```
</td>
<td>

```text
{}
```
</td>
<td>

```text
{}
```
</td>
</tr>
<tr>
<td>

```text
first: python sql python
second: sql git
```
</td>
<td>

```text
общие: ["sql"]
все: ["git", "python", "sql"]
```
</td>
<td>

```text
общие: ["sql"]
все: ["git", "python", "sql"]
```
</td>
</tr>
<tr>
<td>

```text
first: python sql python
second:
```
</td>
<td>

```text
общие: []
все: ["python", "sql"]
```
</td>
<td>

```text
общие: []
все: ["python", "sql"]
```
</td>
</tr>
</table>

## **Почему запись удобно представить словарём?**
Запись удобно представлять словарём, потому что поля имеют понятные имена, доступны по ключу, могут добавляться и изменяться без пересчёта позиций и легко сериализуются, в отличие от кортежа с фиксированным порядком.
```python
record = {"title": "Изучить Python", "hours": 2}   # поля с именами
record["hours"] = 3                                # меняем по ключу
record["completed"] = False                        # добавляем поле, не трогая остальные

title, hours = record["title"], record["hours"]    # распаковка по имени
print(title, hours, record)
# Изучить Python 3 {'title': 'Изучить Python', 'hours': 3, 'completed': False}
```
Сравните с кортежем, где смысл держится на порядке и правка ломает индексы.
```python
r = ("Изучить Python", 2)
r[1] = 3          # TypeError: кортеж неизменяем
r + (False,)      # новая запись: completed теперь r[2] — старые индексы не работают
```
<div align = "center">

## `test_collections.py`
</div>

Команда запуска :
```text
python test_collections.py
```
Вывод :
```text
Базовые проверки пройдены
```