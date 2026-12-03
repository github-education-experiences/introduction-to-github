; KEYWORDS: find character position string search index
; Task   : Position of a character inside a string
; Build  : nasm -f bin 055_string_find_char.asm -o 055_string_find_char.com
; Run    : 055_string_find_char.com
[org 0x100]
jmp start

msg:   db 'COMPUTER', 0
want:  db 'P'
text:  db 'Position (0 based) = $'
none:  db 'Character not found$'

start:
    mov si, msg
    mov bl, [want]
    xor cx, cx                   ; CX = position
search:
    mov al, [si]
    cmp al, 0
    je not_found
    cmp al, bl
    je found
    inc si
    inc cx
    jmp search
not_found:
    mov ah, 0x09
    mov dx, none
    int 0x21
    jmp done
found:
    push cx
    mov ah, 0x09
    mov dx, text
    int 0x21
    pop ax
    call print_num
done:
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
