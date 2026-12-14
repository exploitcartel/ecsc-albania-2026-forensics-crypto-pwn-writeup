; Sample firmware like the Tide Monitor notes: static, no libc, 256 byte buffer, read of 0x120, "jmp rsi" gadget at 0x40018d.
bits 64
global _start
section .text
_start:
    mov eax, 1
    mov edi, 1
    lea rsi, [rel banner]
    mov edx, banner_len
    syscall
    xor eax, eax
    xor edi, edi
    lea rsi, [rel code]
    mov edx, 4
    syscall
    mov eax, [rel code]
    cmp eax, 0x45474550          ; "PEGE"
    jne denied
    call handle_upload
    mov eax, 60
    xor edi, edi
    syscall
denied:
    mov eax, 1
    mov edi, 1
    lea rsi, [rel msg_denied]
    mov edx, msg_denied_len
    syscall
    mov eax, 60
    mov edi, 1
    syscall
handle_upload:
    sub rsp, 0x100
    mov eax, 1
    mov edi, 1
    lea rsi, [rel prompt]
    mov edx, prompt_len
    syscall
    xor eax, eax
    xor edi, edi
    mov rsi, rsp
    mov edx, 0x120
    syscall
    add rsp, 0x100
    ret
times 0x10d - ($ - $$) db 0x90
_calibration_stub:
    jmp rsi
section .rodata
banner: db "PEGEL MONITOR firmware v1.3", 10, "Station code: "
banner_len equ $ - banner
prompt: db "Station authenticated. Upload sensor payload:", 10
prompt_len equ $ - prompt
msg_denied: db "Unknown station.", 10
msg_denied_len equ $ - msg_denied
section .bss
code: resb 4
