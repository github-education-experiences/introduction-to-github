; KEYWORDS: copy words movsw array word block
; Task   : Array of words copied with MOVSW
; Build  : nasm -f bin 062_string_copy_words.asm -o 062_string_copy_words.com
; Run    : 062_string_copy_words.com
[org 0x100]
jmp start

src: dw 10, 20, 30, 40, 50
dst: dw 0, 0, 0, 0, 0

start:
    mov ax, ds
    mov es, ax
    mov si, src
    mov di, dst
    mov cx, 5                    ; five words
    cld
    rep movsw                    ; copy CX words (2 bytes each)
    mov ax, [dst + 8]            ; the last word that arrived
    call print_num
    mov ax, 0x4C00
    int 0x21

print_num:
    push ax
    push bx
    push cx
    push dx
    mov bx, 10
    xor cx, cx
divide:
    xor dx, dx
    div bx
    push dx
    inc cx
    test ax, ax
    jnz divide
show:
    pop dx
    add dl, '0'
    mov ah, 0x02
    int 0x21
    loop show
    pop dx
    pop cx
    pop bx
    pop ax
    ret
