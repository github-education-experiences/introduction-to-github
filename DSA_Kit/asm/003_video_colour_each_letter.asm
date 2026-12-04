; KEYWORDS: display memory colour attribute each letter colours rainbow
; Task   : Each letter printed with a different colour
; Build  : nasm -f bin 003_video_colour_each_letter.asm -o 003_video_colour_each_letter.com
; Run    : 003_video_colour_each_letter.com
[org 0x100]
jmp start

msg:   db 'COLOURFUL', 0
pal:   db 0x0A, 0x0B, 0x0C, 0x0D, 0x0E, 0x0F, 0x04, 0x06, 0x02
index: db 0

start:
    mov ax, 0xB800
    mov es, ax
    xor di, di
    mov si, msg
next_char:
    lodsb
    cmp al, 0
    je done
    mov bl, [index]              ; pick the next colour
    xor bh, bh
    mov ah, [pal + bx]
    stosw
    inc byte [index]
    jmp next_char
done:
    mov ax, 0x4C00
    int 0x21
