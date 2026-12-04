; KEYWORDS: menu choice keyboard interrupt 16h options select
; Task   : Menu that acts on the number key pressed
; Build  : nasm -f bin 041_keyboard_menu.asm -o 041_keyboard_menu.com
; Run    : 041_keyboard_menu.com
[org 0x100]
jmp start

menu:  db 13, 10, '1 - say hello', 13, 10, '2 - say bye', 13, 10, '3 - exit', 13, 10, '$'
hello: db 13, 10, 'HELLO$'
bye:   db 13, 10, 'BYE$'

start:
    mov ah, 0x09
    mov dx, menu
    int 0x21
    mov ah, 0x00
    int 0x16
    cmp al, '1'
    je say_hello
    cmp al, '2'
    je say_bye
    cmp al, '3'
    je done
    jmp start
say_hello:
    mov dx, hello
    jmp print
say_bye:
    mov dx, bye
print:
    mov ah, 0x09
    int 0x21
done:
    mov ax, 0x4C00
    int 0x21
