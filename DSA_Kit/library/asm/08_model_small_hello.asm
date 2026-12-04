; KEYWORDS: model small hello world 8086 assembly dosbox data segment code segment stack full program
; Program : classic .model small program with data, code and stack segments.
; Build   : nasm -f obj small_hello.asm -o small_hello.obj
;           link16 small_hello.obj, small_hello.exe     (or use masm/tasm link)
; Simpler : nasm -f bin small_hello.asm -o small_hello.com  (ORG 100h variant below)
; Run     : DOSBox -> small_hello.exe
; Expected output:
;   Hello from .model small
;   Data segment value = 42

.model small
.stack 100h

.data
message     db "Hello from .model small", 13, 10, "$"
valuemsg    db "Data segment value = ", "$"
value       db 42
newline     db 13, 10, "$"

.code
main proc
    mov ax, @data
    mov ds, ax

    mov ah, 09h
    lea dx, message
    int 21h

    mov ah, 09h
    lea dx, valuemsg
    int 21h

    mov al, value
    xor ah, ah
    call print_number

    mov ah, 09h
    lea dx, newline
    int 21h

    mov ah, 4Ch
    mov al, 0
    int 21h
main endp

print_number proc
    push ax
    push bx
    push cx
    push dx
    mov cx, 0
    mov bx, 10
divide:
    xor dx, dx
    div bx
    push dx
    inc cx
    test ax, ax
    jnz divide
print_digit:
    pop dx
    add dl, '0'
    mov ah, 02h
    int 21h
    loop print_digit
    pop dx
    pop cx
    pop bx
    pop ax
    ret
print_number endp

end main
