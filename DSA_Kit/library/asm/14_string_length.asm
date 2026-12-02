; KEYWORDS: string length 8086 assembly dosbox count characters without library
; Program : find the length of a string by scanning until the '$' terminator.
; Build   : nasm -f bin string_length.asm -o strlen.com
; Run     : DOSBox -> strlen.com
; Expected output:
;   String: ASSEMBLY LANGUAGE
;   Length: 17

org 100h

section .data
text        db "ASSEMBLY LANGUAGE", "$"
labelmsg    db "String: $"
lengthmsg   db 13, 10, "Length: $"
newline     db 13, 10, "$"

section .text
start:
    mov ah, 09h
    mov dx, labelmsg
    int 21h
    mov ah, 09h
    mov dx, text
    int 21h

    mov si, text
    xor cx, cx
count_loop:
    cmp byte [si], '$'
    je count_done
    inc cx
    inc si
    jmp count_loop
count_done:
    mov [length], cx

    mov ah, 09h
    mov dx, lengthmsg
    int 21h
    mov ax, [length]
    call print_number
    mov ah, 09h
    mov dx, newline
    int 21h

    mov ah, 08h
    int 21h
    mov ax, 4C00h
    int 21h

print_number:
    push ax
    push bx
    push cx
    push dx
    mov cx, 0
    mov bx, 10
.divide:
    xor dx, dx
    div bx
    push dx
    inc cx
    test ax, ax
    jnz .divide
.print:
    pop dx
    add dl, '0'
    mov ah, 02h
    int 21h
    loop .print
    pop dx
    pop cx
    pop bx
    pop ax
    ret

section .bss
length resw 1
