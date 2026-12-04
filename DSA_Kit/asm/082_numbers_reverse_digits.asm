; KEYWORDS: reverse digits number divide remainder
; Task   : Digits of a number printed in reverse
; Build  : nasm -f bin 082_numbers_reverse_digits.asm -o 082_numbers_reverse_digits.com
; Run    : 082_numbers_reverse_digits.com
[org 0x100]
jmp start

n:    dw 12345
text: db 'Reversed = $'

start:
    mov ah, 0x09
    mov dx, text
    int 0x21
    mov ax, [n]
    mov bx, 10
reverse:
    xor dx, dx
    div bx                       ; DX = last digit
    push ax
    mov ah, 0x02
    add dl, '0'
    int 0x21
    pop ax
    test ax, ax
    jnz reverse
    mov ax, 0x4C00
    int 0x21
