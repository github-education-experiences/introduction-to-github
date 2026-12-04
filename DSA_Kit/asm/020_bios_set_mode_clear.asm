; KEYWORDS: set video mode clear screen interrupt 10h mode 3
; Task   : Set 80x25 text mode, which clears the screen
; Build  : nasm -f bin 020_bios_set_mode_clear.asm -o 020_bios_set_mode_clear.com
; Run    : 020_bios_set_mode_clear.com
[org 0x100]
jmp start

start:
    mov ax, 0x0003               ; AH = 00h, AL = 03h  (80x25 colour text)
    int 0x10                     ; this also clears the screen
    mov ax, 0x1301               ; write string, move the cursor after it
    mov bx, 0x0007
    mov cx, 14
    mov dx, 0x0000
    mov bp, msg
    push cs
    pop es                       ; ES = CS, the string is in this segment
    int 0x10
    mov ax, 0x4C00
    int 0x21

msg: db 'CLEAN SCREEN!'
