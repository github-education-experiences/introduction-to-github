; KEYWORDS: print character dos interrupt 21h service 02 char
; Task   : One character printed with DOS service 02h
; Build  : nasm -f bin 046_dos_print_char.asm -o 046_dos_print_char.com
; Run    : 046_dos_print_char.com
[org 0x100]
jmp start

start:
    mov ah, 0x02                 ; DOS: print one character in DL
    mov dl, 'A'
    int 0x21
    mov dl, 'B'
    int 0x21
    mov dl, 'C'
    int 0x21
    mov ax, 0x4C00
    int 0x21
