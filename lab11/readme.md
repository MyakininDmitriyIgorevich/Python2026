<div align = "center">

# «JSON_HTTP»
## `main.py`
</div>

<table>
<tr><th>

`todos.json`
</th>
<th>Ожидаемый результат</th>
<th>Фактический результат</th>
</tr>
<tr>
<td>

```text
[
	{"id": 1, "userId": 5, "title": "Ввод", "completed": True},
	{"id": 2, "userId": 5, "title": "Циклы", "completed": False},
	{"id": 3, "userId": 10, "title": "Строки", "completed": True},
	{"id": 4, "userId": 10, "title": "Файлы", "completed": True},
	{"id": 5, "userId": 5, "title": "Списки", "completed": True}
]
```
</td>
<td>

```text
completion_counts(): {5: 2, 10: 2}
top_users(): [5, 10]
```
</td>
<td>

```text
completion_counts(): {5: 2, 10: 2}
top_users(): [5, 10]
```
</td>
</tr>
<tr><th>

`leaders.json`
</th>
</tr>
<tr>
<td>

```text
[
	{"id": 1, "userId": 5, "title": "Ввод", "completed": true},
	{"id": 3, "userId": 10, "title": "Строки", "completed": true},
	{"id": 4, "userId": 10, "title": "Файлы", "completed": true},
	{"id": 5, "userId": 5, "title": "Списки", "completed": true}
]
```
</td>
<td>

```text
[
	{"id": 1, "userId": 5, "title": "Ввод", "completed": True},
	{"id": 3, "userId": 10, "title": "Строки", "completed": True},
	{"id": 4, "userId": 10, "title": "Файлы", "completed": True},
	{"id": 5, "userId": 5, "title": "Списки", "completed": True}
]
```
</td>
<td>

```text
[
	{"id": 1, "userId": 5, "title": "Ввод", "completed": True},
	{"id": 3, "userId": 10, "title": "Строки", "completed": True},
	{"id": 4, "userId": 10, "title": "Файлы", "completed": True},
	{"id": 5, "userId": 5, "title": "Списки", "completed": True}
]
```
</td>
</tr>
<tr><th>

`leaders.json`
</th>
</tr>
<tr>
<td>

```text
[
  {
    "id": 5,
    "userId": 5,
    "title": "Списки",
    "completed": true
  }
]
```
</td>
<td>

```text
selected_tasks():
[{'id': 5, 'userId': 5, 'title': 'Списки', 'completed': True}]
```
</td>
<td>

```text
selected_tasks():
[{'id': 5, 'userId': 5, 'title': 'Списки', 'completed': True}]
```
</td>
</tr>
</table>
<div align = "center">

## `fetch_profile.py`
</div>

<table>
<tr>
<th>Источник профиля</th>
<th>Ожидаемый результат</th>
<th>Фактический результат</th>
<th>

`profile.json`
</th>
</tr>
<tr>
<td>

```text
Сеть
```
</td>
<td>

```text
Логин GitHub: outcat
Профиль сохранён: outcat
```
</td>
<td>

```text
Логин GitHub: outcat
Профиль сохранён: outcat
```
</td>
<td>

```text
{
  "login": "outcat",
  "id": 14155770,
  "node_id": "MDQ6VXNlcjE0MTU1Nzcw",
  "avatar_url": "https://avatars.githubusercontent.com/u/14155770?v=4",
  "gravatar_id": "",
  "url": "https://api.github.com/users/outcat",
  "html_url": "https://github.com/outcat",
  "followers_url": "https://api.github.com/users/outcat/followers",
  "following_url": "https://api.github.com/users/outcat/following{/other_user}",
  "gists_url": "https://api.github.com/users/outcat/gists{/gist_id}",
  "starred_url": "https://api.github.com/users/outcat/starred{/owner}{/repo}",
  "subscriptions_url": "https://api.github.com/users/outcat/subscriptions",
  "organizations_url": "https://api.github.com/users/outcat/orgs",
  "repos_url": "https://api.github.com/users/outcat/repos",
  "events_url": "https://api.github.com/users/outcat/events{/privacy}",
  "received_events_url": "https://api.github.com/users/outcat/received_events",
  "type": "User",
  "user_view_type": "public",
  "site_admin": false,
  "name": null,
  "company": null,
  "blog": "",
  "location": null,
  "email": null,
  "hireable": null,
  "bio": null,
  "twitter_username": null,
  "public_repos": 3,
  "public_gists": 0,
  "followers": 0,
  "following": 0,
  "created_at": "2015-09-07T03:10:22Z",
  "updated_at": "2023-08-28T10:55:19Z"
}
```
</td>
</tr>
<tr>
<td></td>
<td></td>
<td></td>
<td>

`profile_sample.json`
</td>
</tr>
<tr>
<td>

```text
Лоакльный пример
```
</td>
<td>

```text
Чтение из учебных локальных данных...
Профиль прочитан: demo
```
</td>
<td>

```text
Чтение из учебных локальных данных...
Профиль прочитан: demo
```
</td>
<td>

```text
{
  "login": "demo",
  "id": 1,
  "name": null
}
```
</td>
</tr>
</table>
<div align = "center">

## `test_analysis.py`
</div>

Команда запуска :
```text
python test_files.py
```
Вывод :
```text
validate_todos([]) -> Пустые данные
Неизвестные данные
'id' должен быть уникальным
'userId'
'completed' должен быть логическим
'id, userId' должны быть числом
Базовые проверки пройдены
```