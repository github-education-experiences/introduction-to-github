; KEYWORDS: display memory vertical text column video
; Task   : Word written straight down one column
; Build  : nasm -f bin 007_video_vertical_text.asm -o 007_video_vertical_text.com
; Run    : 007_video_vertical_text.com
[org 0x100]
jmp start

msg: db 'VERTICAL', 0

start:
    mov ax, 0xB800
    mov es, ax
    mov si, msg
    mov di, 80                   ; column 40, row 0
    mov ah, 0x0B
next_char:
    lodsb
    cmp al, 0
    je done
    stosw
    add di, 158                  ; skip to the same column one row lower
    jmp next_char
done:
    mov ax, 0x4C00
    int 0x21
