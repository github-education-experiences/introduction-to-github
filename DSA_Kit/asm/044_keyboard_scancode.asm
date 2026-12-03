; KEYWORDS: scan code hex keyboard interrupt 16h key code
; Task   : Print the scan code of the key pressed, in hex
; Build  : nasm -f bin 044_keyboard_scancode.asm -o 044_keyboard_scancode.com
; Run    : 044_keyboard_scancode.com
[org 0x100]
jmp start

hexchars: db '0123456789ABCDEF'

start:
    mov ah, 0x00                 ; AH = scan code
    int 0x16
    mov bl, ah
    mov dl, ' '
    mov ah, 0x02
    int 0x21
    mov cx, 2                    ; two hex digits
next_digit:
    rol bl, 4
    mov al, bl
    and al, 0x0F
    mov ah, 0
    mov si, ax
    mov dl, [hexchars + si]
    push ax
    mov ah, 0x02
    int 0x21
    pop ax
    loop next_digit
    mov ax, 0x4C00
    int 0x21
