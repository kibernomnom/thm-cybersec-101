

p = 29

g = 5




a = 12

b = 17




A = pow(g, a, p)




B = pow(g, b, p)



alice_key = pow(B, a, p)



bob_key = pow(A, b, p)


print(f"Alice Public Key (A): {A}")

print(f"Bob Public Key (B): {B}")

print(f"Alice Shared Key: {alice_key}")

print(f"Bob Shared Key: {bob_key}")
