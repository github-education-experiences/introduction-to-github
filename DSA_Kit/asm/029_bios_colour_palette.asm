; KEYWORDS: palette colours bands graphics mode 13h stripes
; Task   : Colour bands drawn in graphics mode
; Build  : nasm -f bin 029_bios_colour_palette.asm -o 029_bios_colour_palette.com
; Run    : 029_bios_colour_palette.com
[org 0x100]
jmp start

start:
    mov ax, 0x0013
    int 0x10
    mov bl, 1                    ; colour number
    xor dx, dx                   ; DX = row
band_loop:
    mov cx, 0                    ; CX = column
pixel_loop:
    mov ah, 0x0C
    mov al, bl
    int 0x10
    inc cx
    cmp cx, 320
    jb pixel_loop
    inc dx
    cmp dx, 200
    jae done
    mov ax, dx
    and ax, 0x0020               ; change colour every 32 rows
    jz band_loop
    inc bl
    cmp bl, 16
    jb band_loop
    mov bl, 1
    jmp band_loop
done:
    mov ah, 0x00
    int 0x16
    mov ax, 0x0003
    int 0x10
    mov ax, 0x4C00
    int 0x21
