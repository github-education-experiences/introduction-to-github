; KEYWORDS: rainbow colours interrupt 10h repeated text attributes
; Task   : Same string printed in eight different colours
; Build  : nasm -f bin 032_bios_rainbow_text.asm -o 032_bios_rainbow_text.com
; Run    : 032_bios_rainbow_text.com
[org 0x100]
jmp start

msg: db 'RAINBOW'
len: equ $ - msg
pal: db 0x0C, 0x0E, 0x0A, 0x0B, 0x09, 0x0D, 0x0F, 0x0C

start:
    push ds
    pop es                       ; ES:BP must point at the string
    xor si, si                   ; SI counts rows
row_loop:
    mov bp, msg
    mov cx, len
    mov dx, si
    shl dx, 8
    add dx, 0x20                 ; row = SI, column 32
    mov bl, [pal + si]
    mov bh, 0
    mov ax, 0x1301
    int 0x10
    inc si
    cmp si, 8
    jb row_loop
    mov ax, 0x4C00
    int 0x21
