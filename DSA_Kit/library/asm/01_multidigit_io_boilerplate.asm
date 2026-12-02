; KEYWORDS: 8086 assembly coal dosbox boilerplate input output multi digit integer read two numbers add sum difference product read_num print_num
; Program : multi digit input/output boilerplate - read two numbers, print sum, difference, product.
; Build   : masm/tasm -> multi.asm ; (or nasm -f obj) and link16
; Run     : DOSBox -> multi.exe
; Expected output:
;   Enter first number  : 12
;   Enter second number : 34
;   Sum                 : 46
;   Difference          : -22
;   Product             : 408
;   Program finished. Press any key...
.model small
.stack 100h

.data
    prompt1 db 0dh, 0ah, 'Enter first number  : $'
    prompt2 db 0dh, 0ah, 'Enter second number : $'
    summsg  db 0dh, 0ah, 'Sum                 : $'
    diffmsg db 0dh, 0ah, 'Difference          : $'
    prodmsg db 0dh, 0ah, 'Product             : $'
    byemsg  db 0dh, 0ah, 'Program finished. Press any key...$'
    crlf    db 0dh, 0ah, '$'
    num1    dw 0
    num2    dw 0

.code
main proc
    mov ax, @data
    mov ds, ax

    mov dx, offset prompt1
    mov ah, 09h
    int 21h

    call read_num
    mov num1, ax

    mov dx, offset prompt2
    mov ah, 09h
    int 21h

    call read_num
    mov num2, ax

    mov dx, offset summsg
    mov ah, 09h
    int 21h
    mov ax, num1
    add ax, num2
    call print_num

    mov dx, offset diffmsg
    mov ah, 09h
    int 21h
    mov ax, num1
    sub ax, num2
    call print_num

    mov dx, offset prodmsg
    mov ah, 09h
    int 21h
    mov ax, num1
    mov bx, num2
    mul bx
    call print_num

    mov dx, offset byemsg
    mov ah, 09h
    int 21h
    mov ah, 01h
    int 21h

    mov ax, 4c00h
    int 21h
main endp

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

newline proc
    push ax
    push dx
    mov dx, offset crlf
    mov ah, 09h
    int 21h
    pop dx
    pop ax
    ret
newline endp

end main
