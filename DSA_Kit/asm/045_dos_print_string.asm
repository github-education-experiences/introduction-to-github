; KEYWORDS: print string dos interrupt 21h service 09 dollar terminated
; Task   : Message printed with DOS service 09h
; Build  : nasm -f bin 045_dos_print_string.asm -o 045_dos_print_string.com
; Run    : 045_dos_print_string.com
[org 0x100]
jmp start

msg: db 'PRINTED WITH INT 21h, SERVICE 09h', 13, 10, '$'

start:
    mov ah, 0x09                 ; DOS: print a $-terminated string
    mov dx, msg
    int 0x21
    mov ax, 0x4C00
    int 0x21
