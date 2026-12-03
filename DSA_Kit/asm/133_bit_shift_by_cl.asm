; KEYWORDS: shift by cl count shl variable number
; Task   : One shifted by every count from 0 to 4
; Build  : nasm -f bin 133_bit_shift_by_cl.asm -o 133_bit_shift_by_cl.com
; Run    : 133_bit_shift_by_cl.com
[org 0x100]
jmp start

text: db 'One shifted by CL = $'
gap:  db ' $'

start:
    mov ah, 0x09
    mov dx, text
    int 0x21
    xor cl, cl                  ; CL = the shift count
next_shift:
    mov ax, 1
    shl ax, cl                  ; 1 shifted left by CL
    push cx
    call print_num
    mov ah, 0x09
    mov dx, gap
    int 0x21
    pop cx
    inc cl
    cmp cl, 5
    jb next_shift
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
