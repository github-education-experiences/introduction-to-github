; KEYWORDS: prime number check 8086 assembly dosbox division test factors
; Program : test whether 17 and 20 are prime.
; Build   : nasm -f bin prime_check.asm -o prime.com
; Run     : DOSBox -> prime.com
; Expected output:
;   17 is prime
;   20 is not prime

org 100h

section .data
firstnum    dw 17
secondnum   dw 20
primemsg    db " is prime", 13, 10, "$"
notprmmsg   db " is not prime", 13, 10, "$"

section .text
start:
    mov ax, [firstnum]
    call show_result

    mov ax, [secondnum]
    call show_result

    mov ah, 08h
    int 21h
    mov ax, 4C00h
    int 21h

show_result:
    push ax
    call print_number
    pop ax
    push ax
    call is_prime
    cmp bx, 1
    jne .not_prime
    mov ah, 09h
    mov dx, primemsg
    int 21h
    jmp .done
.not_prime:
    mov ah, 09h
    mov dx, notprmmsg
    int 21h
.done:
    pop ax
    ret

; is_prime : AX = number, BX = 1 if prime else 0
is_prime:
    push cx
    push dx
    push si
    mov si, ax
    mov bx, 1
    cmp si, 2
    jb .composite
    je .finished
    mov cx, 2
.loop:
    cmp cx, si
    jae .finished
    mov ax, si
    xor dx, dx
    div cx
    test dx, dx
    jz .composite
    inc cx
    jmp .loop
.composite:
    mov bx, 0
.finished:
    pop si
    pop dx
    pop cx
    ret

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
