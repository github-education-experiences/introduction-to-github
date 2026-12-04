; KEYWORDS: count vowels string loop letters aeiou
; Task   : Count the vowels in a sentence
; Build  : nasm -f bin 056_string_count_vowels.asm -o 056_string_count_vowels.com
; Run    : 056_string_count_vowels.com
[org 0x100]
jmp start

msg:  db 'COMPUTER ARCHITECTURE AND ASSEMBLY LANGUAGE', 0
text: db 'Vowels = $'

start:
    mov si, msg
    xor bl, bl                   ; BL = vowel count
next_char:
    lodsb
    cmp al, 0
    je done
    mov ah, al
    and ah, 0xDF                 ; upper case: clear bit 5
    cmp ah, 'A'
    je vowel
    cmp ah, 'E'
    je vowel
    cmp ah, 'I'
    je vowel
    cmp ah, 'O'
    je vowel
    cmp ah, 'U'
    je vowel
    jmp next_char
vowel:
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
