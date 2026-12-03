; KEYWORDS: reverse string in place swap two pointers
; Task   : String reversed inside its own buffer
; Build  : nasm -f bin 063_string_reverse_in_place.asm -o 063_string_reverse_in_place.com
; Run    : 063_string_reverse_in_place.com
[org 0x100]
jmp start

msg: db 'REVERSE ME', 0

start:
    mov si, msg
    xor cx, cx
find_end:
    cmp byte [si], 0
    je have_end
    inc si
    inc cx
    jmp find_end
have_end:
    dec si
    mov di, msg
reverse:
    cmp di, si
    jae done
    mov al, [di]
    mov bl, [si]
    mov [di], bl
    mov [si], al
    inc di
    dec si
    jmp reverse
done:
    mov di, msg
    xor cx, cx
add_end:
    cmp byte [di], 0
    je print
    inc di
    jmp add_end
print:
    mov byte [di], '$'
    mov ah, 0x09
    mov dx, msg
    int 0x21
    mov ax, 0x4C00
    int 0x21
