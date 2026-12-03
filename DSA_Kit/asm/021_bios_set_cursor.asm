; KEYWORDS: set cursor position interrupt 10h row column
; Task   : Cursor moved to a chosen row and column
; Build  : nasm -f bin 021_bios_set_cursor.asm -o 021_bios_set_cursor.com
; Run    : 021_bios_set_cursor.com
[org 0x100]
jmp start

row: db 12
col: db 35

start:
    mov ah, 0x02                 ; set cursor position
    mov bh, 0                    ; page 0
    mov dh, [row]
    mov dl, [col]
    int 0x10
    mov ah, 0x09                 ; write the character where the cursor is
    mov al, 'X'
    mov bl, 0x0E
    mov cx, 1
    int 0x10
    mov ax, 0x4C00
    int 0x21
