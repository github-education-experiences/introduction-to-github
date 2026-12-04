; KEYWORDS: line pixels graphics mode 13h loop draw
; Task   : Straight line of pixels drawn in mode 13h
; Build  : nasm -f bin 027_bios_line_mode13.asm -o 027_bios_line_mode13.com
; Run    : 027_bios_line_mode13.com
[org 0x100]
jmp start

start:
    mov ax, 0x0013
    int 0x10
    mov cx, 100                  ; first X
draw:
    mov ah, 0x0C
    mov al, 0x0A                 ; green
    mov dx, 100                  ; constant Y
    int 0x10
    inc cx
    cmp cx, 220
    jbe draw
    mov ah, 0x00
    int 0x16
    mov ax, 0x0003
    int 0x10
    mov ax, 0x4C00
    int 0x21
