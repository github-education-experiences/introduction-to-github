; KEYWORDS: factorial loop multiply number
; Task   : Factorial of a number with a loop
; Build  : nasm -f bin 070_numbers_factorial.asm -o 070_numbers_factorial.com
; Run    : 070_numbers_factorial.com
[org 0x100]
jmp start

n:    dw 6
text: db 'Factorial = $'

start:
    mov cx, [n]                  ; CX counts down from n
    mov ax, 1                    ; AX = running product
multiply:
    mul cx                       ; DX:AX = AX * CX
    loop multiply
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
