def count_fun(count):
    count = count + 1
    if count == 5:
        return count
    return count_fun(count)

print(count_fun(1))