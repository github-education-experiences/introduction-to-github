; KEYWORDS: uppercase convert typed letters keyboard interrupt 16h
; Task   : Typed letters converted to capitals on the screen
; Build  : nasm -f bin 043_keyboard_uppercase.asm -o 043_keyboard_uppercase.com
; Run    : 043_keyboard_uppercase.com
[org 0x100]
jmp start

start:
next_key:
    mov ah, 0x00
    int 0x16
    cmp al, 27
    je done
    cmp al, 'a'
    jb show
    cmp al, 'z'
    ja show
    sub al, 32                   ; lower case -> upper case
show:
    mov dl, al
    mov ah, 0x02
    int 0x21
    jmp next_key
done:
    mov ax, 0x4C00
    int 0x21
