; KEYWORDS: 8086 assembly coal dosbox string reverse palindrome length buffered input 0ah characters
; Program : read a string, print its length, reverse it, and test for palindrome.
; Build   : masm/tasm -> strings.asm, link16 strings.obj
; Run     : DOSBox -> strings.exe
; Expected output:
;   Enter a string: MADAM
;   String length: 5
;   Reversed string: MADAM
;   Result: PALINDROME
;   Press any key to exit...
.model small
.stack 100h

.data
    enterprompt db 0dh, 0ah, 'Enter a string: $'
    revmsg      db 0dh, 0ah, 'Reversed string: $'
    palmsg      db 0dh, 0ah, 'Result: PALINDROME$'
    notpalmsg   db 0dh, 0ah, 'Result: NOT PALINDROME$'
    lenmsg      db 0dh, 0ah, 'String length: $'
    endmsg      db 0dh, 0ah, 'Press any key to exit...$'
    buffer      db 60, 0, 60 dup('$')
    reversed    db 60 dup('$')
    strlength   dw 0

.code
main proc
    mov ax, @data
    mov ds, ax

    mov dx, offset enterprompt
    mov ah, 09h
    int 21h

    mov dx, offset buffer
    mov ah, 0ah
    int 21h

    mov bl, [buffer+1]
    xor bh, bh
    mov strlength, bx

    mov dx, offset lenmsg
    mov ah, 09h
    int 21h
    mov ax, strlength
    call print_num

    call build_reverse
    call print_reverse
    call check_palindrome

    mov dx, offset endmsg
    mov ah, 09h
    int 21h
    mov ah, 01h
    int 21h

    mov ax, 4c00h
    int 21h
main endp

build_reverse proc
    mov si, offset buffer
    add si, 2
    mov cx, strlength
    cmp cx, 0
    je reverse_done
    add si, cx
    dec si
    mov di, offset reversed
reverse_loop:
    mov al, [si]
    mov [di], al
    inc di
    dec si
    loop reverse_loop
reverse_done:
    mov bx, strlength
    mov byte ptr [reversed+bx], '$'
    ret
build_reverse endp

print_reverse proc
    mov dx, offset revmsg
    mov ah, 09h
    int 21h
    mov si, offset buffer
    add si, 2
    mov cx, strlength
    cmp cx, 0
    je print_rev_done
    add si, cx
    dec si
print_rev_loop:
    mov dl, [si]
    mov ah, 02h
    int 21h
    dec si
    loop print_rev_loop
print_rev_done:
    ret
print_reverse endp

check_palindrome proc
    mov si, offset buffer
    add si, 2
    mov di, si
    mov cx, strlength
    cmp cx, 1
    jbe pal_true
    add di, cx
    dec di
    mov cx, strlength
    shr cx, 1
compare_loop:
    mov al, [si]
    mov bl, [di]
    cmp al, bl
    jne pal_false
    inc si
    dec di
    loop compare_loop
pal_true:
    mov dx, offset palmsg
    mov ah, 09h
    int 21h
    ret
pal_false:
    mov dx, offset notpalmsg
    mov ah, 09h
    int 21h
    ret
check_palindrome endp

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
