import copy

a = ["Xelora", "Aspirin"]
b = a
b.append("Metformin")
print(a)
print(a is b)

history = [{"role": "user", "content": "Hi"}]
# shallow = copy.copy(history)

# shallow.append({"role": "user", "content": "New"})
# shallow[0]["content"] = "changed"

# print(history)
# print(shallow)

deep = copy.deepcopy(history)

deep.append({"role": "user", "content": "New"})
deep[0]["content"] = "changed"

print(history)
print(deep)