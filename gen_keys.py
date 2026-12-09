import secrets, hashlib, string, sys
n = int(sys.argv[1]) if len(sys.argv) > 1 else 5
al = string.ascii_uppercase + string.digits
for _ in range(n):
    k = "RISZZ-" + "".join(secrets.choice(al) for _ in range(4)) + "-" + "".join(secrets.choice(al) for _ in range(4))
    print(k, "->", '    "' + hashlib.sha256(k.encode()).hexdigest() + '",')
print("\nBagikan key (kiri) ke pengguna, tempel hash (kanan) ke Keys.kt")
