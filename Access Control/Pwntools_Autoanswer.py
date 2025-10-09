from pwn import *

# Set architecture, os and log level
context(arch="amd64", os="linux", log_level="info")

# Load the ELF file and execute it as a new process.
challenge_path = "/challenge/run"

p = process(challenge_path)
p.recvuntil(b'your goal is to answer ')

questions = int(p.recvuntil(b' '))


print("Number of questions:", questions)
levels = []



p.recvuntil(b"system:\n")
lvln = p.recvuntil(b' ')
p.recvuntil(b':\n')
for i in range(int(lvln)):
             levels.append(p.recvline().strip())

print(levels)
try:
    for i in range(questions):
        print(i)
        p.recvuntil(b"with level ")
        level1 = p.recvuntil(b" ", drop=True)
        print(level1)
        p.recvuntil(b"{")

        categories1 = set(p.recvuntil(b"} ")[:-2].split(b', '))
        categories1.discard(b"")
        print(categories1)
        action = p.recvuntil(b" ", drop=True)
        print(action)
        p.recvuntil(b"with level ")
        level2 = p.recvuntil(b" ", drop=True)
        print(level2)
        p.recvuntil(b"{")

        categories2 = set(p.recvuntil(b"}")[:-1].split(b', '))
        categories2.discard(b"")
        print(categories2)

        if action == b"read":
            if levels.index(level1) <= levels.index(level2) and \
                    categories1 >= categories2:
                        p.sendline(b'yes')
            else:
                p.sendline(b'no')
        else:
            if levels.index(level1) >= levels.index(level2) and \
                    categories1 <= categories2:
                        p.sendline(b'yes')
            else:
                p.sendline(b'no')
except Exception as e:
    p.recvline()
    print(p.recvline())


# Receive flag from the process
p.recvline()
p.recvline()
p.recvline()
p.recvline()
flag = p.recvline()
print(f"flag is: {flag}")
