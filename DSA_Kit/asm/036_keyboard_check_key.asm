; KEYWORDS: keyboard check key non blocking interrupt 16h status
; Task   : Check whether a key is waiting, without waiting
; Build  : nasm -f bin 036_keyboard_check_key.asm -o 036_keyboard_check_key.com
; Run    : 036_keyboard_check_key.com
[org 0x100]
jmp start

yesmsg: db 'A key is waiting$'
nomsg:  db 'No key pressed$'

start:
    mov ah, 0x01                 ; BIOS: key ready? ZF = 1 means no
    int 0x16
    jz nothing
    mov dx, yesmsg
    jmp print
nothing:
    mov dx, nomsg
print:
    mov ah, 0x09
    int 0x21
    mov ax, 0x4C00
    int 0x21
