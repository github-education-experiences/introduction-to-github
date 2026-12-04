; KEYWORDS: binary to bcd conversion divide by ten packed
; Task   : A binary number turned into packed BCD
; Build  : nasm -f bin 132_bit_binary_to_bcd.asm -o 132_bit_binary_to_bcd.com
; Run    : 132_bit_binary_to_bcd.com
[org 0x100]
jmp start

value: dw 27
text:  db 'Packed BCD = $'

start:
    mov ax, [value]
    mov bl, 10
    div bl                      ; AL = tens, AH = units
    mov cl, 4
    shl al, cl                  ; tens move to the top nibble
    or al, ah                   ; units go in the bottom nibble
    xor ah, ah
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
