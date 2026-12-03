; KEYWORDS: write character attribute interrupt 10h colour char
; Task   : Character written with INT 10h and an attribute
; Build  : nasm -f bin 023_bios_write_char_attribute.asm -o 023_bios_write_char_attribute.com
; Run    : 023_bios_write_char_attribute.com
[org 0x100]
jmp start

start:
    mov ah, 0x09                 ; write char + attribute, cursor unchanged
    mov al, '*'
    mov bh, 0
    mov bl, 0x4E                 ; yellow on red
    mov cx, 10                   ; ten copies of it
    int 0x10
    mov ah, 0x02                 ; move the cursor below the stars
    mov bh, 0
    mov dh, 2
    mov dl, 0
    int 0x10
    mov ax, 0x4C00
    int 0x21
