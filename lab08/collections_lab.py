def word_counts(text):
    words = text.lower().split()
    counts = {}
    for word in words:
        word = word.strip(".,!?;:")
        if not word:
            break
        counts[word] = counts.get(word, 0) + 1
    return counts

def all_topics(first, second):
    result = first.copy()
    for topic in second:
        result.append(topic)
    return sorted(set(result))

def common_topics(first, second):
    result = []
    for word in first:
        if not word in result and word in second:
            result.append(word)
    return sorted(result)

def total_category_pairs(records):
    totals = {}
    for record in records:
        category = record["category"]
        totals[category] = totals.get(category, 0) + record["amount"]
    return sorted(totals.items(), key=lambda pair: (-pair[1], pair[0]))

def totals_by_category(records):
    totals = {}
    for record in records:
        category = record["category"]
        totals[category] = totals.get(category, 0) + record["amount"]
    return totals

def titles_in_category(records, category):
    titles = []
    for record in records:
        if record["category"] == category:
            titles.append(record["title"])
    return titles



def word_counts_test(words_list):
    for words in words_list:
        result = {}
        items = word_counts(words)
        for item in sorted(items):
            result[item] = items[item]
        print(words_list, "->", result)

def topics_test(first, second):
    print(first, "и", second, "->", f"общие : {common_topics(first, second)}, все : {all_topics(first, second)}")

def recording_and_pairing_test():
    rp = {
        "title": "Изучение Python",
        "hours": 0,
    }
    rp["hours"] = 5
    rp["completed"] = False
    pair = (rp["title"], rp["hours"])
    # print(pair)
    title, hours = pair
    print(rp, "->", title, hours)

def individual_test(records):
    totals = totals_by_category(records)
    for sorted_category in sorted(totals):
        print(f"{sorted_category}: {totals[sorted_category]}")
    print(titles_in_category(records, input()))

def main():
    word_counts_test([input("word_counts(): ")])
    topics_test(input("first: ").split(), input("second: ").split())
    recording_and_pairing_test()
    records = [
        # random amount
        {"title": "Алгоритмическая задача на динамическое программирование", "category": "средний", "amount": 59},
        {"title": "Практическая задача на структуры данных (Стек)", "category": "начальный", "amount": 76},
        {"title": "Задание на ООП и проектирование", "category": "продвинутый", "amount": 47},
        {"title": "Работа с внешними API и парсинг данных", "category": "средний", "amount": 54},
        {"title": "Оптимизация и рефакторинг кода", "category": "продвинутый", "amount": 81},
        {"title": "Многопоточность и синхронизация", "category": "продвинутый", "amount": 70},
    ]
    individual_test(records)
    total_category_pairs(records)

if __name__ == "__main__":
    main()