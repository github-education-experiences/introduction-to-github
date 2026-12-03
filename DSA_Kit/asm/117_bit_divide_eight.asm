; KEYWORDS: divide by eight shr shift right
; Task   : A number divided by eight using SHR
; Build  : nasm -f bin 117_bit_divide_eight.asm -o 117_bit_divide_eight.com
; Run    : 117_bit_divide_eight.com
[org 0x100]
jmp start

value: dw 200
text:  db '200 / 8 = $'

start:
    mov ax, [value]
    mov cl, 3
    shr ax, cl                  ; each shift right halves the number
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
