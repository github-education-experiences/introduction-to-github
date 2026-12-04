; KEYWORDS: pixel graphics mode 13h interrupt 10h draw
; Task   : Single pixel drawn in 320x200 graphics mode
; Build  : nasm -f bin 026_bios_pixel_mode13.asm -o 026_bios_pixel_mode13.com
; Run    : 026_bios_pixel_mode13.com
[org 0x100]
jmp start

start:
    mov ax, 0x0013               ; 320x200, 256 colours
    int 0x10
    mov ah, 0x0C                 ; write a pixel
    mov al, 0x0F                 ; colour 15 (white)
    mov cx, 160                  ; X
    mov dx, 100                  ; Y
    int 0x10
    mov ah, 0x00                 ; wait for a key before closing the mode
    int 0x16
    mov ax, 0x0003               ; back to text mode
    int 0x10
    mov ax, 0x4C00
    int 0x21
