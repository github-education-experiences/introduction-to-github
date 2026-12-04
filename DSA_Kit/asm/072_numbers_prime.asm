; KEYWORDS: prime number check divisor loop
; Task   : Check whether a number is prime
; Build  : nasm -f bin 072_numbers_prime.asm -o 072_numbers_prime.com
; Run    : 072_numbers_prime.com
[org 0x100]
jmp start

n:    dw 97
yes:  db 'Prime$'
no:   db 'Not prime$'

start:
    mov ax, [n]
    cmp ax, 2
    jb not_prime
    mov cx, 2                    ; try every divisor from 2
    mov bx, ax
    shr bx, 1                    ; up to n / 2
check:
    cmp cx, bx
    ja is_prime
    mov ax, [n]
    xor dx, dx
    div cx
    test dx, dx
    jz not_prime
    inc cx
    jmp check
is_prime:
    mov dx, yes
    jmp print
not_prime:
    mov dx, no
print:
    mov ah, 0x09
    int 0x21
    mov ax, 0x4C00
    int 0x21
