; KEYWORDS: teletype output character interrupt 10h cursor moves
; Task   : Characters printed one by one with service 0Eh
; Build  : nasm -f bin 024_bios_teletype.asm -o 024_bios_teletype.com
; Run    : 024_bios_teletype.com
[org 0x100]
jmp start

msg: db 'TELE TYPE OUTPUT', 0

start:
    mov si, msg
next_char:
    lodsb
    cmp al, 0
    je done
    mov ah, 0x0E                 ; teletype: prints at the cursor, moves it
    mov bx, 0x0007
    int 0x10
    jmp next_char
done:
    mov ax, 0x4C00
    int 0x21
