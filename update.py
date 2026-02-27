store_data = {"notebook": 40, "marker": 20, "sharpener": 8}
print("Initial data:", store_data)
new_entry = {"scale": 12}
store_data.update(new_entry)
print("After inserting new item:", store_data)
store_data["marker"] = 25
print("After modifying existing item:", store_data)