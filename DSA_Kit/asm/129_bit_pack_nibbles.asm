; KEYWORDS: pack nibbles into byte shl or combine
; Task   : Two nibbles packed into one byte
; Build  : nasm -f bin 129_bit_pack_nibbles.asm -o 129_bit_pack_nibbles.com
; Run    : 129_bit_pack_nibbles.com
[org 0x100]
jmp start

high: dw 0x000A
low:  dw 0x0005
text: db 'Packed = $'

start:
    mov ax, [high]
    mov cl, 4
    shl ax, cl                  ; high nibble moves to the top
    or ax, [low]                ; low nibble fills the bottom
    push ax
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
