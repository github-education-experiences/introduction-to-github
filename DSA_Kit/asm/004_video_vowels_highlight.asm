; KEYWORDS: display memory vowels highlight red consonants string
; Task   : Vowels shown in red, consonants in white
; Build  : nasm -f bin 004_video_vowels_highlight.asm -o 004_video_vowels_highlight.com
; Run    : 004_video_vowels_highlight.com
[org 0x100]
jmp start

msg: db 'COMPUTER ARCHITECTURE AND ASSEMBLY', 0

start:
    mov ax, 0xB800
    mov es, ax
    mov si, msg
    xor di, di
next_char:
    lodsb
    cmp al, 0
    je done
    mov ah, 0x07                 ; default: white
    cmp al, 'A'
    je vowel
    cmp al, 'E'
    je vowel
    cmp al, 'I'
    je vowel
    cmp al, 'O'
    je vowel
    cmp al, 'U'
    je vowel
    jmp print
vowel:
    mov ah, 0x4F                 ; white on red
print:
    stosw
    jmp next_char
done:
    mov ax, 0x4C00
    int 0x21
