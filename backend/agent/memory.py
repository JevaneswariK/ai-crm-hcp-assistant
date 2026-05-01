# agent/memory.py

data_store = []   # stores ALL interactions
current_data = {} # latest interaction


def save_data(data):
    global current_data, data_store

    current_data = data.copy()

    # IMPORTANT: always APPEND (not replace)
    data_store.append(data.copy())

    return current_data


def update_data(data):
    global current_data, data_store

    current_data = data.copy()

    # update LAST entry only (not overwrite all)
    if len(data_store) > 0:
        data_store[-1] = data.copy()

    return current_data


def get_data():
    return current_data


def get_all_data():
    return data_store