import math

def maxx(changes):
    r = -999999999999999
    for i in changes:
        if i > r:
            r = i
    return r


def minn(changes):
    r = 999999999999999
    for i in changes:
        if i < r and i != 0:
            r = i
    return r
    

def s(changes):
    r = 0
    for i in changes:
        r += i
    return r


def eq(changes, state):
    if state == 1:
        changes = changes[0:-2]
    changes_energy = []
    n = len(changes)
    for l in changes:
        q = 10 ** (l / 10)
        changes_energy.append(q)
    summ = s(changes_energy)
    l_eq = 10 * math.log10(summ / n)
    l_eq = round(l_eq, 1)
    return l_eq


def loud_sec(changes, porog):
    k = 0
    for i in changes:
        if i >= porog:
            k += 1
    for i in range(len(changes)):
        if changes[i] > porog:
            first_loud_one_id = i
            break
    for i in range(len(changes)):
        if changes[i] >= porog:
            last_loud_one_id = i
    return k, first_loud_one_id, last_loud_one_id


def long_part(changes, porog):
    changes.append(0)
    long_part_start_end = []
    fragment = []
    for i in range(len(changes)):
        if changes[i] >= porog:
            long_part_start_end.append(i)
    long_part_start_end.append(0)
    result_list = []
    for i in range(len(long_part_start_end) - 1):
        if long_part_start_end[i+1] == long_part_start_end[i] + 1:
            result_list.append(long_part_start_end[i])
        else:
            result_list.append(long_part_start_end[i])
            break
        
    for i in result_list:
        fragment.append(changes[i])
    result = [result_list[0], result_list[-1], fragment]
    return result


porog = 60
changes = "34.5 62 60 65.5 36 82 33.5 60 63 66"
changes = list(changes.split(" "))
while "" in changes:
    changes.remove("")

if len(changes) > 0:
    for i in range(len(changes)):
        changes[i] = float(changes[i])
else:
    print("Нет записи")
    
# print(changes)

maximum = -999999999999999
minimum = 999999999999999

loud_ones = loud_sec(changes, porog)[0]
first_loud_one_id = loud_sec(changes, porog)[1]
last_loud_one_id = loud_sec(changes, porog)[2]

long_part_start = long_part(changes, porog)[0]
long_part_end = long_part(changes, porog)[1]

main_eq_lvl = eq(changes, 1)
loud_fragment = long_part(changes, porog)[2]
part_eq_lvl = eq(loud_fragment, 0)

for i in changes:
    maximum = maxx(changes)
    minimum = minn(changes)
    
# print(minimum, maximum, main_eq_lvl, loud_ones, first_loud_one_id, last_loud_one_id, long_part_start, long_part_end, part_eq_lvl)
print("Уровень: от", minimum, "до", maximum, "дБ")
print("Эквивалентный уровень записи:", main_eq_lvl, "дБ")
print("Громких секунд:", loud_ones)
print("Первая громкая секунда:", first_loud_one_id)
print("Последняя громкая секунда:", last_loud_one_id)
print("Самый длинный фрагмент:", str(long_part_start)+"-"+str(long_part_end))
print("Эквивалентный уровень фрагмента:", part_eq_lvl, "дБ")
