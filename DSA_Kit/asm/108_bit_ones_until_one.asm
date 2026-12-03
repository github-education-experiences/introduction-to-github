; KEYWORDS: count ones until ax is one iterations bx
; Task   : Count ones again and again until AX becomes one
; Build  : nasm -f bin 108_bit_ones_until_one.asm -o 108_bit_ones_until_one.com
; Run    : 108_bit_ones_until_one.com
[org 0x100]
jmp start

value: dw 0xC5A3
itext: db 'Iterations = $'
atext: db '  AX = $'

start:
    mov ax, [value]
    xor bx, bx                   ; BX counts the iterations
iterate:
    xor cx, cx                   ; CX counts the ones
    mov dx, ax
count_ones:
    test dx, dx
    jz counted
    shr dx, 1
    adc cx, 0
    jmp count_ones
counted:
    inc bx
    mov ax, cx                   ; the answer becomes the next input
    cmp ax, 1
    ja iterate
    push ax
    mov ah, 0x09
    mov dx, itext
    int 0x21
    mov ax, bx
    call print_num
    mov ah, 0x09
    mov dx, atext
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
