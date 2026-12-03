; KEYWORDS: multiply by ten shifts add instead of mul
; Task   : A number multiplied by ten using only shifts
; Build  : nasm -f bin 116_bit_multiply_ten.asm -o 116_bit_multiply_ten.com
; Run    : 116_bit_multiply_ten.com
[org 0x100]
jmp start

value: dw 37
text:  db '37 x 10 = $'

start:
    mov ax, [value]
    mov bx, ax
    shl bx, 3                   ; 8 times
    shl ax, 1                   ; 2 times
    add ax, bx                  ; 8 + 2 = 10 times
    push ax
    mov ah, 0x09
    mov dx, text
    int 0x21
    pop ax
    call print_num
    mov ax, 0x4C00
    int 0x21

print_num:                       ; AX = number, prints decimal
    push ax
    push bx
    push cx
    push dx
    mov bx, 10
    xor cx, cx
divide:
    xor dx, dx
    div bx
    push dx
    inc cx
    test ax, ax
    jnz divide
show:
    pop dx
    add dl, '0'
    mov ah, 0x02
    int 0x21
    loop show
    pop dx
    pop cx
    pop bx
    pop ax
    ret
