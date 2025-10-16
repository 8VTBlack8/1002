def create_power_dict():
    my_dict = {}

    for num in range(10, -6, -1):
        my_dict[num] = num ** num

    return my_dict

if __name__ == "__main__":
    result_dict = create_power_dict()
    print(result_dict)
