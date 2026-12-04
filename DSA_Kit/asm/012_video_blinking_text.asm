; KEYWORDS: display memory blinking text blink attribute video
; Task   : Blinking text using the attribute blink bit
; Build  : nasm -f bin 012_video_blinking_text.asm -o 012_video_blinking_text.com
; Run    : 012_video_blinking_text.com
[org 0x100]
jmp start

msg: db 'BLINKING MESSAGE', 0

start:
    mov ax, 0xB800
    mov es, ax
    mov si, msg
    mov di, 160 * 10 + 60        ; row 10, column 30
    mov ah, 0x8E                 ; 0x80 = blink, 0x0E = yellow
next_char:
    lodsb
    cmp al, 0
    je done
    stosw
    jmp next_char
done:
    mov ax, 0x4C00
    int 0x21
