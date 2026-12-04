; KEYWORDS: clear screen scroll window interrupt 10h ah 06
; Task   : Screen cleared with the scroll window service
; Build  : nasm -f bin 025_bios_clear_scroll.asm -o 025_bios_clear_scroll.com
; Run    : 025_bios_clear_scroll.com
[org 0x100]
jmp start

start:
    mov ax, 0x0600               ; AH = 06h scroll up, AL = 00h blank the window
    mov bh, 0x1E                 ; blank cells become yellow on blue
    xor cx, cx                   ; top left  row 0, column 0
    mov dx, 0x184F               ; bottom right row 24, column 79
    int 0x10
    mov ax, 0x0200               ; cursor back to the top left
    xor dx, dx
    int 0x10
    mov ax, 0x4C00
    int 0x21
