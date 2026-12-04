; KEYWORDS: scroll window interrupt 10h lines text window
; Task   : Lines printed, then the window scrolled up
; Build  : nasm -f bin 030_bios_scroll_window.asm -o 030_bios_scroll_window.com
; Run    : 030_bios_scroll_window.com
[org 0x100]
jmp start

lines: db 'LINE ONE', 13, 10, 'LINE TWO', 13, 10, 'LINE THREE', 13, 10, '$'
msg:   db 'Now the window scrolls up by one line', 13, 10, '$'

start:
    mov ah, 0x09
    mov dx, lines
    int 0x21
    mov ah, 0x06                 ; scroll the window up by one line
    mov al, 1
    mov bh, 0x07
    mov cx, 0x0000               ; top left  row 0, col 0
    mov dx, 0x0A4F               ; bottom right row 10, col 79
    int 0x10
    mov ah, 0x09
    mov dx, msg
    int 0x21
    mov ax, 0x4C00
    int 0x21
