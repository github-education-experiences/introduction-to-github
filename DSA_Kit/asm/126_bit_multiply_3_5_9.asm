; KEYWORDS: multiply by 3 5 9 shifts add small constants
; Task   : Multiplying by 3, 5 and 9 with shifts and adds
; Build  : nasm -f bin 126_bit_multiply_3_5_9.asm -o 126_bit_multiply_3_5_9.com
; Run    : 126_bit_multiply_3_5_9.com
[org 0x100]
jmp start

value: dw 21
text:  db 'x3 x5 x9 = $'
gap:   db ' $'

start:
    mov ah, 0x09
    mov dx, text
    int 0x21

    mov ax, [value]             ; 3x = 2x + x
    mov bx, ax
    shl bx, 1
    add bx, ax
    mov ax, bx
    call print_num
    mov ah, 0x09
    mov dx, gap
    int 0x21

    mov ax, [value]             ; 5x = 4x + x
    mov bx, ax
    mov cl, 2
    shl bx, cl
    add bx, ax
    mov ax, bx
    call print_num
    mov ah, 0x09
    mov dx, gap
    int 0x21

    mov ax, [value]             ; 9x = 8x + x
    mov bx, ax
    mov cl, 3
    shl bx, cl
    add bx, ax
    mov ax, bx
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
