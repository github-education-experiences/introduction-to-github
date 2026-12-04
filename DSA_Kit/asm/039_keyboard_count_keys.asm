; KEYWORDS: count keys until escape counter interrupt 16h keyboard
; Task   : Count how many keys are pressed before Escape
; Build  : nasm -f bin 039_keyboard_count_keys.asm -o 039_keyboard_count_keys.com
; Run    : 039_keyboard_count_keys.com
[org 0x100]
jmp start

msg: db 'Keys pressed: $'

start:
    xor bl, bl                   ; BL = counter
next_key:
    mov ah, 0x00
    int 0x16
    cmp al, 27
    je done
    inc bl
    jmp next_key
done:
    mov ah, 0x09
    mov dx, msg
    int 0x21
    xor bh, bh
    mov ax, bx                   ; AX = counter for print_num
    call print_num
    mov ax, 0x4C00
    int 0x21

print_num:                       ; AX = number, prints it in decimal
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
