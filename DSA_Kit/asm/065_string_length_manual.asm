; KEYWORDS: string length manual loop count characters
; Task   : String length counted without string instructions
; Build  : nasm -f bin 065_string_length_manual.asm -o 065_string_length_manual.com
; Run    : 065_string_length_manual.com
[org 0x100]
jmp start

msg:  db 'COUNT MY CHARACTERS', 0
text: db 'Length = $'

start:
    mov si, msg
    xor cx, cx
next_char:
    cmp byte [si], 0
    je done
    inc si
    inc cx
    jmp next_char
done:
    push cx
    mov ah, 0x09
    mov dx, text
    int 0x21
    pop ax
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
