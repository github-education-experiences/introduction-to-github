; KEYWORDS: count even odd numbers array test bit
; Task   : Count even and odd numbers in an array
; Build  : nasm -f bin 081_array_even_odd.asm -o 081_array_even_odd.com
; Run    : 081_array_even_odd.com
[org 0x100]
jmp start

data:  dw 10, 25, 7, 88, 42, 3
count: dw 6
etext: db 'Even = $'
otext: db ' Odd = $'

start:
    mov si, data
    mov cx, [count]
    xor bl, bl                   ; BL = even count
    xor bh, bh                   ; BH = odd count
next:
    mov ax, [si]
    test ax, 1                   ; lowest bit = odd
    jz is_even
    inc bh
    jmp step
is_even:
    inc bl
step:
    add si, 2
    loop next
    mov ah, 0x09
    mov dx, etext
    int 0x21
    xor ah, ah
    mov al, bl
    call print_num
    mov ah, 0x09
    mov dx, otext
    int 0x21
    xor ah, ah
    mov al, bh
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
