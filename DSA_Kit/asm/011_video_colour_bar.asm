; KEYWORDS: display memory colour bar palette attributes video
; Task   : Colour bar across the top of the screen
; Build  : nasm -f bin 011_video_colour_bar.asm -o 011_video_colour_bar.com
; Run    : 011_video_colour_bar.com
[org 0x100]
jmp start

start:
    mov ax, 0xB800
    mov es, ax
    xor di, di
    mov bl, 0                    ; background colour 0..15
next_block:
    mov ah, bl
    shl ah, 4                    ; background goes in the high nibble
    or ah, 0x0F                  ; bright white character
    mov cx, 5                    ; 5 cells per colour = 80 columns
inner:
    mov al, ' '
    stosw
    loop inner
    inc bl
    cmp bl, 16
    jb next_block
    mov ax, 0x4C00
    int 0x21
