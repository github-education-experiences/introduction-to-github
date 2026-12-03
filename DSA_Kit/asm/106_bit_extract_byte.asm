; KEYWORDS: copy byte starting bit number buffer split across two bytes
; Task   : Byte copied out of a buffer starting at any bit number
; Build  : nasm -f bin 106_bit_extract_byte.asm -o 106_bit_extract_byte.com
; Run    : 106_bit_extract_byte.com
[org 0x100]
jmp start

buffer: db 0x11, 0x22, 0x33, 0x44, 0x55, 0x66, 0x77, 0x88
bitnum: dw 13                    ; bit 13 of the buffer
text:   db 'Byte = $'

start:
    mov ax, [bitnum]
    mov bl, 8
    div bl                       ; AL = byte number, AH = bit inside it
    xor bh, bh
    mov bl, al
    mov cl, ah                   ; CL = how far to shift
    mov si, buffer
    add si, bx                   ; the bits may straddle two bytes
    mov ax, [si]                 ; read the pair
    shr ax, cl                   ; bring the wanted bit down to bit 0
    and ax, 0x00FF               ; keep exactly one byte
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
