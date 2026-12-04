; KEYWORDS: display memory ascii table characters codes video
; Task   : Printable ASCII characters with their code
; Build  : nasm -f bin 018_video_ascii_table.asm -o 018_video_ascii_table.com
; Run    : 018_video_ascii_table.com
[org 0x100]
jmp start

start:
    mov ax, 0xB800
    mov es, ax
    xor di, di
    mov al, 32                   ; first printable character
    mov cx, 80                   ; one row of them
next_char:
    mov ah, 0x0E
    stosw
    inc al
    loop next_char
    mov ax, 0x4C00
    int 0x21
