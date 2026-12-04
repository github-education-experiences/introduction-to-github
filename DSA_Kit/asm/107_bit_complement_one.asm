; KEYWORDS: complement corresponding bit ax 0 to 15 xor mask
; Task   : Complement the bit of BX whose number is in AX
; Build  : nasm -f bin 107_bit_complement_one.asm -o 107_bit_complement_one.com
; Run    : 107_bit_complement_one.com
[org 0x100]
jmp start

which: dw 6
value: dw 0x0000
text:  db 'BX = $'

start:
    mov bx, [value]
    mov ax, [which]
    mov cl, al                   ; shift count
    mov dx, 1
    shl dx, cl                   ; DX = mask for that bit
    xor bx, dx                   ; complement it
    push bx
    mov ah, 0x09
    mov dx, text
    int 0x21
    pop ax
    call print_hex
    mov ax, 0x4C00
    int 0x21

print_hex:                       ; AX printed as four hex digits
    push ax
    push bx
    push cx
    push dx
    mov bx, ax
    mov cx, 4
hex_digit:
    rol bx, 4
    mov dl, bl
    and dl, 0x0F
    add dl, '0'
    cmp dl, '9'
    jbe hex_show
    add dl, 7
hex_show:
    mov ah, 0x02
    int 0x21
    loop hex_digit
    pop dx
    pop cx
    pop bx
    pop ax
    ret
