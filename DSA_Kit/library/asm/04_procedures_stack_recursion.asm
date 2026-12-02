; KEYWORDS: 8086 assembly coal dosbox proc endp stack frame bp recursion factorial fibonacci
; Program : procedures with a real stack frame (push bp / mov bp, sp / [bp+4]) and
;           recursion - factorial and fibonacci.
; Build   : masm/tasm -> recur.asm, link16 recur.obj
; Run     : DOSBox -> recur.exe
; Expected output:
;   Enter n for factorial (0-8): 5
;   Factorial = 120
;   Enter n for fibonacci (0-20): 8
;   Fibonacci = 21
;   Press any key to exit...
.model small
.stack 100h

.data
    factprompt db 0dh, 0ah, 'Enter n for factorial (0-8): $'
    fibprompt  db 0dh, 0ah, 'Enter n for fibonacci (0-20): $'
    factmsg    db 0dh, 0ah, 'Factorial = $'
    fibmsg     db 0dh, 0ah, 'Fibonacci = $'
    endmsg     db 0dh, 0ah, 'Press any key to exit...$'

.code
main proc
    mov ax, @data
    mov ds, ax

    mov dx, offset factprompt
    mov ah, 09h
    int 21h
    call read_num
    push ax
    call factorial
    add sp, 2
    push ax
    mov dx, offset factmsg
    mov ah, 09h
    int 21h
    pop ax
    call print_num

    mov dx, offset fibprompt
    mov ah, 09h
    int 21h
    call read_num
    push ax
    call fibonacci
    add sp, 2
    push ax
    mov dx, offset fibmsg
    mov ah, 09h
    int 21h
    pop ax
    call print_num

    mov dx, offset endmsg
    mov ah, 09h
    int 21h
    mov ah, 01h
    int 21h

    mov ax, 4c00h
    int 21h
main endp

factorial proc
    push bp
    mov bp, sp
    push bx
    mov ax, [bp+4]
    cmp ax, 1
    jbe fact_base
    mov bx, ax
    dec ax
    push ax
    call factorial
    add sp, 2
    mul bx
    jmp fact_exit
fact_base:
    mov ax, 1
fact_exit:
    pop bx
    pop bp
    ret
factorial endp

fibonacci proc
    push bp
    mov bp, sp
    push bx
    push cx
    mov ax, [bp+4]
    cmp ax, 1
    jbe fib_base
    dec ax
    push ax
    call fibonacci
    add sp, 2
    mov bx, ax
    mov ax, [bp+4]
    sub ax, 2
    push ax
    call fibonacci
    add sp, 2
    add ax, bx
    jmp fib_exit
fib_base:
fib_exit:
    pop cx
    pop bx
    pop bp
    ret
fibonacci endp

read_num proc
    push bx
    push cx
    push dx
    xor bx, bx
read_char:
    mov ah, 01h
    int 21h
    cmp al, 0dh
    je read_end
    cmp al, '0'
    jb read_next
    cmp al, '9'
    ja read_next
    sub al, 30h
    xor ah, ah
    mov cx, ax
    mov ax, bx
    mov dx, 10
    mul dx
    add ax, cx
    mov bx, ax
read_next:
    jmp read_char
read_end:
    mov ax, bx
    pop dx
    pop cx
    pop bx
    ret
read_num endp

print_num proc
    push ax
    push bx
    push cx
    push dx
    cmp ax, 0
    jne print_start
    mov dl, '0'
    mov ah, 02h
    int 21h
    jmp print_exit
print_start:
    xor cx, cx
    mov bx, 10
print_divide:
    xor dx, dx
    div bx
    push dx
    inc cx
    cmp ax, 0
    jne print_divide
print_digits:
    pop dx
    add dl, 30h
    mov ah, 02h
    int 21h
    loop print_digits
print_exit:
    pop dx
    pop cx
    pop bx
    pop ax
    ret
print_num endp

end main
