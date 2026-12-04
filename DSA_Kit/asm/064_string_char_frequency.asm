; KEYWORDS: frequency character count string occurrences
; Task   : How many times a letter appears in a string
; Build  : nasm -f bin 064_string_char_frequency.asm -o 064_string_char_frequency.com
; Run    : 064_string_char_frequency.com
[org 0x100]
jmp start

msg:  db 'ASSEMBLY ASSIGNMENT', 0
want: db 'S'
text: db 'Count = $'

start:
    mov si, msg
    mov dl, [want]
    xor bl, bl
next_char:
    lodsb
    cmp al, 0
    je done
    cmp al, dl
    jne next_char
    inc bl
    jmp next_char
done:
    mov ah, 0x09
    mov dx, text
    int 0x21
    xor bh, bh
    mov ax, bx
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
