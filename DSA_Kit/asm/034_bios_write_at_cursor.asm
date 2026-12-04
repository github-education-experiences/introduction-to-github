; KEYWORDS: write character cursor interrupt 10h service 0a
; Task   : Character written at the cursor, then cursor moved
; Build  : nasm -f bin 034_bios_write_at_cursor.asm -o 034_bios_write_at_cursor.com
; Run    : 034_bios_write_at_cursor.com
[org 0x100]
jmp start

start:
    mov ah, 0x02
    mov bh, 0
    mov dh, 15
    mov dl, 10
    int 0x10
    mov ah, 0x0A                 ; write one character at the cursor
    mov al, '#'
    mov bh, 0
    mov cx, 5                    ; this many characters
    int 0x10
    mov ax, 0x4C00
    int 0x21
