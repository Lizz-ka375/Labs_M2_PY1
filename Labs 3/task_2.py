# TODO Напишите функцию find_common_participants
def find_common_participants(str_1, str_2, delim=","):
    set_str_1 = set(str_1.split(delim))
    set_str_2 = set(str_2.split(delim))
    return sorted(set_str_1.intersection(set_str_2))

participants_first_group = "Иванов|Петров|Сидоров"
participants_second_group = "Петров|Сидоров|Смирнов"

print("Общие участники:", find_common_participants(participants_first_group, participants_second_group, "|"))
# TODO Провеьте работу функции с разделителем отличным от запятой