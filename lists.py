def display_list(item_list):
    """Display all items in the list nicely."""
    if not item_list:
        print("List is empty.")
        return
    for i, item in enumerate(item_list, 1):
        print(f"{i}. {item}")