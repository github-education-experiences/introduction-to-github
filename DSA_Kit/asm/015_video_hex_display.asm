; KEYWORDS: display memory hexadecimal hex number digits video
; Task   : A word printed as four hexadecimal digits
; Build  : nasm -f bin 015_video_hex_display.asm -o 015_video_hex_display.com
; Run    : 015_video_hex_display.com
[org 0x100]
jmp start

value: dw 0xBEEF
hexchars: db '0123456789ABCDEF'

start:
    mov ax, 0xB800
    mov es, ax
    xor di, di
    mov bx, [value]
    mov cx, 4                    ; four nibbles
next_digit:
    rol bx, 4                    ; bring the top nibble to the bottom
    mov ax, bx
    and ax, 0x000F
    mov si, hexchars
    add si, ax
    mov al, [si]
    mov ah, 0x0A
    stosw
    loop next_digit
    mov ax, 0x4C00
    int 0x21
