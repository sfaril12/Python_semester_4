undo_stack = []

undo_stack.append("halo")
undo_stack.append("halo dunia")
undo_stack.append("halo dunia python")

print("riwayat: ")
print(undo_stack)

teks_before = undo_stack.pop()

print("undo : ", teks_before )

print("riwayat: ")
print(undo_stack)