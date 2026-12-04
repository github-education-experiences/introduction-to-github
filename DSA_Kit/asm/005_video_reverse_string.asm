; KEYWORDS: display memory reverse string backwards video
; Task   : String printed backwards on the screen
; Build  : nasm -f bin 005_video_reverse_string.asm -o 005_video_reverse_string.com
; Run    : 005_video_reverse_string.com
[org 0x100]
jmp start

msg: db 'ASSEMBLY', 0

start:
    mov ax, 0xB800
    mov es, ax
    xor di, di
    mov si, msg
    xor cx, cx                   ; CX = length
count:
    cmp byte [si], 0
    je show
    inc cx
    inc si
    jmp count
show:
    dec si                       ; SI now points at the last character
    mov ah, 0x0F
next_char:
    mov al, [si]
    stosw
    dec si
    loop next_char
    mov ax, 0x4C00
    int 0x21
