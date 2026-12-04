; KEYWORDS: final banner clear screen print name wait key complete program
; Task   : Clear screen, print a banner, wait for a key
; Build  : nasm -f bin 100_final_banner.asm -o 100_final_banner.com
; Run    : 100_final_banner.com
[org 0x100]
jmp start

banner: db '*** ASSEMBLY LANGUAGE TEMPLATE ***', 13, 10
        db 'Press any key to finish', 13, 10, '$'

start:
    mov ax, 0x0003               ; text mode, clears the screen
    int 0x10
    mov ah, 0x09
    mov dx, banner
    int 0x21
    mov ah, 0x00                 ; wait for one key
    int 0x16
    mov ax, 0x4C00
    int 0x21
