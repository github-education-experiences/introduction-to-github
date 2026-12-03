; KEYWORDS: hello world interrupt 10h bios print string simple
; Task   : Hello World through the keyboard/video services
; Build  : nasm -f bin 033_bios_hello_int10.asm -o 033_bios_hello_int10.com
; Run    : 033_bios_hello_int10.com
[org 0x100]
jmp start

msg: db 'HELLO WORLD (BIOS)'
len: equ $ - msg

start:
    mov ax, 0x0003
    int 0x10
    mov bp, msg
    mov cx, len
    mov dx, 0x0825
    mov bx, 0x000F
    mov ax, 0x1300
    int 0x10
    mov ah, 0x02                 ; put the cursor under the message
    mov bh, 0
    mov dx, 0x0A00
    int 0x10
    mov ax, 0x4C00
    int 0x21
