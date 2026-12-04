; KEYWORDS: count one bits rotate through carry rcl jnc
; Task   : Number of one bits counted through the carry flag
; Build  : nasm -f bin 112_bit_count_rotate.asm -o 112_bit_count_rotate.com
; Run    : 112_bit_count_rotate.com
[org 0x100]
jmp start

value: dw 0x00B7
text:  db 'Ones = $'

start:
    mov ax, [value]
    xor cx, cx
    mov dx, 16
count:
    rcl ax, 1                   ; the top bit drops into the carry
    jnc no_bit
    inc cx
no_bit:
    dec dx
    jnz count
    push cx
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
