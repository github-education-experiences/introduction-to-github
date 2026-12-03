; KEYWORDS: count one bits array bytes total
; Task   : One bits counted across a whole array of bytes
; Build  : nasm -f bin 134_bit_count_array.asm -o 134_bit_count_array.com
; Run    : 134_bit_count_array.com
[org 0x100]
jmp start

data:  db 0x0F, 0xF0, 0xAA
count: dw 3
text:  db 'Total one bits = $'

start:
    mov si, data
    mov cx, [count]
    xor bx, bx                  ; BX = running total
byte_loop:
    mov al, [si]
    xor dx, dx
bit_loop:
    test al, al
    jz byte_done
    shr al, 1
    adc dx, 0
    jmp bit_loop
byte_done:
    add bx, dx
    inc si
    loop byte_loop
    push bx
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
