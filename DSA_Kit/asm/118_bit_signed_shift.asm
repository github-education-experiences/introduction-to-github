; KEYWORDS: signed shift sar shr negative number difference
; Task   : SHR and SAR on the same negative number
; Build  : nasm -f bin 118_bit_signed_shift.asm -o 118_bit_signed_shift.com
; Run    : 118_bit_signed_shift.com
[org 0x100]
jmp start

value: dw 0xFFF0                ; -16 in two's complement
stext: db 'SHR = $'
atext: db '  SAR = $'

start:
    mov ax, [value]
    mov cl, 4
    shr ax, cl                  ; fills with zeros
    push ax
    mov ah, 0x09
    mov dx, stext
    int 0x21
    pop ax
    call print_hex
    mov ah, 0x09
    mov dx, atext
    int 0x21
    mov ax, [value]
    sar ax, cl                  ; keeps the sign, fills with ones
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
