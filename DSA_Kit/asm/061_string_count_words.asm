; KEYWORDS: count words string spaces sentence
; Task   : Count the words in a sentence
; Build  : nasm -f bin 061_string_count_words.asm -o 061_string_count_words.com
; Run    : 061_string_count_words.com
[org 0x100]
jmp start

msg:  db 'COMPUTER ARCHITECTURE AND ASSEMBLY LANGUAGE', 0
text: db 'Words = $'

start:
    mov si, msg
    xor bl, bl                   ; word count
    mov al, [si]
    cmp al, 0
    je done
    inc bl                       ; the sentence starts with a word
next_char:
    lodsb
    cmp al, 0
    je done
    cmp al, ' '
    jne next_char
    inc bl                       ; a space starts the next word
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
