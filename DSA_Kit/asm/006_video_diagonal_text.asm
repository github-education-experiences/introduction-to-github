; KEYWORDS: display memory diagonal text video position
; Task   : Word written down the diagonal of the screen
; Build  : nasm -f bin 006_video_diagonal_text.asm -o 006_video_diagonal_text.com
; Run    : 006_video_diagonal_text.com
[org 0x100]
jmp start

msg: db 'DIAGONAL', 0

start:
    mov ax, 0xB800
    mov es, ax
    mov si, msg
    xor di, di
    mov ah, 0x0A
next_char:
    lodsb
    cmp al, 0
    je done
    stosw                        ; one character
    add di, 160                  ; next row, one column further right
    jmp next_char
done:
    mov ax, 0x4C00
    int 0x21
